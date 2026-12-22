"""The attachments' side of the remodel pass (2026-12-22): every muzzle device, suppressor, mount, rail, pad and stock
of its own drawn new over its photos (references/muzzle/..., docs/attachment_audit.md) and painted by paint.py.
Blender 5.2, headless:

    blender -b --factory-startup -P scripts/remodel/parts.py -- [--out MEDIA_DIR] [REGEX of mesh nodes]

A part is a function in one of `attach_*.py`, `@part("NODE", k=game units a mm)`. It works in the part's own frame:
real mm, y forward, z up, x to the gun's left, the origin the old mesh had (the muzzle's rear face on the bore axis for
muzzle parts). The other nodes of an FBX file are copied from commit BASE, so a run always starts from the same files.
Each part must keep the old one's box within TOL (the fit audits and the guns' points were made for it).
build_muzzle_devices.py, build_mk9.py, build_rails.py and the post93 can builders made the models before this.
"""
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")]
import core
from core import *  # noqa: F401,F403
from core import Gun, Node, Shell, Bld, slot, rounded, FLIP, HERE, R, models, orient, rel, tex, to_ob, circle, rrect, kit, bpy, bmesh, np, math, Matrix, Vector

core.BASE = "e4ee8dd7"
PARTS = {}
TOL = .08
MATS = {"nit": ((77, 78, 81), "speck"), "ano": ((68, 69, 72), "speck"), "phos": ((86, 84, 79), "speck"), "blue": ((70, 73, 82), "speck"),
        "grey": ((104, 105, 107), "speck"), "stain": ((138, 136, 131), "brush"), "bronze": ((136, 98, 60), "speck"), "hpoly": ((66, 67, 69), "pebble"), "shoe": ((58, 58, 60), "pebble"), "bakel": ((112, 52, 34), "speck"),
        "deep": ((20, 20, 21), "plain")}


def part(*names, k=0.000603, **kw):
    """size= the texture (shared by every node on it), turned=True: drawn half a turn about the bore."""
    def deco(fn):
        for nm in names:
            PARTS[nm] = (fn, k, kw)
        return fn
    return deco


def ry(a):
    return np.array(Matrix.Rotation(math.radians(a), 3, "Y"))


def punch(pts, r0, r1, ang=0.0, lean=0.0):
    """A cutter: the outline [(y, x)] seen from above, from height r0 to r1, turned about the bore by ang (90: from
    the left), its top leaning `lean` mm forward."""
    n = len(pts)
    V = [(x, y, r0) for y, x in pts] + [(x, y + lean, r1) for y, x in pts]
    F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    s = Shell(np.array(V) @ ry(ang).T, F, "cut")
    orient(s)
    return s


def side(pts, half, ang=0.0):
    """A cutter: a side-view outline [(y, z)] across +-half, turned about the bore."""
    n = len(pts)
    V = [(-half, y, z) for y, z in pts] + [(half, y, z) for y, z in pts]
    F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    s = Shell(np.array(V) @ ry(ang).T, F, "cut")
    orient(s)
    return s


def drill(y0, y1, r0, r1=None, seg=24):
    b = Bld()
    b.lathe("y", (0, 0, 0), [(y0, 0), (y0, r0), (y1, r1 or r0), (y1, 0)], seg=seg, mat="m", phase=.5)
    s = b.shell("cut")
    orient(s)
    return s


class PNode(Node):
    def __init__(self, g, name, file, G, oldtex):
        self.g, self.name, self.file, self.G, self.shells, self.oldtex = g, name, file, G, [], oldtex

    def body(self, prof, mat="nit", seg=28, bore=0.0, depth=14.0, rear=0.0, inner="deep"):
        """A turned solid along the bore, profile [(y, radius)] rear to front; bore / rear: blind holes in its ends."""
        p = [q for q in prof if q[1] > 0]
        p = [(p[0][0] + 4, 0), (p[0][0] + 4, rear), (p[0][0], rear)] + p if rear else [(p[0][0], 0)] + p
        p = p + [(p[-1][0], bore), (p[-1][0] - depth, bore), (p[-1][0] - depth, 0)] if bore else p + [(p[-1][0], 0)]
        s = self.turn(p, 0, mat, seg=seg)
        orient(s)
        s.prof = (p, 0.0, 0.0)
        if bore or rear:
            r, y = np.hypot(s.V[:, 0], s.V[:, 2]), s.V[:, 1]
            inn = [f for f in s.F if all(r[i] <= (bore if y[i] > (p[0][0] + p[-1][0]) / 2 else rear) + .01 for i in f)]
            s.F = [f for f in s.F if f not in set(inn)]
            q = self.add(Shell(s.V, inn, inner))
            q.prof = s.prof
        return s

    def carve(self, s, cutters, mat="dark"):
        """Take the cutters out of a shell; what they leave is painted `mat` (None: the shell's own)."""
        a = to_ob(s)
        ms = [bpy.data.materials.get(q) or bpy.data.materials.new(q) for q in ("own", "cutface")]
        a.data.materials.append(ms[0])
        tools = []
        for c in cutters:
            b = to_ob(c)
            b.data.materials.append(ms[1])
            m = a.modifiers.new("b", "BOOLEAN")
            m.object, m.operation, m.solver, m.material_mode = b, "DIFFERENCE", "EXACT", "TRANSFER"
            tools.append(b)
        a.modifiers.new("t", "TRIANGULATE")
        me = bpy.data.meshes.new_from_object(a.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        assert len(me.polygons), self.name
        cutm = [q is not None and q.name == "cutface" for q in me.materials]
        V = np.array([v.co[:] for v in me.vertices])
        own = [tuple(p.vertices) for p in me.polygons if not cutm[p.material_index]]
        new = [tuple(p.vertices) for p in me.polygons if cutm[p.material_index]]
        s.V, s.F = V, own
        for o in [a] + tools:
            bpy.data.objects.remove(o)
        return self.add(Shell(V, new, mat or s.mat)) if new else None

    def flats(self, s, y0, y1, d, angs=(90, -90)):
        """Wrench flats: the shell cut flat at distance d from the bore."""
        return self.carve(s, [punch([(y0, -40), (y1, -40), (y1, 40), (y0, 40)], d, 60, a) for a in angs], None)

    def band(self, y0, y1, r, d=0.0, **kw):
        """A painted band right round a turned part."""
        self.dec("poly", "LRTB", rrect(y0, y1, -r, r), d=d, **kw)

    def knurl(self, y0, y1, r, pitch=2.0, d=.55):
        self.band(y0, y1, r, d, check=pitch)

    def flutes(self, y0, y1, r, pitch=3.0, d=-.7, duty=.4):
        self.band(y0, y1, r, d, ribs=(pitch, duty, 90))

    def thread(self, y0, y1, r, pitch=1.6):
        self.band(y0, y1, r, -.5, ribs=(pitch, .5, 0))

    def groove(self, y, r, w=.8, d=-.6, **kw):
        self.dec("line", "LRTB", [(y, -r), (y, r)], w=w, d=d, **kw)

    def mark(self, lines, y, h=3.0, view="LR", step=1.5, rgb=(148, 148, 146), z=0.0):
        """Lines of laser engraving centred at y."""
        for i, t in enumerate(lines):
            self.text(t, y, z + ((len(lines) - 1) / 2 - i) * h * step, h, view, rgb)

    def turned(self):
        for s in self.shells:
            s.V = s.V * (-1, 1, -1)
        for d in self.g.decals:
            if d["node"] == self.name:
                fk = d["view"] in "FK"
                d["view"] = d["view"].translate(str.maketrans("LRTB", "RLBT"))
                d["flip"] = not d.get("flip")
                d["pts"] = [(-a, -b) if fk else (a, -b) for a, b in d["pts"]]


class Parts(Gun):
    def __init__(self, texname, names):
        self.texname, self.name = texname, texname.split("/")[-1]
        self.decals, self.nodes, self.mats, self.joins = [], {}, dict(MATS), {}
        self.kw = dict(round=True, size=next((PARTS[n][2]["size"] for n in names if "size" in PARTS[n][2]), (256, 256)))
        self.k = PARTS[names[0]][1]
        for nm in names:
            fn, k, kw = PARTS[nm]
            assert k == self.k, nm
            m = next(m for m in sorted(models) if m.startswith("GunsOfTien") and models[m]["mesh"].endswith("|" + nm))
            f = rel("/models_X/", models[m]["mesh"].split("|")[0], ".fbx")
            o = self.load(f, nm)
            G = FLIP @ R["plain"] @ o.matrix_world
            n = self.nodes[nm] = PNode(self, nm, f, G, self.texpath(texname))
            fn(n)
            if kw.get("turned"):
                n.turned()
            was = np.array([(G @ v.co)[:] for v in o.data.vertices]) / k
            now = np.vstack([s.V[sorted({i for q in s.F for i in q})] for s in n.shells if s.F])
            d = np.abs(np.array([was.min(0) - now.min(0), was.max(0) - now.max(0)]))
            if (d > np.maximum(kw.get("tol", TOL) * np.ptp(was, axis=0), .6)).any():
                print("  BOX %-28s was %s %s now %s %s" % (nm, was.min(0).round(1), was.max(0).round(1), now.min(0).round(1), now.max(0).round(1)))

    def paint(self, data, media):
        out = os.path.join(media or core.REPO, rel("/textures/", self.texname, ".png"))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        job = os.path.join(core.TMP, self.name + ".pkl")
        core.pickle.dump(dict(nodes=data, decals=self.decals, mats=self.mats, round=True, size=self.kw["size"], out=out), open(job, "wb"))
        env = {k_: v for k_, v in os.environ.items() if not k_.startswith("PYTHON")}
        core.subprocess.run(["py", "-I", os.path.join(HERE, "paint.py"), job], check=True, env=env)
        return core.pickle.load(open(job + ".uv", "rb"))

    def normals(self, me, nm, G):
        """Turned shells get the normals of the true surface, not of their facets: no streaks beside a cut."""
        n = self.nodes[nm]
        if not isinstance(n, PNode):
            return False
        lay = me.attributes["s"].data
        co = np.array([(G @ v.co)[:] for v in me.vertices]) / n.k
        M = np.array(G.to_3x3())
        M = M / abs(np.linalg.det(M)) ** (1 / 3)
        out = np.array([c.vector[:] for c in me.corner_normals]) @ M.T
        fn = np.array([p.normal[:] for p in me.polygons]) @ M.T
        for p in me.polygons:
            prof = getattr(n.shells[lay[p.index].value], "prof", None)
            if not prof:
                continue
            prof = prof[0]
            c, f = co[list(p.vertices)], fn[p.index]
            u = c[:, [0, 2]].mean(0)
            u /= max(np.linalg.norm(u), 1e-6)
            fr, fy = f[0] * u[0] + f[2] * u[1], f[1]
            if fr * fr + fy * fy < .95:                               # a cut face
                continue
            rr = np.hypot(c[:, 0], c[:, 2])
            best = None
            for i in range(len(prof) - 1):
                (y0, r0), (y1, r1) = prof[i], prof[i + 1]
                L = math.hypot(y1 - y0, r1 - r0)
                if L < 1e-6:
                    continue
                q = np.array([(r1 - r0) / L, (y1 - y0) / L])           # along the segment: (r, y)
                e = np.abs((rr - r0) * q[1] - (c[:, 1] - y0) * q[0]).max() + 9 * (1 - abs(fr * q[1] - fy * q[0]))
                t = ((rr - r0) * q[0] + (c[:, 1] - y0) * q[1]) / L
                e += np.clip(np.maximum(-t, t - 1), 0, None).max() * L
                if best is None or e < best[0]:
                    best = (e, i, t)
            e, i, t = best
            if e > 1.2:
                continue
            own = np.array([fr, fy]) / math.hypot(fr, fy)

            def at(j):                                                # the normal at profile point j, from this face's side
                k_ = j - 1 if j == i else j
                if not 0 <= k_ < len(prof) - 1:
                    return own
                (a0, b0), (a1, b1) = prof[k_], prof[k_ + 1]
                L = math.hypot(a1 - a0, b1 - b0)
                if L < 1e-6 or min(b0, b1) < .01:
                    return own
                o = np.array([a1 - a0, b0 - b1]) / L
                (c0, d0), (c1, d1) = prof[i], prof[i + 1]
                if np.dot(np.array([c1 - c0, d0 - d1]), own) < 0:
                    o = -o
                return (own + o) / np.linalg.norm(own + o) if np.dot(own, o) > .85 else own
            n0, n1 = at(i), at(i + 1)
            for li, tt, v in zip(p.loop_indices, np.clip(t, 0, 1), c):
                h = math.hypot(v[0], v[2])
                w = np.array([v[0], v[2]]) / h if h > .01 else u
                q = n0 * (1 - tt) + n1 * tt
                out[li] = [q[0] * w[0], q[1], q[0] * w[1]]
        out = out @ M
        me.normals_split_custom_set([tuple(v / max(np.linalg.norm(v), 1e-9)) for v in out])
        return True


class Repaint(Parts):
    """Parts whose measured shape stays (pads fitted to each gun's stock): new materials and details on the old mesh,
    its normals kept. like=(nodes): the same part fitted to other guns, given this one's place in the texture."""
    def __init__(self, texname, names, tex_to=None):
        self.texname, self.name = texname, texname.split("/")[-1]
        self.decals, self.nodes, self.mats, self.joins = [], {}, dict(MATS), {}
        self.k = PARTS[names[0]][1]
        self.kw = dict(round=True, size=next((PARTS[n][2]["size"] for n in names if "size" in PARTS[n][2]), (512, 512)))
        self.like, self.ob = {}, {}
        for nm in names:
            fn, k, kw = PARTS[nm]
            for q in (nm,) + tuple(kw.get("like", ())):
                m = next(m for m in sorted(models) if m.startswith("GunsOfTien") and models[m]["mesh"].endswith("|" + q))
                f = rel("/models_X/", models[m]["mesh"].split("|")[0], ".fbx")
                self.ob[q] = o = self.load(f, q)
                n = self.nodes[q] = PNode(self, q, f, FLIP @ R["plain"] @ o.matrix_world, self.texpath(texname))
            self.like[nm] = kw.get("like", ())
            n = self.nodes[nm]
            n.old = Node(self, nm, n.file, n.G, self.ob[nm].data, None).shells
            n.mats = ["hpoly"] * len(n.old)
            fn(n)

    def flat(self, nm):
        """(vertices in mm, loop triangles as vertices, as loops)"""
        me = self.ob[nm].data
        me.calc_loop_triangles()
        V = np.array([(self.nodes[nm].G @ v.co)[:] for v in me.vertices]) / self.k
        F, L = [list(t.vertices) for t in me.loop_triangles], [list(t.loops) for t in me.loop_triangles]
        T = V[F]
        if (np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]) * T.mean(1)).sum() < 0 or self.nodes[nm].G.determinant() < 0:
            F, L = [f[::-1] for f in F], [f[::-1] for f in L]
        return V, np.array(F), np.array(L)

    def collect(self):
        data, self.tri = {}, {}
        for nm in self.like:
            n = self.nodes[nm]
            V, F, L = self.flat(nm)
            S = self.shells_of(nm, V, F)
            self.tri[nm] = (V, F, L)
            data[nm] = dict(V=V, F=F, S=S, UV=np.zeros((len(F), 3, 2)), mats=n.mats, rgbs=[None] * len(n.old), old=n.oldtex)
        return data

    def unwrapped(self, uvs):
        from mathutils.bvhtree import BVHTree
        for nm in self.like:
            V, F, L = self.tri[nm]
            me = self.ob[nm].data
            S = self.shells_of(nm, V, F)
            self.setuv(nm, L, uvs[nm])
            self.facet(nm, S, L)
            for q in self.like[nm]:
                V2, F2, L2 = self.flat(q)
                m2 = self.ob[q].data
                if [tuple(p.vertices) for p in m2.polygons] == [tuple(p.vertices) for p in me.polygons]:
                    for a, b in zip(me.uv_layers.active.data, m2.uv_layers.active.data):   # the same mesh, fitted
                        b.uv = a.uv
                    self.facet(q, S, L)
                    continue
                self.nodes[q].old = Node(self, q, self.nodes[q].file, self.nodes[q].G, m2, None).shells
                S2 = self.shells_of(q, V2, F2)                         # the same pieces, cut into other triangles
                assert S2.max() == S.max(), q
                uv = np.zeros((len(F2), 3, 2))
                for i in range(S.max() + 1):
                    J, I = np.nonzero(S == i)[0], np.nonzero(S2 == i)[0]
                    A, B = V[F[J]], V2[F2[I]]
                    lo, sz = A.min((0, 1)), np.ptp(A, axis=(0, 1))
                    B = (B - B.min((0, 1))) / np.maximum(np.ptp(B, axis=(0, 1)), .05) * sz + lo
                    NA, NB = (np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]) for T in (A, B))
                    NA, NB = (N / np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None] for N in (NA, NB))
                    size = np.linalg.norm(np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]), axis=1)
                    tree = BVHTree.FromPolygons([tuple(v) for v in A.reshape(-1, 3)], [(3 * a, 3 * a + 1, 3 * a + 2) for a in range(len(A))])
                    for t, n2, i2 in zip(B, NB, I):
                        near = [h for r_ in (2, 8, 300) for h in tree.find_nearest_range(Vector(t.mean(0)), r_)]
                        h = min(near, key=lambda h: h[3] + 14 * (1 - NA[h[2]].dot(n2)) + (3 if size[h[2]] < .3 else 0))[2]
                        a, u, v = A[h][0], A[h][1] - A[h][0], A[h][2] - A[h][0]
                        M = np.linalg.lstsq(np.stack([u, v], 1), (t - a).T, rcond=None)[0]   # its corners in that triangle's plane
                        c = uvs[nm][J[h]]
                        uv[i2] = c[0] + M[0][:, None] * (c[1] - c[0]) + M[1][:, None] * (c[2] - c[0])
                self.setuv(q, L2, uv)
        print("  %s repainted" % ", ".join(self.nodes))
        return dict.fromkeys(self.nodes)

    def shells_of(self, nm, V, F):
        who = {tuple(v): i for i, s in enumerate(self.nodes[nm].old) for v in np.round(s.V, 2)}
        return np.array([who[tuple(np.round(V[f[0]], 2))] for f in F])

    def facet(self, nm, S, L):
        """Flat shading for the pieces a spec names (n.flat): boxes the old model shaded smooth."""
        flat = getattr(self.nodes[nm], "flatten", None) or next((self.nodes[d].flatten for d in self.like if nm in self.like[d] and hasattr(self.nodes[d], "flatten")), ())
        if flat:
            me = self.ob[nm].data
            out = [c.vector.copy() for c in me.corner_normals]
            for i, l in zip(S, L):
                if i in flat:
                    p = me.polygons[self.poly(me)[int(l[0])]]
                    for q in p.loop_indices:
                        out[q] = p.normal.copy()
            me.normals_split_custom_set(out)

    def poly(self, me):
        if getattr(self, "_poly", (None,))[0] != me.name:
            self._poly = (me.name, {l: p.index for p in me.polygons for l in p.loop_indices})
        return self._poly[1]

    def setuv(self, nm, L, uv):
        lay = self.ob[nm].data.uv_layers.active.data
        for l, q in zip(L.reshape(-1), uv.reshape(-1, 2)):
            lay[int(l)].uv = q


def run():
    media, args = None, list(core.argv)
    if args and args[0] == "--out":
        media, args = args[1], args[2:]
    for f in sorted(os.listdir(HERE)):
        if f.startswith("attach_") and f.endswith(".py"):
            exec(compile(open(os.path.join(HERE, f), encoding="utf-8").read(), f, "exec"), globals())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    want = re.compile(args[0] if args else "")
    groups = {}
    for m in sorted(models):
        nm = models[m]["mesh"].split("|")[-1]
        if nm in PARTS and m.startswith("GunsOfTien") and "/parts/" in models[m]["mesh"]:
            groups.setdefault(tex[m], {})[nm] = 1
    seen, jobs = set(), []
    for t, ns in groups.items():
        ns = [n for n in ns if n not in seen]
        if any(want.search(n) for n in ns):
            seen.update(ns)
            jobs.append((Repaint if PARTS[ns[0]][2].get("repaint") else Parts)(t, ns))
    data = [j.collect() for j in jobs]
    with ThreadPoolExecutor(8) as ex:
        uvs = list(ex.map(lambda q: q[0].paint(q[1], media), zip(jobs, data)))
    whole, meshes = jobs[0], {}
    for j, uv in zip(jobs, uvs):
        for n in j.nodes.values():
            n.k = j.k
        meshes.update(j.unwrapped(uv))
        whole.nodes.update(j.nodes)
    whole.write(meshes, media)


if __name__ == "__main__":
    run()
