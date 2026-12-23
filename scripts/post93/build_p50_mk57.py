"""KelTec P50 and CMMG Banshee Mk57 (5 in and 8 in) (Blender 5.2, headless), build_ar57.py's way.

    blender -b --factory-startup -P scripts/post93/build_p50_mk57.py [-- GUN ...]

User, 2026-12-20, from the list of 5.7x28mm guns: "Let's do P50 and Banshee Mk57"; the Banshee with both barrels,
semi-automatic; the P50 as the real pistol. Drawn with build_ar57.py's `Kit` on patches of GoM's M4A1 texture.

P50 (KelTec, 2021): a straight blowback pistol whose upper hinges up off the frame, the P90's 50-round magazine lying
between them. 15 in long, 6.7 high, 2 wide, 9.6 in barrel (Wikipedia). Frame of its tables: (L, H) real mm on
references/p50/search/keltec_p50_pistol_left_side/01.jpg (KelTec's studio photo, left side, level, 1086 px): L back
from the muzzle (x 138), H up with the bore at 100 (row 168), 2.153 px a mm from the published 15 in (818 px); the
magazine then reads 24 mm thick, as ours. Held as a pistol, so exported turned (x, z negated: build_mp7.py `turned`).
Widths: the published 2 in over the frame (our magazine is 46 mm); the upper's and the grip's by eye. The round
holes, rail, bottom rail, guard and grip are read off that photo; the sight nubs at the rail's ends are its bumps
(their shape a guess); the port plate on the right (P50_BOLT) is a guess: no right-side photo was measured.

Banshee Mk57 (CMMG, 2018): an AR pistol / SBR, radial delayed blowback, on the Five-seveN's magazines in a dedicated
lower. On GoM's M4A1 at its own size: upper receiver, bolt, grip, trigger and the rear of the lower stay; the
carrying handle, barrel group, buffer tube, M4 stock and the STANAG magazine well go. Drawn straight in GoM's mm
(y ahead of the grip, z up). References: references/mk57/m1_right.jpg (CMMG's studio photo of the 8 in gun with the
RipStock out, right side, 3931 px, about 6.2 px a mm from the rail's pitch and the pins) for the 8 in: handguard 179
mm, brake tip 222 mm ahead of the upper; .../cmmg_banshee_mk57_5_7x28_left_side/08.jpg (the 5 in pistol, 931 px) for
the 5 in: handguard 116 mm, tip 160 mm. The magazine well (a short well with a slanting brace to the lower's front),
the RipStock (a fixed housing, the butt sliding on two rods: 82 mm, CMMG's 18.5 / 21.75 in) and the handguards'
slots are simplified from those two photos; widths are an AR's. Flip-up sights (the gun ships with none): the
AR-57's generic pair.

Writes per gun (P = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    P/models_X/weapons/firearms/GunsOfTienPost93_<GUN>.fbx   P50_BODY, _BOLT, _HANDLE (the charging handle at the
                                                             rear); BANSHEE5 / BANSHEE8 _BODY (sights up), _BODY_FD
                                                             (folded), _BOLT (GoM's), _STOCK
    scripts/post93/<gun>_points.json
"""

import json
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import build_ar57 as ar  # noqa: E402
import build_mp7 as kit  # noqa: E402

sr, mk, hk = ar.sr, ar.mk, ar.hk
R, DARK = ar.R, ar.DARK
P93 = ar.P93
GUNS = ["P50", "BANSHEE5", "BANSHEE8"]
P50_ORIGIN = (333.0, 42.0)                 # the hand: the back strap's top under the beavertail (L, H)
MK57 = {"BANSHEE5": dict(hg=116.0, tip=160.0), "BANSHEE8": dict(hg=179.0, tip=222.0)}   # ahead of the upper's front
RECV_FRONT, RAIL_Z = 218.5, 66.0           # GoM's upper's front; the flat top's rail spine (crossbar tops at 73)
STOCK_TRAVEL = 82.0
TURN = [-180.0, 0.0, -180.0]
# the P50's trigger blade (L, H): front edge from the root down to the tip, then the back edge up again
TRIGGER = [(229.4, 49.0), (228.5, 43.5), (229.0, 40.0), (230.8, 36.0), (231.8, 32.0), (232.2, 29.0), (231.8, 26.0),
           (230.4, 24.0), (229.0, 22.0), (228.1, 20.2), (230.8, 20.2), (232.7, 22.0), (233.6, 24.0), (235.0, 26.5),
           (235.5, 30.0), (235.5, 49.0)]


class Frame(ar.Kit):
    """ar.Kit in a plain frame: y = y0 + sy L, z = z0 + H."""

    def __init__(self, bm, uv, bore, groove=None, y0=0.0, sy=1.0, z0=0.0):
        super().__init__(bm, uv, bore, groove)
        self.y0, self.sy, self.z0 = y0, sy, z0

    def Y(self, L):
        return self.y0 + self.sy * L

    def Z(self, H):
        return self.z0 + H

    def xprism(self, patch, poly, xa, xb):
        """A prism across the gun of an outline [(L, H)]."""
        rings = [[self.bm.verts.new((x * R, self.Y(L) * R, -self.Z(H) * R)) for L, H in poly] for x in (xa, xb)]
        hk._skin(self.bm, self.uv, patch, rings)


def flip_sights(k, black, front, rear, top, up, back):
    """build_ar57.add_sights in any frame: front / rear = each base's start along the frame's first axis (14 mm on),
    top = the rail's crossbar tops, back = +1 when that axis grows towards the butt (the folded leaf lies back)."""
    line = top + ar.SIGHT_LINE
    if not up:
        k.box(black, front, front + 14.0, top - 1.0, top + 4.0, -7.0, 7.0)
        a = front + 14.0 if back > 0 else front - 16.0
        k.box(black, a, a + 16.0, top - 0.5, top + 2.5, -6.0, 6.0)
        k.box(black, rear, rear + 14.0, top - 1.0, top + 3.0, -7.0, 7.0)
        return
    c = front + 7.0
    k.box(black, front, front + 14.0, top - 1.0, top + 8.0, -7.0, 7.0)
    for s in (-1.0, 1.0):
        k.box(black, c - 3.5, c + 3.5, top + 7.0, line + 3.0, s * 4.2, s * 6.4)
    k.box(black, c - 1.0, c + 1.0, top + 7.0, line, -0.9, 0.9)
    c = rear + 7.0
    k.box(black, rear, rear + 14.0, top - 1.0, top + 8.0, -7.0, 7.0)
    k.box(black, c - 1.6, c + 1.6, top + 7.0, line + 4.5, -6.2, 6.2)
    k.box(DARK, c - 1.8, c + 1.8, line - 2.2, line + 2.2, -2.2, 2.2)


def inset(poly, d):
    """The outline moved in by d (each corner along its bisector)."""
    n = len(poly)
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
    sg = 1.0 if area > 0 else -1.0
    out = []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = poly[i - 1], poly[i], poly[(i + 1) % n]
        l1, l2 = math.hypot(bx - ax, by - ay) or 1.0, math.hypot(cx - bx, cy - by) or 1.0
        n1 = (-(by - ay) / l1 * sg, (bx - ax) / l1 * sg)
        n2 = (-(cy - by) / l2 * sg, (cx - bx) / l2 * sg)
        mx, my = n1[0] + n2[0], n1[1] + n2[1]
        m = math.hypot(mx, my) or 1.0
        k = min(1.8, 1.0 / max(0.35, m / 2.0))
        out.append((bx + mx / m * d * k, by + my / m * d * k))
    return out


def rounded(poly, r, n=3):
    """The outline with every corner rounded: a curve of n steps from r before the corner to r after it (less on
    short edges)."""
    out = []
    m = len(poly)
    for i in range(m):
        (ax, ay), (bx, by), (cx, cy) = poly[i - 1], poly[i], poly[(i + 1) % m]
        l1, l2 = math.hypot(ax - bx, ay - by) or 1.0, math.hypot(cx - bx, cy - by) or 1.0
        d1, d2 = min(r, 0.45 * l1), min(r, 0.45 * l2)
        px, py = bx + (ax - bx) / l1 * d1, by + (ay - by) / l1 * d1
        qx, qy = bx + (cx - bx) / l2 * d2, by + (cy - by) / l2 * d2
        for j in range(n + 1):
            t = j / n
            out.append(((1 - t) ** 2 * px + 2 * t * (1 - t) * bx + t * t * qx,
                        (1 - t) ** 2 * py + 2 * t * (1 - t) * by + t * t * qy))
    return out


def round_rect(xa, xb, za, zb, r, seg=4):
    """A rounded rectangle's cross-section [(x, H)] (convex, for Kit.prism)."""
    pts = []
    for cx, cz, a0 in ((xb - r, zb - r, 0.0), (xa + r, zb - r, 90.0), (xa + r, za + r, 180.0), (xb - r, za + r, 270.0)):
        for j in range(seg + 1):
            a = math.radians(a0 + 90.0 * j / seg)
            pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def slab(k, patch, outline, half, bevel, x0=0.0):
    """A part cut from its side outline [(L, H)], `half` wide each side of x0, its edges rounded over `bevel` (a
    quarter round in three steps; one chamfer read as a flat plate: user, 2026-12-20, "P50 needs more curves")."""
    steps = [(math.sin(math.radians(a)), 1.0 - math.cos(math.radians(a))) for a in (90.0, 60.0, 30.0, 0.0)]
    left = [(-(half - bevel) - bevel * sn, inset(outline, bevel * cs) if cs > 1e-6 else outline) for sn, cs in steps]
    rings = [[k.bm.verts.new(((x0 + x) * R, k.Y(L) * R, -k.Z(H) * R)) for L, H in ring]
             for x, ring in left + [(-x, ring) for x, ring in reversed(left)]]
    small = left[0][1]
    n = len(outline)
    faces = []
    for a, b in zip(rings, rings[1:]):
        faces += [k.bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
    # the two caps cut into triangles here: left as one many-sided face, a concave outline's notch was filled in
    # (the P50's guard opening, 2026-12-20)
    for ring in (rings[0], rings[-1]):
        for tri in tessellate_polygon([[Vector((L, H, 0.0)) for L, H in small]]):
            faces.append(k.bm.faces.new([ring[i] for i in tri]))
    sr.paint(k.uv, patch, faces)


def ribbon(path, width):
    """The outline of a strip `width` wide along a path [(L, H)]."""
    left, right = [], []
    for i, (x, y) in enumerate(path):
        (ax, ay), (bx, by) = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]
        l = math.hypot(bx - ax, by - ay) or 1.0
        nx, ny = -(by - ay) / l * width / 2.0, (bx - ax) / l * width / 2.0
        left.append((x + nx, y + ny))
        right.append((x - nx, y - ny))
    return left + right[::-1]


def mesh_object(name, bm, like):
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])    # the slabs' outline caps
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    o.matrix_world = like.matrix_world.copy()
    bpy.context.scene.collection.objects.link(o)
    return o


def new_part(name, like, bore, draw, **frame):
    bm = bmesh.new()
    draw(Frame(bm, bm.loops.layers.uv.new("UVMap"), bore, **frame))
    return mesh_object(name, bm, like)


def gom_m4():
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=f"{sr.GOM}/models_X/weapons/firearms/M4A1.fbx")
    return before, {o.name.split(".")[0]: o for o in set(bpy.data.objects) - before if o.type == 'MESH'}


def g(v):
    return round(v * R, 4) + 0.0


# ---------------------------------------------------------------------------------------------------------------
def build_p50():
    before, objs = gom_m4()                 # only for GoM's node matrix
    like = objs["M4A1_BODY"]
    L0, H0 = P50_ORIGIN
    fr = dict(y0=L0, sy=-1.0, z0=-H0)
    black, steel, groove = ar.grey_patch(0.14), ar.grey_patch(0.24), ar.grey_patch(0.075)
    B = 100.0 - H0

    def body(k):
        # Pass 1 (user, 2026-12-20, on the first boxes beside the photo: "P50 needs more detail and more curves. that
        # looks terrible."): every part a bevelled slab of its outline on the photo (photo_edges.py "p50", by column
        # and by row), no boxes: the forend sweeping down into the guard, the raked grip with KelTec's waffle panels,
        # a curved trigger, the hinge block, screws, the swept line along the forend.
        # Pass 2 (user on pass 1: "P50 needs more curves"): the outlines' corners rounded (`rounded`), every slab's
        # edge a quarter round (grip, frame, housing near half their width: no flat plates), the shroud a rounded
        # tube, the forend's sculpted bulge a raised lens, a curved guard.
        k.groove = groove
        # the upper: the barrel shroud with its nine holes a side, the rail on its riser, the muzzle
        k.prism(black, round_rect(-19.0, 19.0, 86.0, 105.0, 7.5), 7.0, 300.0)
        k.prism(black, round_rect(-17.0, 17.0, 88.0, 104.0, 7.5), 4.0, 8.0)
        # the shroud's flat underside closed onto the magazine (gap_scan.py 2026-12-20: 1.6 mm of daylight above it)
        k.box(black, 28.0, 278.0, 82.5, 88.0, -15.0, 15.0)
        k.box(black, 12.5, 366.0, 104.0, 110.5, -8.0, 8.0)
        k.rail(black, 366.0, 12.5, "top", None, 10.5)
        for i in range(9):
            for s in (-1.0, 1.0):
                k.disc(steel, s * 19.0, 39.0 + 19.6 * i, 96.5, 7.0, out=0.25)    # each hole's bright chamfer,
                k.disc(DARK, s * 19.0, 39.0 + 19.6 * i, 96.5, 5.9, out=0.5)      # then the hole
        k.lathe(steel, [(14.0, 7.0), (2.0, 7.0), (0.0, 5.5), (0.0, 3.0)])
        k.box(black, 14.0, 20.0, 116.5, 122.0, -1.5, 1.5)                       # the sight nubs at the rail's ends
        for s in (-1.0, 1.0):
            k.box(black, 356.0, 362.0, 116.5, 122.0, s * 3.0, s * 6.5)
        # the hinge block at the front, the frame sweeping down to the guard, the housing behind the magazine
        slab(k, black, rounded([(5.5, 88.0), (5.5, 48.0), (30.0, 43.5), (30.0, 88.0)], 5.0), 22.0, 6.0)
        slab(k, black, rounded([(10.0, 62.0), (10.0, 48.0), (30.0, 43.0), (98.0, 43.0), (99.0, 35.5),
                                (120.0, 30.8), (150.0, 25.7), (180.0, 21.0), (203.0, 17.2), (206.5, 21.0),
                                (205.0, 32.0), (205.0, 42.0), (208.0, 46.0), (212.0, 47.5),
                                (250.0, 47.0), (306.0, 43.0), (313.0, 48.5), (334.0, 48.0),
                                (342.0, 54.0), (341.0, 62.0)], 4.0), 24.0, 7.0)
        slab(k, black, rounded([(274.5, 60.0), (339.0, 60.0), (346.0, 70.0), (357.0, 80.0), (366.0, 87.0),
                                (366.0, 105.0), (274.5, 105.0)], 6.0), 21.0, 7.0)   # 274.5: onto the magazine's back
        k.rail(black, 96.0, 31.0, "bottom", None, 57.0)
        # the forend's sculpted bulge on each side: a raised lens sweeping from the magazine's line down to the guard
        lens = rounded([(104.0, 58.0), (150.0, 57.0), (188.0, 51.0), (207.0, 38.0), (204.0, 23.0), (176.0, 28.0),
                        (140.0, 38.0), (112.0, 48.0)], 8.0)
        for s in (-1.0, 1.0):
            slab(k, black, lens, 2.4, 2.2, x0=s * 23.4)
        # the guard: a round bar curving up into the grip; the curved trigger
        slab(k, black, ribbon([(205.0, 21.0), (208.0, 17.6), (220.0, 16.6), (244.0, 16.4), (256.0, 17.4),
                               (262.0, 21.0), (264.0, 27.0)], 3.8), 5.5, 1.8)
        # The trigger (user on pass 2, 2026-12-20: "fix the trigger"; it was a thin strip bowed the wrong way): its
        # outline row by row from the photo (photo_edges.py p50 --rows, every 2 mm of H 20-46): a straight back at L
        # 235.5 turning forward into the tip, a hollow front (L 228.5 at the root, 232.2 at H 29, 228.1 at the tip).
        # The wall behind it (the grip's root, L 241-246) closes the opening where the photo has it: L 205-244.
        slab(k, steel, TRIGGER, 2.6, 1.0)
        slab(k, black, rounded([(240.0, 49.0), (241.3, 44.0), (246.2, 27.0), (243.0, 20.0), (262.0, 15.5),
                                (268.0, 49.0)], 3.0), 10.0, 4.0)
        # the grip: raked, an oval in section, rounded heel and toe; waffle panels in four rows of three
        slab(k, black, rounded([(257.0, 47.0), (264.0, 3.4), (276.0, -21.2), (285.0, -44.0), (289.0, -52.3),
                                (336.0, -49.1), (337.5, -36.0), (324.0, -8.7), (306.0, 22.0), (297.0, 47.0)], 5.0),
             13.5, 8.5)
        for row in range(4):
            h = -2.0 - 11.5 * row
            lf, lb = 264.0 + (3.4 - h) * 24.0 / 55.7, 306.0 + (22.0 - h) * 30.0 / 56.0
            for col in range(3):
                c = lf + (lb - lf) * (0.27 + 0.23 * col)
                for s in (-1.0, 1.0):
                    k.box(groove, c - 3.8, c + 3.8, h - 3.4, h + 3.4, s * 12.6, s * 13.9)
        for s in (-1.0, 1.0):                                                   # the screws
            for L, H, r in ((18.0, 52.0, 3.6), (150.0, 58.0, 2.2), (226.0, 54.0, 2.2), (300.0, 56.0, 2.2),
                            (352.0, 94.0, 2.4)):
                k.disc(steel, s * (21.9 if L < 30.0 else 23.9 if L < 290.0 else 20.9), L, H, r)
            for L, H in ((276.0, -2.0), (309.0, 4.0), (291.0, -40.0), (325.0, -38.0)):
                k.disc(steel, s * 13.4, L, H, 1.9)

    def bolt(k):
        k.box(steel, 285.0, 315.0, 90.0, 100.0, -19.5, -18.6)

    def handle(k):
        slab(k, black, rounded([(364.0, 88.0), (373.0, 87.5), (378.0, 95.0), (378.0, 110.0), (373.0, 114.0),
                                (364.0, 114.0)], 3.0), 11.0, 4.0)
        for s in (-1.0, 1.0):
            slab(k, black, [(368.0, 97.0), (378.0, 97.0), (378.0, 110.0), (368.0, 110.0)], 3.0, 1.0, x0=s * 13.0)

    out = [new_part("P50" + n, like, B, f, **fr) for n, f in (("_BODY", body), ("_BOLT", bolt), ("_HANDLE", handle))]
    for o in out:                           # held as a pistol: turned half round about the barrel's axis
        for v in o.data.vertices:
            v.co.x, v.co.z = -v.co.x, -v.co.z
    for o in set(bpy.data.objects) - before:
        if o not in out:
            bpy.data.objects.remove(o)

    def P(L, H, x=0.0):
        return [g(x), g(L0 - L), g(H - H0)]
    pts = kit.handgun_points({
        "muzzle": {"offset": P(0.0, 100.0), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": P(7.0, 100.0), "rotate": [0.0, 0.0, 0.0]},
        "magazine": {"offset": P(5.5, 61.5)},
        "scope": {"offset": [0.0, g(L0 - 200.0), round(g(116.0 - H0) - 0.0032, 4)]},
        "bolt_fired": {"offset": [0.0, -0.0099, 0.0], "rotate": [0.0, 0.0, 0.0]},
        "handle_back": {"offset": [0.0, g(-40.0), 0.0], "rotate": [0.0, 0.0, 0.0]},
    })
    # the bottom rail (L 31-96), in the turned gun's space: foregrips 0.4-0.6 / 1000 into its teeth, the pistol lights
    # and lasers 0.4-2.8 (GoM's own 0.5-1.8; trial fit 2026-12-24)
    pts["foregrip"] = {"offset": [0.0, 0.1625, -0.0018], "rotate": list(kit.TURN)}
    pts["underbarrel"] = {"offset": [0.0, 0.169, 0.0024], "rotate": [0.0, 0.0, 0.0]}
    pts["_extras"] = {"k": R, "handgun_hold": True, "photo_origin_mm": [L0, H0], "length_mm": 380.0,
                      "trigger_outline": TRIGGER, "guard_opening": [205.0, 244.0, 19.6, 47.5],
                      "photo_map": "L = (x - 138) / 2.153, H = 100 + (168 - y) / 2.153"}
    return out, pts


# ---------------------------------------------------------------------------------------------------------------
def build_mk57(gun):
    hg, tip = RECV_FRONT + MK57[gun]["hg"], RECV_FRONT + MK57[gun]["tip"]
    before, objs = gom_m4()
    body = objs["M4A1_BODY"]
    bm = bmesh.new()
    bm.from_mesh(body.data)
    uv = bm.loops.layers.uv.active
    comps = sr.islands(bm)
    brl = max((c for c in comps if min(sr.gy(v) for v in c) >= 212.0 and max(v.co.x for v in c) / R < 12.0),
              key=lambda c: max(sr.gy(v) for v in c) - min(sr.gy(v) for v in c))
    zs = [sr.gz(v) for v in brl]
    B = (min(zs) + max(zs)) / 2.0
    recv = next(c for c in comps if min(sr.gz(v) for v in c) < -5.0 and max(sr.gz(v) for v in c) < 31.0
                and min(sr.gy(v) for v in c) < 12.0 and max(sr.gy(v) for v in c) > 130.0)
    steel, black, groove = ar.flat_patch(bm, uv, brl), ar.flat_patch(bm, uv, recv), ar.flat_patch(bm, uv, recv, 0.6)
    drop = []
    for c in comps:
        ys, zs = [sr.gy(v) for v in c], [sr.gz(v) for v in c]
        handle = min(zs) >= 50.0 and max(ys) > 14.0                     # the carrying handle and its rail
        tube = max(ys) <= 14.0 and min(ys) < -100.0                     # the buffer tube (the RipStock's is short)
        well = len(c) > 150 and 110.0 < min(ys) < 125.0 and max(ys) < 222.0 and min(zs) < -30.0   # the STANAG well
        if handle or tube or well or min(ys) >= 212.0:
            drop.append(c)
    bmesh.ops.delete(bm, geom=[v for c in drop for v in c], context='VERTS')
    old = set(bm.faces)
    k = Frame(bm, uv, B, groove)
    # the flat top's rail, on over the handguard
    k.box(black, 13.0, RECV_FRONT, 58.0, RAIL_Z, -8.0, 8.0)             # 58: into the upper (a 1.4 mm slit at 61.5)
    k.rail(black, 13.0, hg - 2.0, "top", None, RAIL_Z - B)
    # the lower's front and the pistol-magazine well with its slanting brace
    k.box(black, 116.0, RECV_FRONT - 0.2, 5.0, 31.0, -17.0, 17.0)       # GoM's well's width: its catches sit on it
    k.xprism(black, [(118.0, 24.0), (118.0, -43.0), (187.0, -43.0), (192.0, -38.0), (192.0, 24.0)], -16.0, 16.0)
    k.xprism(black, [(190.0, 24.0), (190.0, -14.0), (218.0, 12.0), (218.0, 24.0)], -15.0, 15.0)
    # the RipStock's fixed housing and the castle nut
    k.loft(black, [(-97.0, 54.0, 34.0, 11.0), (-93.0, 58.0, 30.0, 14.5), (9.0, 58.0, 30.0, 14.5)], 7.0)    # eight-sided,
    # its rear rounded off; the rods run 2 mm into its sides
    k.lathe(steel, [(2.0, 17.0), (11.0, 17.0)])
    # the handguard: a slim octagon with M-LOK slots at the bore's height; the 5 in's hand stop under its nose
    zb, zt = 23.2, RAIL_Z
    k.prism(black, [(8.0, zb), (19.0, zb + 9.0), (19.0, zt - 8.0), (10.0, zt), (-10.0, zt), (-19.0, zt - 8.0),
                    (-19.0, zb + 9.0), (-8.0, zb)], RECV_FRONT - 1.0, hg)
    a = RECV_FRONT + 22.0
    while a + 30.0 < hg - 10.0:
        for s in (-1.0, 1.0):
            k.box(DARK, a, a + 30.0, 46.0, 53.0, s * 18.5, s * 19.4)
        k.box(DARK, a, a + 30.0, zb - 0.4, zb + 0.5, -3.5, 3.5)
        a += 38.0
    if gun == "BANSHEE5":
        k.box(black, hg - 5.0, hg, 11.0, zb + 2.0, -6.0, 6.0)
    # barrel and CMMG's brake
    k.lathe(steel, [(205.0, 9.0), (tip - 41.0, 9.0), (tip - 41.0, 3.0)])
    k.lathe(steel, [(tip - 42.0, 9.0), (tip - 42.0, 10.6), (tip - 3.0, 10.6), (tip, 9.2), (tip, 3.5)])
    for y in (tip - 30.0, tip - 16.0):
        for s in (-1.0, 1.0):
            k.disc(DARK, s * 10.5, y, B, 2.6)
    bmesh.ops.recalc_face_normals(bm, faces=[x for x in bm.faces if x not in old])
    out = []
    for name, up in (("_BODY", True), ("_BODY_FD", False)):
        b2 = bm.copy()
        old2 = set(b2.faces)
        flip_sights(Frame(b2, b2.loops.layers.uv.active, B, groove), black, hg - 20.0, 16.0, RAIL_Z + 7.0, up, -1.0)
        bmesh.ops.recalc_face_normals(b2, faces=[x for x in b2.faces if x not in old2])
        me = bpy.data.meshes.new(gun + name)
        b2.to_mesh(me)
        b2.free()
        o = bpy.data.objects.new(gun + name, me)
        o.matrix_world = body.matrix_world.copy()
        bpy.context.scene.collection.objects.link(o)
        out.append(o)
    bm.free()

    def stock(s):                           # the sliding part, drawn out: the butt on its two rods
        # user, 2026-12-20, on the first sheet's slab butt and square bars: "make the banshee stock... rounder":
        # the butt an eight-sided pad with a curved back and rounded heel and toe, the rods round
        s.loft(black, [(-182.0, 46.0, -40.0, 10.0), (-180.0, 56.0, -50.0, 13.0), (-176.0, 60.0, -54.0, 14.5),
                       (-164.0, 60.0, -54.0, 14.5), (-161.0, 56.0, -48.0, 12.0)], 6.0)
        for side in (-1.0, 1.0):
            sr.lathe(s.bm, s.uv, steel, 44.5, [(-166.0, 3.8), (-60.0, 3.8)], seg=14, axis_x=side * 16.0)
            sr.lathe(s.bm, s.uv, black, 44.5, [(-166.0, 5.4), (-158.0, 5.4)], seg=14, axis_x=side * 16.0)   # collars
    out.append(new_part(gun + "_STOCK", body, B, stock))
    bolt = objs["M4A1_BOLT"]
    bolt.name = bolt.data.name = gun + "_BOLT"
    out.append(bolt)
    for o in set(bpy.data.objects) - before:
        if o not in out:
            bpy.data.objects.remove(o)
    gom = ar.gom_points("M4A1")
    pts = {n: gom[n] for n in ("bolt_fired", "world")}
    # 3.5 mm off the handguard's flat: GoM's lights sat 1.9-2.2 x 0.001 deep at 2 mm (fit_audit.py, 2026-12-20)
    side, grip_y = 22.5, RECV_FRONT + MK57[gun]["hg"] * 0.5
    pts.update({
        "muzzle": {"offset": [0.0, g(tip), g(B)], "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": [0.0, g(tip - 42.0), g(B)], "rotate": [0.0, 0.0, 0.0]},
        # the Five-seveN's magazines are modelled in the pistol's (turned) space: turned back, their feed end (y
        # 21.6-61.6, 13.2 over their origin) against the well's front wall, under the bolt
        "magazine": {"offset": [0.0, g(128.4), g(17.5)], "rotate": list(TURN)},
        "stock": {"offset": [0.0, 0.0, 0.0], "rotate": [0.0, 0.0, 0.0]},
        "stock_folded": {"offset": [0.0, g(STOCK_TRAVEL), 0.0], "rotate": [0.0, 0.0, 0.0]},
        "scope": {"offset": [0.0, g(110.0), round(g(RAIL_Z + 7.0) - 0.0032, 4)], "rotate": [0.0, 0.0, 0.0]},
        "foregrip": {"offset": [0.0, g(grip_y), round(g(zb) + 0.0012, 4)], "rotate": [0.0, 0.0, 0.0]},
        "light_left": {"offset": [round(g(side) + 0.0007, 4), g(grip_y + 10.0), g(49.5)], "rotate": [0.0, 0.0, 0.0]},
        "laser_right": {"offset": [round(-g(side) - 0.0018, 4), g(grip_y + 10.0), round(g(49.5) - 0.0008, 4)],
                        "rotate": [0.0, 0.0, 0.0]},
    })
    pts["_extras"] = {"k": R, "bore_mm": round(B, 2), "handguard_mm": [RECV_FRONT, hg], "muzzle_mm": tip,
                      "length_mm": round(tip + 181.0, 1)}
    return out, pts


def main():
    if sr.GOM is None:
        sys.exit("Guns of Marz not found")
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for gun in (args or GUNS):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        objs, pts = build_p50() if gun == "P50" else build_mk57(gun)
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs:
            o.select_set(True)
        path = os.path.join(P93, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % gun)
        bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'MESH'})
        with open(os.path.join(HERE, gun.lower() + "_points.json"), "w") as fh:
            json.dump(pts, fh, indent=2)
            fh.write("\n")
        print("wrote", gun, [o.name for o in objs])


if __name__ == "__main__":
    main()
