"""The remodel pass (2026-12-22): takes a gun's committed model apart into shells, swaps or adds shells drawn over a
photo, and paints a new side-projected texture. Blender 5.2, headless:

    blender -b --factory-startup -P scripts/remodel/core.py -- [--show] [--out MEDIA_DIR] GUN [GUN ...]

A gun is a function in one of the spec files beside this one (`specs_*.py`, `@gun("UZI", ...)`). It works in one frame
for every part: real millimetres, y forward of the gun's origin, z up, x to the gun's LEFT, each part where the gun
draws it (`rectify.py` writes the photo in the same frame). The meshes and old textures are read from commit BASE, so
running a gun again starts from the same model; build_*.py stays the source of what a spec does not replace.
--show lists the shells (index, box, triangles, colour), --dump DIR writes them for rectify.py too. Texture painting is paint.py (system Python: numpy, Pillow).
"""
import json
import math
import os
import pickle
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))
BASE = "d5c17114"
sys.path[:0] = [HERE, os.path.join(HERE, "..", "post93"), os.path.join(HERE, "..", "audit")]
argv = sys.argv[sys.argv.index("--") + 1:]
sys.argv = sys.argv[:sys.argv.index("--") + 1]          # build_mp7.py reads its own options
import build_mp7 as kit  # noqa: E402

_src = open(os.path.join(HERE, "..", "audit", "render_guns.py"), encoding="utf-8").read()
R = {"__file__": os.path.join(HERE, "..", "audit", "render_guns.py"), "__name__": "render_guns"}
exec(compile(_src.replace("\nmain()\n", "\n"), "render_guns.py", "exec"), R)
models, items, tex, pmat = R["models"], R["items"], R["tex"], R["pmat"]
FLIP = Matrix.Diagonal((1, 1, -1, 1))
TURN = Matrix.Diagonal((-1, 1, -1, 1))
TMP = tempfile.mkdtemp(prefix="remodel")
GUNS = {}


def gun(name, k=0.000603, **kw):
    """Register a spec: `name` the item, k game units a real mm. size=(w, h) texture, tex= another texture's name,
    raw=True moves vertices of a kept gun only (specs_kept.py), of= the gun an attached model= hangs on (a part with its own texture), states= regex of the body's other sight states."""
    def deco(fn):
        GUNS[name] = (fn, k, kw)
        return fn
    return deco


def rel(folder, path, ext):
    for r in R["ROOTS"][::-1]:
        if os.path.exists(r + folder + path + ext):
            return os.path.relpath(r + folder + path + ext, REPO).replace("\\", "/") if r.startswith(REPO) else None
    raise KeyError(path + ext)


def base_file(relpath):
    out = os.path.join(TMP, relpath.replace("/", "_"))
    if not os.path.exists(out):
        with open(out, "wb") as f:
            r = subprocess.run(["git", "-C", REPO, "show", BASE + ":" + relpath], stdout=f)
        assert r.returncode == 0, relpath
    return out


class Shell:
    def __init__(self, V, F, mat, uv=None, rgb=None):
        self.V, self.F, self.mat, self.uv, self.rgb = np.asarray(V, float), [tuple(f) for f in F], mat, uv, rgb

    lo = property(lambda s: s.V.min(0))
    hi = property(lambda s: s.V.max(0))
    c = property(lambda s: (s.V.min(0) + s.V.max(0)) / 2)

    def inside(self, y0, y1, z0, z1):
        """The whole shell within a side view box."""
        a, b = self.lo, self.hi
        return a[1] >= y0 - .5 and b[1] <= y1 + .5 and a[2] >= z0 - .5 and b[2] <= z1 + .5


class Node:
    def __init__(self, g, name, file, G, data, pixels):
        self.g, self.name, self.file, self.G, self.shells = g, name, file, G, []
        k = g.k
        V = np.array([(G @ v.co)[:] for v in data.vertices]) / k
        uvl = data.uv_layers.active.data if data.uv_layers.active else None
        parent = list(range(len(V)))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        seen = {}
        for i, p in enumerate(np.round(V, 2)):
            j = seen.setdefault(tuple(p), i)
            parent[find(i)] = find(j)
        for p in data.polygons:
            for a in p.vertices[1:]:
                parent[find(a)] = find(p.vertices[0])
        groups = {}
        for p in data.polygons:
            groups.setdefault(find(p.vertices[0]), []).append(p)
        for ps in sorted(groups.values(), key=lambda ps: tuple(np.round(V[[i for p in ps for i in p.vertices]].min(0), 1)[[1, 2, 0]])):
            idx = {}
            F, UV, cols = [], [], []
            for p in ps:
                F.append(tuple(idx.setdefault(i, len(idx)) for i in p.vertices))
                uv = [tuple(uvl[l].uv) for l in p.loop_indices] if uvl else [(0, 0)] * len(p.vertices)
                UV.append(uv)
                if pixels is not None:
                    h, w = pixels.shape[:2]
                    u, v = np.mean(uv, 0)
                    cols += [pixels[int(v % 1 * h) % h, int(u % 1 * w) % w]] * max(1, int(p.area / k / k / 4))
            rgb = tuple(int(c) for c in np.percentile(np.array(cols), 60, axis=0)) if cols else (60, 60, 60)
            self.shells.append(Shell(V[list(idx)], F, "old", UV, rgb))

    def show(self):
        for i, s in enumerate(self.shells):
            print("  %-22s %3d  y %7.1f %7.1f  z %7.1f %7.1f  x %6.1f %6.1f  tris %4d  rgb %s" % (
                self.name, i, s.lo[1], s.hi[1], s.lo[2], s.hi[2], s.lo[0], s.hi[0], sum(len(f) - 2 for f in s.F), s.rgb))

    # ---- taking away and changing -------------------------------------------------------------------------
    def drop(self, *ids, box=None):
        """Shells by --show index (always the committed model's), or all wholly inside box (y0, y1, z0, z1)."""
        for i in ids:
            for j in (i if hasattr(i, "__iter__") else [i]):
                self.shells[j].F = []
        if box:
            for s in self.shells:
                if s.F and s.inside(*box):
                    s.F = []

    def clear(self):
        for s in self.shells:
            s.F = []

    def mat(self, mat, *ids, box=None):
        """Repaint shells flat in a material instead of keeping the old texture."""
        for i, s in enumerate(self.shells):
            if (not ids and not box) or i in ids or any(hasattr(j, "__iter__") and i in j for j in ids) or (box and s.inside(*box)):
                s.mat = mat

    def cut(self, pts, x0=-60, x1=60, ids=None):
        """Cut a side-view polygon out of the shells it touches, between x0 and x1."""
        tool = plate_shell(pts, (x1 - x0) / 2.0, 0, "cut", x0=(x0 + x1) / 2.0)
        for i, s in enumerate(self.shells):
            if not s.F or (ids is not None and i not in ids) or (s.lo > tool.hi).any() or (s.hi < tool.lo).any():
                continue
            a, b = to_ob(s), to_ob(tool)
            m = a.modifiers.new("b", "BOOLEAN")
            m.object, m.operation, m.solver = b, "DIFFERENCE", "EXACT"
            a.modifiers.new("t", "TRIANGULATE")
            me = bpy.data.meshes.new_from_object(a.evaluated_get(bpy.context.evaluated_depsgraph_get()))
            if len(me.polygons):
                s.V = np.array([v.co[:] for v in me.vertices])
                s.F, s.uv = [tuple(p.vertices) for p in me.polygons], None
                if s.mat == "old":
                    s.mat = "flat"
            else:
                s.F = []
            for o in (a, b):
                bpy.data.objects.remove(o)

    def add(self, shell):
        self.shells.append(shell)
        return shell

    # ---- shapes (mm; y forward, z up, x left) ---------------------------------------------------------------
    def plate(self, pts, half, bevel=1.0, mat="steel", holes=(), x0=0.0, steps=0):
        """A side-view outline [(y, z)] thick +-half about x0, its edges bevelled (steps > 0: rounded)."""
        return self.add(plate_shell(pts, half, bevel, mat, holes, x0, steps))

    def pair(self, pts, x_in, x_out, bevel=.6, mat="steel", holes=(), steps=0):
        """The same plate on both sides, from x_in to x_out."""
        for s in (1, -1):
            self.plate(pts, abs(x_out - x_in) / 2.0, bevel, mat, holes, s * (x_in + x_out) / 2.0, steps)

    def box(self, y0, y1, z0, z1, half, bevel=1.0, mat="steel", x0=0.0):
        return self.plate([(y0, z0), (y1, z0), (y1, z1), (y0, z1)], half, bevel, mat, x0=x0)

    def turn(self, profile, z, mat="steel", x=0.0, seg=16, axis="y", at=0.0):
        """A lathe along y: profile [(y, radius)]. axis "x": a pin at (at, z) with profile [(x, radius)];
        axis "z": centred on (x, at) with profile [(z, radius)]."""
        c = {"y": (x, 0, z), "x": (0, at, z), "z": (x, at, 0)}[axis]
        b = Bld()
        b.lathe(axis, c, profile, seg=seg, mat="m", phase=0.5)
        return self.add(b.shell(mat))

    def rod(self, y0, y1, z, r, mat="steel", x=0.0, seg=16, ch=.8, bore=0.0):
        p = [(y0, 0), (y0, r - ch), (y0 + ch, r), (y1 - ch, r), (y1, r - ch)]
        p += [(y1, bore), (y1 - 4, bore), (y1 - 4, 0)] if bore else [(y1, 0)]
        return self.turn(p, z, mat, x, seg)

    def pin(self, y, z, r, x0, x1, mat="steel", seg=12, ch=.5):
        a, b = min(x0, x1), max(x0, x1)
        return self.turn([(a, 0), (a, r - ch), (a + ch, r), (b - ch, r), (b, r - ch), (b, 0)], z, mat, seg=seg, axis="x", at=y)

    def pins(self, y, z, r, x_in, x_out, mat="steel", seg=12):
        for s in (1, -1):
            self.pin(y, z, r, s * x_in, s * x_out, mat, seg)

    def tube(self, path, r, mat="steel", seg=8, flat=1.0):
        """A round bar swept along a 3D path [(x, y, z)]; flat < 1 squeezes it across."""
        P = [Vector(p) for p in path]
        rings = []
        up = Vector((1, 0, 0))
        for i, p in enumerate(P):
            t = ((P[min(i + 1, len(P) - 1)] - p).normalized() + (p - P[max(i - 1, 0)]).normalized()).normalized()
            a = up - t * up.dot(t)
            if a.length < .2:
                a = Vector((0, 0, 1)) - t * t.z
            a.normalize()
            b = t.cross(a)
            m = 1.0
            if 0 < i < len(P) - 1:
                m = 1 / max(.5, math.sqrt((1 + (P[i + 1] - p).normalized().dot((p - P[i - 1]).normalized())) / 2))
            rings.append([p + a * (r * flat * math.cos(2 * math.pi * (j + .5) / seg)) + b * (r * m * math.sin(2 * math.pi * (j + .5) / seg)) for j in range(seg)])
        return self.rings(rings, mat)

    def rings(self, rings, mat):
        """Skin a list of matching vertex rings, ends capped."""
        n = len(rings[0])
        V = [tuple(v) for q in rings for v in q]
        F = [tuple(range(n))[::-1], tuple(range(len(V) - n, len(V)))]
        for i in range(len(rings) - 1):
            for j in range(n):
                a, b = i * n + j, i * n + (j + 1) % n
                F.append((a, b, b + n, a + n))
        s = Shell(V, F, mat)
        orient(s)
        return self.add(s)

    def grip(self, secs, mat="poly", n=2.6, seg=16):
        """A rounded grip / stock through cross sections [(y front, z front, y rear, z rear, half width)], top to
        bottom (or front to rear); n: 2 = oval, 4 = nearly square."""
        rings = []
        for yf, zf, yr, zr, w in secs:
            c, d = Vector((0, (yf + yr) / 2, (zf + zr) / 2)), Vector((0, (yf - yr) / 2, (zf - zr) / 2))
            q = []
            for j in range(seg):
                a = 2 * math.pi * (j + .5) / seg
                ca, sa = math.cos(a), math.sin(a)
                q.append(c + d * (math.copysign(abs(ca) ** (2 / n), ca)) + Vector((w * math.copysign(abs(sa) ** (2 / n), sa), 0, 0)))
            rings.append(q)
        return self.rings(rings, mat)

    def guard(self, path, t=2.6, half=5.0, mat="steel", bevel=.6):
        """A bent strip (trigger guard, bracket) along a side-view path, t thick, +-half wide."""
        return self.plate(ribbon(path, t), half, bevel, mat)

    def rail(self, y0, y1, z, mat="steel", up=1, half=10.6, x0=0.0, h=6.0, side=0, pitch=10.0):
        """A Picatinny rail from y0 to y1, its base at z. side=+1/-1: on the gun's left / right face at x = z's place."""
        L = y1 - y0
        cnt = max(1, int((L + 4.6) // pitch))
        off = (L - (cnt * pitch - 4.8)) / 2
        prof = [(-half * .74, 0), (half * .74, 0), (half * .74, h * .33), (-half * .74, h * .33)]
        teeth = [(-half * .74, h * .3), (half * .74, h * .3), (half, h * .55), (half, h * .72), (half * .78, h), (-half * .78, h), (-half, h * .72), (-half, h * .55)]

        def block(p, a, b):
            if side:
                f = lambda u, v, y: (x0 + side * v, y, z + u)
            else:
                f = lambda u, v, y: (x0 + u, y, z + up * v)
            return self.rings([[f(u, v, y) for u, v in p] for y in (a, b)], mat)
        block(prof, y0, y1)
        for i in range(cnt):
            a = y0 + off + i * pitch
            block(teeth, max(a, y0), min(a + 5.2, y1))

    # ---- painted details (bump in mm: negative = cut in, positive = raised) -----------------------------------
    def dec(self, kind, view, pts, **kw):
        """view: any of L R T B F K; pts in that view's axes: (y, z) for L / R, (y, x) for T / B, (x, z) for F / K."""
        self.g.decals.append(dict(node=self.name, kind=kind, view=view, pts=[tuple(map(float, p)) for p in pts], **kw))

    def line(self, pts, w=.9, d=-.5, view="LR", **kw):
        self.dec("line", view, pts, w=w, d=d, **kw)

    def area(self, pts, d=0.0, view="LR", **kw):
        """rgb= paints, mul= darkens, ribs=(pitch, duty, angle), dots=(pitch), check=(pitch), stipple=amount."""
        self.dec("poly", view, pts, d=d, **kw)

    def rect(self, y0, y1, z0, z1, d=-.6, r=0.0, view="LR", **kw):
        self.dec("poly", view, rrect(y0, y1, z0, z1, r), d=d, **kw)

    def disc(self, y, z, r, d=-.5, view="LR", **kw):
        self.dec("poly", view, circle(y, z, r), d=d, **kw)

    def screw(self, y, z, r=2.4, view="LR", hexa=False, **kw):
        self.disc(y, z, r + .5, -.6, view, **kw)
        self.disc(y, z, r, .5, view, mul=1.15, **kw)
        if hexa:
            self.disc(y, z, r * .5, -1.2, view, mul=.5, **kw)
        else:
            self.line([(y - r * .7, z - r * .35), (y + r * .7, z + r * .35)], .6, -.8, view, **kw)

    def rivet(self, y, z, r=1.8, view="LR", **kw):
        self.disc(y, z, r + .5, -.3, view, **kw)
        self.disc(y, z, r, .5, view, mul=1.12, **kw)

    def text(self, s, y, z, h=3.0, view="L", rgb=(150, 150, 148), **kw):
        """Text centred on (y, z), h mm tall."""
        self.dec("text", view, [(y, z)], text=s, h=h, rgb=rgb, d=0.0, **kw)


# ==== shapes in the side view ===================================================================================
def circle(y, z, r, n=20, a0=0.0, a1=360.0):
    m = n if a1 - a0 >= 360 else n + 1
    return [(y + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), z + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(m)]


def rrect(y0, y1, z0, z1, r=0.0, n=4):
    y0, y1, z0, z1 = min(y0, y1), max(y0, y1), min(z0, z1), max(z0, z1)
    r = min(r, (y1 - y0) / 2 - .01, (z1 - z0) / 2 - .01)
    if r <= 0:
        return [(y0, z0), (y1, z0), (y1, z1), (y0, z1)]
    out = []
    for cy, cz, a in ((y1 - r, z0 + r, -90), (y1 - r, z1 - r, 0), (y0 + r, z1 - r, 90), (y0 + r, z0 + r, 180)):
        out += circle(cy, cz, r, n, a, a + 90)
    return out


def slot(y0, z0, y1, z1, w, n=5):
    """A long hole from one end to the other, w wide."""
    a = math.degrees(math.atan2(z1 - z0, y1 - y0))
    return circle(y1, z1, w / 2, n, a - 90, a + 90) + circle(y0, z0, w / 2, n, a + 90, a + 270)


def smooth(pts, n=4, closed=True):
    """Catmull-Rom through the points, n steps each. A point given as (y, z, 0) stays a sharp corner."""
    P = [tuple(p) for p in pts]
    N, out = len(P), []
    for i in range(N if closed else N - 1):
        p0, p1, p2, p3 = (np.array(P[j % N][:2] if closed else P[min(max(j, 0), N - 1)][:2], float) for j in (i - 1, i, i + 1, i + 2))
        if len(P[i]) > 2:
            p0 = p1
        if len(P[(i + 1) % N]) > 2:
            p3 = p2
        for t in (np.arange(n) / n):
            out.append(tuple(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)))
    if not closed:
        out.append(P[-1][:2])
    return out


def rounded(pts, r=4.0, n=3):
    """Straight edges, each corner filleted (a point's own third value overrides r)."""
    out, N = [], len(pts)
    for i, p in enumerate(pts):
        c, a, b = (np.array(q[:2], float) for q in (p, pts[i - 1], pts[(i + 1) % N]))
        R_ = p[2] if len(p) > 2 else r
        u, v = a - c, b - c
        lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        half = math.acos(max(-1, min(1, u.dot(v) / lu / lv))) / 2
        d = min(R_ / max(math.tan(half), .01), lu * .48, lv * .48)
        p0, p2 = c + u / lu * d, c + v / lv * d
        out += [tuple(c)] if R_ <= 0 else [tuple((1 - t) ** 2 * p0 + 2 * t * (1 - t) * c + t * t * p2) for t in np.linspace(0, 1, n + 1)]
    return out


def ribbon(path, t):
    P = np.array(path, float)
    d = np.gradient(P, axis=0)
    d /= np.linalg.norm(d, axis=1)[:, None]
    nrm = np.stack([-d[:, 1], d[:, 0]], 1) * t / 2
    return [tuple(p) for p in P + nrm] + [tuple(p) for p in (P - nrm)[::-1]]


def flip_sights(g, t, r, f, mat="dark"):
    """Low folding sights on a rail whose crossbars end at height t, as parts rear_up, rear_fd (leaf forward), front_up
    and front_fd (leaf to the rear); bases 30 long from y = r and y = f. Folded they stay 2 mm over the rail."""
    p = g.part("rear_up")
    p.plate([(r, t - 5), (r, t + 5), (r + 4, t + 8), (r + 26, t + 8), (r + 30, t + 4), (r + 30, t - 5)], 10.6, 1.2, mat)
    p.pins(r + 14, t + 4, 3.4, 8, 13.2, "steel", 12)
    p.plate([(r + 9, t + 6), (r + 9, t + 21), (r + 11, t + 27.6), (r + 16, t + 28.4), (r + 19, t + 24), (r + 19, t + 6)], 7.6, 1.4, mat, steps=1)
    p.disc(0, t + 21, 2.4, -1.6, "FK", on=[mat], mul=.15, deep=-400)
    p.line([(r + 14, t + 10), (r + 14, t + 20)], 1.6, -.7, on=[mat])
    p = g.part("rear_fd")
    p.plate([(r, t - 5), (r, t + .4), (r + 3, t + 2), (r + 44, t + 2), (r + 48, t), (r + 48, t - 5)], 10.6, 1, mat)
    p.pins(r + 8, t - 1.6, 3, 8, 13, "steel", 10)
    p = g.part("front_up")
    p.plate([(f, t - 5), (f, t + 5), (f + 4, t + 8), (f + 26, t + 8), (f + 30, t + 4), (f + 30, t - 5)], 10.6, 1.2, mat)
    p.pins(f + 16, t + 4, 3.4, 8, 13.2, "steel", 12)
    p.pair([(f + 11, t + 6), (f + 10, t + 24), (f + 12, t + 30), (f + 18, t + 30), (f + 20, t + 24), (f + 21, t + 6)], 4.6, 7.8, .8, mat)
    p.plate([(f + 11, t + 6), (f + 11, t + 13), (f + 20, t + 13), (f + 20, t + 6)], 6.4, .6, mat)
    p.plate([(f + 14, t + 11), (f + 14, t + 23.6), (f + 17, t + 23.6), (f + 17, t + 11)], 1.3, .3, "steel")
    p = g.part("front_fd")
    p.plate([(f - 18, t - 5), (f - 18, t), (f - 14, t + 2), (f + 27, t + 2), (f + 30, t + .4), (f + 30, t - 5)], 10.6, 1, mat)
    p.pins(f + 22, t - 1.6, 3, 8, 13, "steel", 10)


def mirror_y(pts, y):
    return [(2 * y - a, b) for a, b in pts][::-1]


class Bld(kit.Builder):
    def shell(self, mat):
        self.bm.verts.index_update()
        s = Shell([v.co[:] for v in self.bm.verts], [[v.index for v in f.verts] for f in self.bm.faces], mat)
        self.bm.free()
        return s


kit.MATS[:] = ["m"]


def orient(s):
    vol = 0.0
    for f in s.F:
        a = s.V[f[0]]
        for i in range(1, len(f) - 1):
            vol += np.dot(a, np.cross(s.V[f[i]], s.V[f[i + 1]]))
    if vol < 0:
        s.F = [f[::-1] for f in s.F]


def plate_shell(pts, half, bevel, mat, holes=(), x0=0.0, steps=0):
    b = Bld()
    pts = [tuple(p[:2]) for p in pts]
    if bevel <= 0 and not holes:
        b.prism("x", pts, x0 - half, x0 + half, "m")
    else:
        kit.slab(b, pts, [[tuple(p[:2]) for p in h] for h in holes], half, max(bevel, .01), steps, "m", x0)
    bmesh.ops.remove_doubles(b.bm, verts=b.bm.verts, dist=.02)
    return b.shell(mat)


def to_ob(s):
    me = bpy.data.meshes.new("s")
    me.from_pydata([tuple(v) for v in s.V], [], [f for f in s.F])
    me.validate()
    o = bpy.data.objects.new("s", me)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    return o


# ==== a gun ======================================================================================================
class Gun:
    def __init__(self, name, k, kw):
        self.k, self.decals, self.nodes, self.name, self.kw = k, [], {}, name, kw
        self.mats, self.joins = {}, {}
        self.full = next(g for g in items if g.endswith("." + kw.get("of", name)) and g.startswith("GunsOfTien"))
        it = items[self.full]
        gun_, body = it["sprite"], kw.get("model") or it["sprite"]
        self.up = TURN if str(it["two"]).lower() != "true" else Matrix.Identity(4)
        self.texname = kw.get("tex") or tex[body]
        ours = [m for m in models if m.startswith("GunsOfTien") and tex.get(m) == tex[body]] if tex[body].startswith("weapons/GunsOfTien") else \
            [m for m in models if m.startswith("GunsOfTien") and models[m]["mesh"].split("|")[0] == models[body]["mesh"].split("|")[0]]
        want = kw.get("nodes")
        att = {a.lower(): v for a, v in models[gun_]["att"].items()}
        copied = {c[1] for c in kw.get("copies", ())}
        others = {items[i]["sprite"]: items[i] for i in items if i != self.full and i.startswith("GunsOfTien")}
        for m in [body] + (sorted(set(ours) - {body}) if body == gun_ else []):
            path, node = (models[m]["mesh"].split("|") + [None])[:2]
            if node in copied:
                continue
            if node in self.nodes or (want and m != body and not re.fullmatch(want, node)) or (kw.get("skip") and re.fullmatch(kw["skip"], node)):
                continue
            f = rel("/models_X/", path, ".fbx")
            if f is None:
                continue
            place, up = Matrix.Identity(4), self.up
            if m in others:                                           # the body of another gun on the same texture
                up = TURN if str(others[m]["two"]).lower() != "true" else Matrix.Identity(4)
            elif m != gun_ and not re.fullmatch(kw.get("states", "-"), node):
                kit_ = {k_[0]: k_ for k_ in R["kit"](self.full)}
                lines = [(p[1], p[2], p[3]) for p in it["parts"] if p[1] == m]
                if m in kit_ or lines:
                    _, a, b = kit_.get(m) or lines[0]
                    own = {q.lower(): v for q, v in models[m]["att"].items()}
                    place = pmat(att.get(b.lower(), R["NONE"])) @ pmat(own.get(a.lower(), R["NONE"]))
                else:
                    print("  not on the gun:", m)
                    continue
            o = self.load(f, node)
            G = up @ place @ Matrix.Scale(models[m]["scale"], 4) @ FLIP @ R["plain"] @ o.matrix_world
            t = tex.get(m)
            self.nodes[node] = Node(self, node, f, G, o.data, self.pixels(t))
            self.nodes[node].oldtex = self.texpath(t)
        self.body = self.nodes[models[body]["mesh"].split("|")[1]]

    def texpath(self, t):
        r = rel("/textures/", t, ".png")
        known = r and not subprocess.run(["git", "-C", REPO, "cat-file", "-e", BASE + ":" + r], capture_output=True).returncode
        return base_file(r) if known else (os.path.join(REPO, r) if r else R["find"]("/textures/", t, ".png"))

    def pixels(self, t):
        im = bpy.data.images.load(self.texpath(t), check_existing=True)
        a = np.array(im.pixels[:], np.float32).reshape(im.size[1], im.size[0], -1)[..., :3]
        return a * 255

    _files = {}

    def load(self, f, node):
        if f not in Gun._files:
            before = set(bpy.data.objects)
            bpy.ops.import_scene.fbx(filepath=base_file(f))
            Gun._files[f] = {o.name.split(".")[0]: o for o in set(bpy.data.objects) - before if o.type == "MESH"}
            bpy.context.view_layer.update()
        low = {n.lower(): o for n, o in Gun._files[f].items()}
        return low[node.lower()]

    def __getitem__(self, part):
        """A node by the end of its name: g["STOCK"], g["BOLT"]."""
        return self.nodes.get(part) or next(n for k, n in self.nodes.items() if k.endswith(part))

    def part(self, name):
        """A piece several nodes share (painted once); join() says which nodes are made of which pieces."""
        n = Node.__new__(Node)
        n.g, n.name, n.file, n.G, n.shells, n.oldtex = self, name, None, None, [], self.body.oldtex
        self.nodes[name] = n
        return n

    def join(self, node, *parts):
        self.joins[node] = parts
        self.nodes[node].clear()

    def finish(self, media):
        """Paint, then write every FBX file these nodes are in (its other nodes unchanged)."""
        if self.kw.get("raw"):                                       # only move the old mesh's vertices: normals, UVs and texture stay
            for name, n in self.nodes.items():
                me = self.load(n.file, name).data
                was = Node(self, name, n.file, n.G, me, None)
                move = {tuple(np.round(a, 2)): b for p, q in zip(was.shells, n.shells) for a, b in zip(p.V, q.V) if abs(a - b).max() > 1e-4}
                hit, M = set(), n.G.inverted()
                for v in me.vertices:
                    p = tuple(np.round(np.array((n.G @ v.co)[:]) / self.k, 2))
                    if p in move:
                        v.co = M @ Vector(move[p] * self.k)
                        hit.add(p)
                assert move and len(hit) == len(move), (name, len(hit), len(move))
            self.write(dict.fromkeys(self.nodes), media)
            return
        data = self.collect()
        self.write(self.unwrapped(self.paint(data, media)), media)

    def collect(self):
        """Every node's shells as one triangulated mesh, and what paint.py needs of it."""
        data = {}
        for name, n in self.nodes.items():
            if name in self.joins:
                continue
            bm = bmesh.new()
            lay = bm.faces.layers.int.new("s")
            uvl = bm.loops.layers.uv.new("o")
            for si, s in enumerate(n.shells):
                if not s.F:
                    continue
                vs = [bm.verts.new(v) for v in s.V]
                for fi, f in enumerate(s.F):
                    if len(set(f)) < 3:
                        continue
                    try:
                        q = bm.faces.new([vs[i] for i in f])
                    except ValueError:
                        continue
                    q[lay] = si
                    if s.uv:
                        for l, uv in zip(q.loops, s.uv[fi]):
                            l[uvl].uv = uv
            bmesh.ops.triangulate(bm, faces=bm.faces, quad_method='BEAUTY', ngon_method='BEAUTY')
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
            bm.verts.index_update()
            n.bm, n.lay = bm, lay
            data[name] = dict(V=np.array([v.co[:] for v in bm.verts]), F=np.array([[v.index for v in f.verts] for f in bm.faces]),
                              S=np.array([f[lay] for f in bm.faces]), UV=np.array([[l[uvl].uv[:] for l in f.loops] for f in bm.faces]),
                              mats=[s.mat for s in n.shells], rgbs=[s.rgb for s in n.shells], old=n.oldtex)
        return data

    def unwrapped(self, uvs):
        meshes = {}
        for name, n in self.nodes.items():
            if name in self.joins:
                continue
            bm = n.bm
            layer = bm.loops.layers.uv.new("UVMap")
            bm.faces.ensure_lookup_table()
            for f, uv in zip(bm.faces, uvs[name]):
                for l, q in zip(f.loops, uv):
                    l[layer].uv = q
            bm.loops.layers.uv.remove(bm.loops.layers.uv["o"])
            bm.transform(Matrix.Scale(self.k, 4))
            meshes[name] = bm
        for name, parts in self.joins.items():
            bm = bmesh.new()
            for q in parts:
                me = bpy.data.meshes.new("j")
                meshes[q].to_mesh(me)
                bm.from_mesh(me)
            meshes[name] = bm
        print("  %s: %s" % (self.name, ", ".join("%s %d" % (n, len(b.faces)) for n, b in meshes.items() if self.nodes[n].file)))
        return meshes

    def paint(self, data, media):
        out = rel("/textures/", self.texname, ".png") if not self.kw.get("tex") else None
        out = out or "Contents/mods/%s/42/media/textures/%s.png" % (
            "GoMExtensionGunsOfTien" if self.full.startswith("GunsOfTien.") else "GoMExtensionGunsOfTienPost93", self.texname)
        out = os.path.join(media or REPO, out)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        job = os.path.join(TMP, self.name + ".pkl")
        pickle.dump(dict(nodes=data, decals=self.decals, mats=self.mats, round=self.kw.get("round"), size=self.kw.get("size", (512, 512)), out=out), open(job, "wb"))
        env = {k_: v for k_, v in os.environ.items() if not k_.startswith("PYTHON")}
        subprocess.run(["py", "-I", os.path.join(HERE, "paint.py"), job], check=True, env=env)
        for t in self.kw.get("also", ()):                            # guns on the same mesh with a texture name of their own
            shutil.copy(out, os.path.join(os.path.dirname(out), t.split("/")[-1] + ".png"))
        return pickle.load(open(job + ".uv", "rb"))

    def normals(self, me, name, G):
        """parts.py sets the normals of turned parts itself."""
        return False

    def write(self, meshes, media):
        files = {}
        for name, n in self.nodes.items():
            if n.file is None:
                continue
            files.setdefault(n.file, {})[name] = (meshes[name], n.G)
        for src, dst, turn in self.kw.get("copies", ()):            # nodes drawn from the same mesh: (from, to, matrix or None)
            f = next(f for f in {rel("/models_X/", models[m]["mesh"].split("|")[0], ".fbx") for m in models if m.startswith("GunsOfTien") and models[m]["mesh"].split("|")[-1] == dst})
            G = self.nodes[src].G
            files.setdefault(f, {})[dst] = (meshes[src], (TURN @ G) if turn else G)
        for f, repl in files.items():
            self.load(f, next(iter(repl)))
            target = os.path.join(media or REPO, f)
            keep = {}
            if os.path.exists(target) and f in WRITTEN:
                keep = WRITTEN[f]                                    # an earlier gun of this run changed this file too
            obs = []
            for nm, o in sorted(Gun._files[f].items(), key=lambda kv: kv[0]):
                if nm in repl and repl[nm][0]:
                    bm, G = repl[nm]
                    b2 = bm.copy()
                    M = G.inverted() @ Matrix.Identity(4)
                    b2.transform(M)
                    if M.determinant() < 0:
                        bmesh.ops.reverse_faces(b2, faces=b2.faces)
                    me = bpy.data.meshes.new(nm)
                    b2.to_mesh(me)
                    b2.free()
                    me.shade_smooth()
                    me.set_sharp_from_angle(angle=math.radians(38))
                    if self.normals(me, nm, G):
                        me["own_normals"] = True
                    keep[nm] = me
                me = keep.get(nm) or o.data
                obs.append((nm, me))
            WRITTEN[f] = keep
            for o in list(bpy.data.objects):
                if o.name.startswith("OUT_"):
                    bpy.data.objects.remove(o)
            olds = {}
            for nm, me in obs:                                       # the exporter writes object names: free them first
                for o in bpy.data.objects:
                    if o.name == nm:
                        o.name = nm + ".src"
            out = []
            for nm, me in obs:
                c = bpy.data.objects.new(nm, me.copy())
                c.name = nm
                assert c.name == nm, nm
                c.data.name = nm
                bpy.context.scene.collection.objects.link(c)
                if nm in keep and not me.get("own_normals"):
                    bpy.context.view_layer.objects.active = c
                    m = c.modifiers.new("w", "WEIGHTED_NORMAL")
                    m.keep_sharp, m.weight = True, 100
                    bpy.ops.object.modifier_apply(modifier="w")
                out.append(c)
            kit.export(out, target)
            for c in out:
                bpy.data.objects.remove(c)


WRITTEN = {}
R["plain"] = (Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Scale(0.01, 4)).inverted()


def main():
    global argv
    show, media, dump, files = False, None, None, False
    while argv and argv[0].startswith("--"):
        o, argv = argv[0], argv[1:]
        if o == "--show":
            show = True
        elif o == "--dump":
            show, dump, argv = True, argv[0], argv[1:]
        elif o == "--out":
            media, argv = argv[0], argv[1:]
        elif o == "--files":                                         # what each gun writes, for build_all.py
            files = True
    for f in sorted(os.listdir(HERE)):
        if f.startswith("specs_") and f.endswith(".py"):
            exec(compile(open(os.path.join(HERE, f), encoding="utf-8").read(), f, "exec"), globals())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for name in argv or sorted(GUNS):
        fn, k, kw = GUNS.get(name, (None, 0.000603, {}))
        print("GUN", name)
        g = Gun(name, k, kw)
        if files:
            print("FILES", name, "|".join(sorted({n.file for n in g.nodes.values()} | {g.texname})))
            continue
        if show:
            for n in g.nodes.values():
                n.show()
            if dump:                                                 # for rectify.py
                pickle.dump({n.name: [(s.V, s.F) for s in n.shells] for n in g.nodes.values()}, open(os.path.join(dump, name + ".pkl"), "wb"))
            continue
        fn(g)
        g.finish(media)


if __name__ == "__main__":
    main()
