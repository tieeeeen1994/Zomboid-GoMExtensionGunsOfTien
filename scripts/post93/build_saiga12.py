"""Saiga-12K: model and textures for GoM Extension: Guns of Tien's Post-93 add-on (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_saiga12.py [-- --samples 8]

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_SAIGA12.fbx            SAIGA12_BODY, SAIGA12_MOUNT (GoM's AK side mount
                                                                        as this gun's), SAIGA12_BOLT (bolt carrier and
                                                                        its handle), SAIGA12_STOCK (origin at the hinge
                                                                        pin on the receiver's left)
    M/models_X/weapons/magazines/GunsOfTienPost93_SAIGA12_magazines.fbx 12GMagazine5_SAIGA12, 12GMagazine8_SAIGA12,
                                                                        12GMagazine20_SAIGA12 (the drum; origin at
                                                                        the front of the lips)
    M/textures/weapons/GunsOfTienPost93/SAIGA12.png                     512
    M/textures/weapons/GunsOfTienPost93/SAIGA12_parts.png               256 (the box magazines)
    M/textures/weapons/GunsOfTienPost93/SAIGA12_drum.png                512 (the drum)
    scripts/post93/saiga12_points.json                                  attachment points (game space)

Izhmash's Saiga-12K (made from 1997): the 12 gauge Kalashnikov with the 430 mm barrel, an AK-74M pistol grip and
side-folding polymer stock (user, 2026-12-10: "Saiga-12 ... as the companion gun"). Coverage of every part by
photo: docs/saiga12_coverage.md.

Measured on R1 = references/saiga12/r1_saygakz_right.jpg (sayga.kz's studio photo of a Saiga-12K, the RIGHT side,
muzzle on the right, 1800 x 1473, black on white, level: the barrel keeps rows 571-611 over 300 px): 1.8516 px a mm
from the maker's 910 mm with the stock open (columns 72-1756). Three more published sizes then agree: the barrel is
21.6 mm thick (its muzzle thread is M22), the hinge is at L 676 (670 mm folded), the cover's front and the trunnion
at L 428 (the 430 mm barrel's breech). Frame (L, H) mm: L back from the muzzle (the thread protector's face,
column 1756), H up with the bore at H 100 (row 591). Outline by column and by row:
`python -I scripts/post93/saiga12_edges.py`; 5 mm grids of the lifted photo in references/saiga12/grids/r1_*.png
(made at the same 1.8516, so they read true).

The magazine in R1 is the factory FIVE round one (a straight box with a seam down its middle and two ribs under
the receiver: references/saiga12/search/saiga_12_factory_magazine_5_round_8_round/04.jpg); the eight round one is
longer and curved, read off references/saiga12/raw/c_016.jpg (see MAG8). The twenty round drum (user, 2026-12-10:
"where's the saiga 12 drum mag?") is MD Arms' MD-20, the first made for the gun: see DRUM_RAKE.

Guesses, named: every width (no straight top view was found: receiver and cover 33 mm as an AK's, handguard 48,
magazine 29 for a 22.5 mm rim in a single row, grip 28, stock 27 at the wrist to 32 at the butt), the bolt
carrier's travel (100 mm), the eight round magazine's lips, the depth of the stock's left pocket. The five passes
and what each one fixed: CLAUDE.md "Saiga-12K".
"""

import sys as _sys
_sys.dont_write_bytecode = True
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_mp7 as kit  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_SAIGA12.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_SAIGA12_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "saiga12_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "poly", "grip", "bright", "dark"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 655.0, 60.0                 # the pistol grip's rear-top (GoM's rifle origin rule)
WR = 16.5                            # the receiver's half width (an AK's 33 mm: a guess, see the docstring)
WC = 16.9                            # the cover's
WH = 24.0                            # the handguard's belly
WM = 14.5                            # the magazine's
NUT = 26.0                           # the thread protector's rear face: muzzle parts are drawn over it from here
BOLT_TRAVEL = 100.0                  # a guess: the port is 115 mm long and throws 76 mm cases
# pass 3: the hinge pin leans back 6 degrees (references/saiga12/l1_saygakz_left.jpg: its top 15 px behind its foot
# over 133 px), which is what lays the stock's slanting left pocket level over the receiver's side rail when folded
# (the pocket's middle then runs from L 646 / H 84 to L 520 / H 88, the rail L 520-630 / H 72-89); passes 0-2 had an
# upright pin at L 676 and 18.5 mm out
STOCK_PIVOT = (675.0, 80.0)          # a point on the hinge pin
HINGE_LEAN = 6.0                     # degrees, its top to the rear
HINGE_X = 17.0                       # the pin sits at the receiver's left wall, so the folded stock clears it
MAG_O = (434.0, 68.0)                # the magazines' origin: the front of the lips at the receiver's underside
# the optic mount (GoM's AK side mount drawn as this gun's, the AN-94's and PKM's way): clamped on the front of the
# left rail, an upright beside the cover, a bridge over it (the cover's top is H 136.7) reaching forward, GoM's
# optics on the seat. The seat's middle is 126 mm ahead of the origin, as the AN-94's since the user moved its
# optics forward (2026-12-10: "can we move the AN-94 sight positions a little bit forward? ... Maybe saiga 12 will
# also have to"); GoM's own AK-74 has them at about 150
MOUNT_CLAMP = (523.0, 603.0)
MOUNT_SEAT = (489.0, 569.0)
SCOPE_H = 147.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the bore at height H: profile [(L, radius)]."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def disc_x(b, L, H, r, x0, x1, seg=24, mat="steel"):
    x0, x1 = sorted((x0, x1))
    b.lathe("x", G(L, H), [(x0, 0.0), (x0, r), (x1, r), (x1, 0.0)], seg=seg, mat=mat)


def rod(b, a, c, r, seg=8, mat="steel", over=0.0):
    a, c = Vector(a), Vector(c)
    d = c - a
    n = d.length
    rot = Vector((0, 1, 0)).rotation_difference(d / n).to_matrix().to_4x4()
    b.lathe("y", (0, 0, 0), [(-over, 0.0), (-over, r), (n + over, r), (n + over, 0.0)], seg=seg, mat=mat,
            xf=Matrix.Translation(a) @ rot)


def band(centre, thick):
    c = PL(centre)
    outer, inner = [], []
    for i, (y, z) in enumerate(c):
        ya, za = c[max(i - 1, 0)]
        yb, zb = c[min(i + 1, len(c) - 1)]
        d = math.hypot(yb - ya, zb - za)
        ny, nz = -(zb - za) / d, (yb - ya) / d
        outer.append((y + ny * thick / 2, z + nz * thick / 2))
        inner.append((y - ny * thick / 2, z - nz * thick / 2))
    return outer, inner


def arc3(a, m, z, n=14):
    """Points along the circle through a, m, z, from a to z."""
    (x1, y1), (x2, y2), (x3, y3) = a, m, z
    d = 2.0 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    cx = ((x1 * x1 + y1 * y1) * (y2 - y3) + (x2 * x2 + y2 * y2) * (y3 - y1) + (x3 * x3 + y3 * y3) * (y1 - y2)) / d
    cy = ((x1 * x1 + y1 * y1) * (x3 - x2) + (x2 * x2 + y2 * y2) * (x1 - x3) + (x3 * x3 + y3 * y3) * (x2 - x1)) / d
    r = math.hypot(x1 - cx, y1 - cy)
    a0, a1, a2 = (math.atan2(y - cy, x - cx) for x, y in (a, m, z))
    while a1 < a0:
        a1 += 2 * math.pi
    while a2 < a0:
        a2 += 2 * math.pi
    if a1 > a2:                                    # the other way round
        a2 -= 2 * math.pi
    return [(cx + r * math.cos(a0 + (a2 - a0) * i / n), cy + r * math.sin(a0 + (a2 - a0) * i / n))
            for i in range(n + 1)]


def smooth(pts, k=4):
    """Catmull-Rom through pts, k steps a span (an open line)."""
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for j in range(k):
            t = j / k
            out.append(tuple(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                                    + (-a + 3 * b - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    out.append(pts[-1])
    return out


def ribbon(line, w0, w1):
    """A band along `line`, w0 wide at its start and w1 at its end: a closed outline."""
    left, right = [], []
    n = len(line) - 1
    for i, (x, y) in enumerate(line):
        xa, ya = line[max(i - 1, 0)]
        xb, yb = line[min(i + 1, n)]
        d = math.hypot(xb - xa, yb - ya)
        nx, ny = -(yb - ya) / d, (xb - xa) / d
        w = (w0 + (w1 - w0) * i / n) / 2.0
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + right[::-1]


def circle(L, H, r, n=16):
    return [(L + r * math.cos(2 * math.pi * i / n), H + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def step(a, b, v):
    t = min(max((v - a) / (b - a), 0.0), 1.0)
    return t * t * (3.0 - 2.0 * t)


def cut(ob, cutters):
    for c in cutters:
        n = len(ob.data.polygons)
        v0, vc = volume(ob)[0], volume(c)[0]
        mod = ob.modifiers.new("cut", 'BOOLEAN')
        mod.operation, mod.solver, mod.object = 'DIFFERENCE', 'EXACT', c
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        assert len(ob.data.polygons) > n // 2, "a cut emptied %s" % ob.name
        v1, bad = volume(ob)
        # a cutter taken for a cavity inside the part is added inside out, not cut (found on the cover's first build,
        # a slab whose 7 mm bevel folded its outline): the part then loses the cutter's whole volume
        assert bad == 0 and abs(v0) - abs(v1) < 0.98 * abs(vc), "a cut of %s went wrong (%d open edges)" % (ob.name, bad)
        bpy.data.objects.remove(c)
    # the solver hands back flat-shaded faces: the stock's sides (not quite flat, they taper) showed as wedges
    ob.data.shade_smooth()
    ob.data.set_sharp_from_angle(angle=math.radians(35))
    return ob


def loft(b, stations, mat="steel"):
    """A skin over cross-sections along the gun: stations [(L, [(x, H), ...])], every ring with as many points."""
    return loft3(b, [[(x, L, H) for x, H in ring] for L, ring in stations], mat)


def loft3(b, rings, mat="steel"):
    """A skin over rings of (x, L, H) points, every ring with as many points."""
    rings = [[b.bm.verts.new((x, L0 - L, H - H0)) for x, L, H in ring] for ring in rings]
    n = len(rings[0])
    faces = [b.bm.faces.new(rings[0][::-1]), b.bm.faces.new(rings[-1])]
    for ra, rb in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            faces.append(b.bm.faces.new((ra[i], ra[j], rb[j], rb[i])))
    return b._finish([v for r in rings for v in r], faces, mat, 0.0, None)


def arch(w, bottom, top, r, n=5, bottom_left=None):
    """An arched section: walls `w` either side of the middle from `bottom` (the left wall from `bottom_left`), the
    top corners rounded by r."""
    bottom_left = bottom if bottom_left is None else bottom_left
    r = max(min(r, top - max(bottom, bottom_left) - 0.5, w - 0.5), 0.5)
    pts = [(-w, bottom)]
    for i in range(n + 1):
        a = math.pi - (math.pi / 2.0) * i / n
        pts.append((-(w - r) + r * math.cos(a), (top - r) + r * math.sin(a)))
    for i in range(n + 1):
        a = math.pi / 2.0 - (math.pi / 2.0) * i / n
        pts.append(((w - r) + r * math.cos(a), (top - r) + r * math.sin(a)))
    pts.append((w, bottom_left))
    return pts


def round_rect(w, bottom, top, r, n=4, side=0):
    """A section with all four corners rounded by r: [(x, H)], from the bottom's left end round over the top; `side`
    more points up each straight side (for a ring whose points do not share one L)."""
    r = max(min(r, (top - bottom) / 2.0 - 0.3, w - 0.3), 0.3)
    out = []
    for k, (cx, cy, start) in enumerate(((-(w - r), bottom + r, 1.5 * math.pi), (-(w - r), top - r, math.pi),
                                         (w - r, top - r, 0.5 * math.pi), (w - r, bottom + r, 0.0))):
        for i in range(n + 1):
            a = start - 0.5 * math.pi * i / n
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        if k in (0, 2):
            h0, h1 = (bottom + r, top - r) if k == 0 else (top - r, bottom + r)
            out += [((-w if k == 0 else w), h0 + (h1 - h0) * (i + 1) / (side + 1)) for i in range(side)]
    return out


def volume(ob):
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    v, bad = bm.calc_volume(signed=True), sum(1 for e in bm.edges if not e.is_manifold)
    bm.free()
    return v, bad


def join(ob, others):
    with bpy.context.temp_override(active_object=ob, selected_editable_objects=[ob] + list(others)):
        bpy.ops.object.join()
    return ob


# ---------------------------------------------------------------------------------------------- the profiles (R1)
# the handguard (polymer), by column: its nose slants back from the barrel to the gas block, its belly deepens from
# H 80.6 under the nose to H 69.2 at L 385-395, its top edge lies under the gas tube at H 122.5
# pass 1: built as a skin over cross-sections (pass 0's slab, narrowed towards its top by moving vertices, shaded as
# wedges and lost its panels). (L, H) of its bottom and of its top edge; the section in handguard_section()
HG_BOTTOM = [(188.2, 96.0), (190.0, 83.3), (192.5, 82.2), (195.0, 80.6), (200.0, 78.4), (205.0, 76.8), (210.0, 75.7),
             (215.0, 75.2), (225.0, 74.6), (245.0, 74.1), (265.0, 73.5), (285.0, 73.0), (305.0, 72.5), (325.0, 71.9),
             (345.0, 70.8), (365.0, 70.3), (385.0, 69.2), (395.0, 69.2), (405.0, 70.3), (413.0, 71.4)]
HG_TOP = [(188.2, 104.0), (190.5, 112.0), (196.0, 117.0), (207.0, 122.5), (413.0, 122.5)]
PANEL = (232.0, 352.0, 81.0, 103.0)          # the chequered panel a side: L from, to, H from, to
# the gas block over the barrel (its front face L 193.3, top H 136.7) and the sight base on it; the gas tube and the
# collar at the trunnion (rows H 110-145 of R1)
# pass 1: the block is a cylinder along the gun (R1 shines along its top, its front end is a round cap), r 8.4 about
# H 128.3 from L 193.3 to 252.2; the tube r 5.8 about H 128.8 (H 123-134.6), the collar r 7.3 (pass 0: a slab block,
# a thinner tube with daylight under it)
GAS_H = 128.8
SIGHT_BASE = [(198.7, 135.0), (198.7, 138.0), (200.0, 139.4), (204.0, 139.4), (205.0, 137.8), (219.8, 137.8),
              (219.8, 135.0)]
FRONT_POST = (213.0, 142.1)                  # the bead's top
# the stamped receiver: its underside falls from H 70.5 at the magazine's front to H 60 over the grip (columns
# 430-600 of R1: 70.8, 67.6 at 515, 66.5 at 530, 65.4 at 550-570, 62.7 at 580, 60 from 592)
# pass 1 (r1_receiver at 9 px a mm): the cover's lower edge on the right is H 101.5 from the rear to L 592, steps up
# to H 111.5 at L 582 and runs on to the port (L 546); the receiver's side shows up to it
RECEIVER = [(412.0, 71.5), (412.0, 104.0), (511.0, 104.0), (511.0, 113.2), (583.0, 113.2), (593.0, 103.0),
            (671.0, 103.0), (674.0, 101.6), (680.5, 101.6), (680.5, 58.0), (672.0, 58.5),
            (660.0, 60.0), (600.0, 60.0), (592.0, 60.6), (580.0, 62.7), (575.0, 64.4), (550.0, 65.4), (530.0, 66.5),
            (515.0, 67.6), (432.0, 70.6)]
TRUNNION = [(412.0, 100.0), (412.0, 134.8), (413.8, 136.7), (430.0, 136.7), (430.0, 100.0)]
# pass 1 (single columns of R1): the rear sight's base rises from L 416 to H 140 at L 420, the leaf stands L 420.5-423.5
# to H 143.5, and behind a dip at L 427 the cover's front tab stands to H 138.9 (pass 0: one flat block L 416-431.5)
REAR_BASE = [(415.5, 135.0), (416.0, 137.0), (420.0, 140.0), (424.0, 139.4), (426.3, 138.9), (426.5, 135.0)]
REAR_LEAF = [(420.5, 138.0), (420.5, 143.5), (423.5, 143.5), (423.5, 138.0)]
COVER_TAB = [(427.7, 135.0), (428.0, 137.3), (429.0, 138.9), (432.0, 138.9), (433.0, 136.7), (433.0, 135.0)]
# the cover: top H 136.7 from L 431 to 641, its rear curving down to the trunnion (columns 645-675)
# (L, top H): an arch across the gun at each station (COVER_R: its corners' radius, a guess from the 3/4 photos)
# (L, bottom, top); the radius 14 from R1's band of shine along the top (H 122-136.7)
# pass 4: (L, right bottom, top, left bottom). On the left (L1) the edge is H 111.5 over the receiver's raised panel
# back to L 481 and H 101.5 from there to the rear: no port and no step on that side
COVER_TOP = [(428.0, 103.0, 134.2, 111.5), (431.0, 103.0, 136.7, 111.5), (481.0, 103.0, 136.7, 111.5),
             (483.0, 103.0, 136.7, 101.5), (545.9, 103.0, 136.7, 101.5), (546.1, 111.5, 136.7, 101.5),
             (582.0, 111.5, 136.7, 101.5), (592.0, 101.5, 136.7, 101.5), (641.0, 101.5, 136.7, 101.5),
             (645.0, 101.5, 134.0, 101.5), (650.0, 101.5, 129.2, 101.5), (655.0, 101.5, 123.8, 101.5),
             (659.0, 101.5, 119.0, 101.5), (664.0, 101.5, 113.0, 101.5), (668.0, 101.5, 108.0, 101.5),
             (671.5, 101.5, 104.5, 101.5)]
COVER_R = 14.0
# the cover's pressed panel a side at its rear (r1_receiver: front edge L 606-614, top H 120.3, the rear following
# the cover's slope), the raised panels on the receiver's front (right L 432-478.5 to H 103.2 with "SAIGA-12K" on
# it; left L 414-480.5 to H 111), the optics rail on the left (L1, c_005: a bar L 521-630, H 80.5-89 over a base
# plate down to H 72, a stop block at L 566-575; pass 0-3: a guess at L 468-590)
COVER_RIB = [(606.0, 104.0), (606.5, 112.0), (609.0, 117.0), (614.0, 120.3), (654.0, 120.3), (660.5, 114.5),
             (668.0, 104.0)]
RIGHT_PANEL = [(432.0, 90.5), (432.0, 103.2), (477.0, 103.2), (478.5, 101.5), (478.5, 90.5)]
LEFT_PANEL = [(414.0, 90.5), (414.0, 111.0), (478.0, 111.0), (480.5, 108.5), (480.5, 90.5)]
RAIL_BAR = [(521.0, 80.5), (521.0, 89.0), (630.0, 89.0), (630.0, 80.5)]
RAIL_BASE = [(522.0, 72.0), (522.0, 81.0), (629.0, 81.0), (629.0, 72.0)]
RAIL_STOP = [(566.0, 72.0), (566.0, 81.5), (575.0, 81.5), (575.0, 72.0)]
# the ejection port in the cover's right side, the bolt carrier in it (r1_receiver)
PORT = [(431.0, 104.5), (431.0, 124.0), (441.0, 127.0), (462.0, 134.3), (546.0, 134.3), (546.0, 121.0),
        (534.0, 112.5), (511.0, 112.5), (511.0, 104.5)]
CARRIER = [(431.5, 105.0), (431.5, 123.5), (441.0, 126.4), (462.0, 133.7), (545.0, 133.7), (545.0, 121.4),
           (533.5, 113.0), (510.5, 113.0), (510.5, 105.0)]
HANDLE = (434.5, 111.0)                      # the charging handle, seen end on in R1 (pass 4: L 430-439, H 106.5-115.5)
GUIDE_BUTTON = [(660.0, 105.0), (660.0, 121.5), (666.0, 122.3), (668.0, 117.0), (668.0, 105.0)]   # pass 5: its foot into the cover
# the safety lever on the right: its pivot disc and the arm forward to its tab under the port (r1_receiver)
# pass 2 (saiga12_compare.py at 9 px a mm): the lever is wide behind L 556 (its top edge level with the pivot to
# L 598, up to H 104.5 by L 585 and level again) and a thin arm ahead of it to the tip under the port, with the
# finger tab bent out at L 524-531; the pivot disc r 8 with a raised button. Pass 0-1: one wide bar to L 508
SAFETY_PIVOT = (616.0, 87.0)
# pass 4 (at 8 px a mm, the port's shadow no longer mistaken for the lever): the top edge climbs to H 110 by L 584.5
# and runs level to L 543 right under the cover's edge, the arm's underside is one straight line from the pivot to
# the tip at L 511 (pass 2 stopped the wide part at L 556 and H 104.8)
SAFETY_ARM = [(609.0, 95.5), (596.0, 96.3), (584.5, 110.0), (543.0, 110.3), (540.5, 108.0), (540.5, 104.6),
              (512.0, 104.3), (510.3, 102.2), (511.0, 100.2), (556.0, 92.5), (607.0, 80.5)]
SAFETY_TAB = [(524.0, 100.0), (524.0, 109.0), (531.0, 109.0), (531.0, 100.5)]
# the pistol grip (AK-74M pattern, polymer), by row
# pass 5: the front face takes the guard's rear leg half into it (a 0.5 mm slit stood between them at H 39-42)
GRIP = [(599.4, 62.0), (599.4, 44.0), (599.6, 39.2), (604.0, 38.0), (609.2, 36.0), (611.9, 32.0), (613.0, 28.0),
        (614.6, 24.0), (615.7, 20.0), (616.8, 16.0), (617.8, 12.0), (619.5, 8.0), (620.5, 4.0), (621.6, 0.0),
        (623.2, -4.0), (624.3, -8.0), (625.4, -12.0), (626.5, -16.0), (627.6, -20.0), (629.2, -24.0), (628.6, -28.0),
        (627.0, -32.0), (627.0, -36.0), (629.2, -40.0), (634.0, -42.0), (645.0, -42.2), (651.3, -40.5),
        (663.2, -36.0), (667.5, -32.0), (669.2, -28.0), (669.2, -24.0), (668.6, -20.0), (667.5, -16.0),
        (665.9, -12.0), (664.8, -8.0), (663.8, -4.0), (662.7, 0.0), (661.6, 4.0), (660.0, 8.0), (658.9, 12.0),
        (657.8, 16.0), (656.7, 20.0), (655.6, 24.0), (654.0, 28.0), (652.9, 32.0), (651.9, 36.0), (650.8, 40.0),
        (651.3, 44.0), (652.9, 48.0), (655.1, 52.0), (655.6, 56.0), (655.6, 62.0)]
# the trigger guard: a stamped band seen edge on (1.6 mm on R1), its front leg up into the receiver, its rear
# curving up into the grip's front
# pass 2 (at 14 px a mm): the band is 1.2 mm on R1 and does not end at the grip: its rear leg runs up the grip's
# front to the receiver (the thin line at L 599, H 42-58, which the rows had counted as the grip); its front leg
# stands at L 545.4 and ends in a three-cornered flange under the receiver (L 539-546.5, H 51-60.5)
GUARD_LINE = [(545.9, 68.0), (545.9, 51.0), (545.5, 45.0), (545.3, 38.0), (546.3, 34.5), (548.5, 32.0),
              (552.0, 30.6), (560.0, 30.0), (570.0, 29.5), (580.0, 29.3), (589.0, 30.0), (592.0, 31.3),
              (595.0, 33.5), (598.0, 36.5), (599.2, 42.0), (599.5, 50.0), (599.4, 64.0)]
GUARD_FLANGE = [(546.6, 50.5), (544.4, 51.8), (540.1, 56.0), (536.3, 60.0), (535.8, 67.0), (546.6, 67.0)]   # pass 5: by row
# the trigger: straight down from the receiver to H 50, then sweeping forward to a point at L 576.6 / H 34.6; 5 mm
# wide at the root, 1.4 at the tip (passes 0-1: one arc, 2 mm too far back at its middle and too wide)
TRIGGER = ribbon(smooth([(586.2, 67.0), (586.0, 60.0), (585.7, 52.0), (584.3, 46.5), (581.3, 40.5), (578.3, 36.3),
                         (576.6, 34.6)]), 5.0, 1.4)
# the bolt hold-open's button on the right, over the guard's flange (pass 0-1: a block down to H 51.5)
HOLD_OPEN = [(538.0, 59.8), (538.0, 64.6), (546.0, 64.6), (546.0, 59.8)]
MAG_CATCH = [(517.5, 70.0), (518.0, 63.0), (520.5, 58.0), (524.5, 58.0), (527.5, 63.0), (528.0, 70.0)]   # pass 5: 2.5 mm into the receiver
MAG_PADDLE = [(520.9, 59.0), (522.2, 38.3), (523.7, 38.3), (522.7, 59.0)]
# the five round magazine (by row and column of R1): a straight box raked 19 degrees, its foot forward
MAG5 = [(435.5, 76.0), (434.2, 68.0), (432.6, 60.0), (429.4, 50.0), (426.1, 40.0), (423.2, 30.0), (420.2, 20.0),
        (417.0, 10.0), (413.7, 0.0), (409.6, -10.0), (405.1, -20.0), (400.2, -30.0), (394.8, -40.0), (393.4, -44.5),
        (394.5, -46.5), (400.2, -48.6), (410.0, -52.3), (421.3, -56.3), (431.0, -60.2), (442.3, -64.3),
        (452.0, -68.3), (461.8, -72.3), (465.0, -73.4), (468.5, -73.2), (470.3, -71.5), (471.5, -68.0),
        (473.6, -60.0), (476.3, -52.0), (479.6, -40.0), (482.8, -30.0), (486.1, -20.0), (489.0, -10.0), (492.0, 0.0),
        (495.2, 10.0), (498.5, 20.0), (501.8, 30.0), (505.0, 40.0), (508.0, 50.0), (510.9, 60.0), (513.2, 68.0),
        (515.0, 76.0)]
# the eight round magazine: R1 and the left-side photos carry the five. Read off references/saiga12/raw/c_016.jpg
# (Kuzmin's Saiga-12K isp. 030, the right side, 1.874 px a mm from the safety's pivot to the front rivet, 186 mm on
# R1, turned 1 degree): its front edge follows the five's to H -25, then both edges curve on, the toe at L 363 /
# H -95 and the heel at L 424 / H -136, the bottom 74 mm across, as the five is square to its rake. Built as a band
# 74.5 mm wide on the line through the midpoints (the rake 16 degrees at the lips, 28 at the foot); its top is hidden
# in the isp. 030's magazine well, so it takes the five's lips.
MAG8_LINE = smooth([(479.4, 88.0), (476.5, 78.0), (473.5, 68.0), (466.0, 42.0), (457.9, 14.3), (449.5, -6.0),
                    (440.6, -26.0), (426.5, -53.0), (411.2, -79.6), (393.4, -115.2)])
MAG8 = ribbon(MAG8_LINE, 74.5, 74.5)
# the twenty round drum: MD Arms' MD-20 (2009, polymer, for 2 3/4 inch shells; Izhmash made no drum), its black cover.
# Sizes: the cover is 187 mm across by its shells' 22.5 mm heads (search/md_arms_20_round_drum_saiga_12/16.gif, the
# rear face square on: twenty in one ring, their centres 78 mm out; the six cover screws 101 mm out, 30 degrees
# either side of the top, the bottom and level) and the lips stand 35 mm over its rim. On the gun (the same folder's
# 18.jpg, a right side flat on a cloth, 1.235 px a mm by the three near screws and by the trunnion's rivets): the
# faces lean as the five round magazine's edges do, the rear face's centre is at L 482 / H -32 and the front face
# meets the receiver at L 437, so the drum is as deep as the five is long, its feed tower the five's own top. Its
# axis lies along the shells (drums face forward: CLAUDE.md), 17 degrees nose up. Guesses: the body's 75 mm depth
# to +-5 (both photos are small), the bars round its side (a later moulding has chevrons), everything inside the well.
DRUM_RAKE = math.atan(0.31)                  # the five's front and rear edges: 17.2 degrees
DRUM_REAR = (482.6, -32.4)                   # the centre of the body's rear face, on the five's rear edge carried down
DRUM_DEPTH = 75.4                            # between the five's front and rear edges
DRUM_R, DRUM_COVER_R, DRUM_EAR_R = 92.0, 93.5, 99.5
TOWER = [(435.5, 76.0), (434.2, 68.0), (432.6, 60.0), (429.4, 50.0), (426.1, 40.0), (505.0, 40.0), (508.0, 50.0),
         (510.9, 60.0), (513.2, 68.0), (515.0, 76.0)]
# the tower's foot between drum and receiver, 2 mm up into the receiver's underside and narrower than it
TOWER_FOOT = [(436.2, 72.5), (420.2, 20.0), (498.5, 20.0), (514.2, 69.6)]
# the folding stock (AK-74M pattern, polymer), by column and row of R1
STOCK_TOP = [(678.0, 101.6), (690.0, 101.1), (700.0, 100.5), (710.0, 98.9), (720.0, 97.3), (730.0, 95.7),
             (740.0, 94.1), (745.0, 93.5), (750.0, 94.1), (755.0, 94.6), (760.0, 96.2), (765.0, 97.8), (770.0, 98.4),
             (800.0, 98.4), (805.0, 97.8), (840.0, 97.8), (860.0, 97.3), (880.0, 96.8), (903.5, 96.8)]
STOCK_BOTTOM = [(903.5, -0.5), (895.0, -0.5), (890.0, 0.1), (885.0, 0.6), (880.0, 2.2), (875.0, 3.9), (870.0, 5.5),
                (865.0, 7.1), (860.0, 9.0), (855.0, 10.6), (850.0, 12.3), (845.0, 14.1), (840.0, 15.7),
                (830.0, 19.5), (820.0, 22.8), (810.0, 26.6), (800.0, 29.8), (790.0, 33.0), (780.0, 36.8),
                (770.0, 39.5), (760.0, 42.2), (750.0, 43.8), (740.0, 46.0), (730.0, 48.2), (720.0, 49.8),
                (710.0, 51.9), (700.0, 53.0), (690.0, 55.7), (678.0, 58.3)]
BUTT_PLATE = [(901.0, -0.5), (901.0, 96.8), (905.0, 96.8), (908.0, 95.5), (909.6, 92.0), (908.9, 82.0),
              (907.5, 72.0), (906.2, 62.0), (905.2, 48.0), (905.2, 30.0), (906.2, 12.0), (906.8, 5.0), (904.6, 0.0)]
SLING_SLOT = [(847.5, 20.3), (849.0, 22.3), (861.0, 20.6), (862.0, 18.5), (860.5, 16.2), (849.0, 17.8)]
# the long scoop down the right side (the left has the pocket instead): its ends' centres. R1: 7 mm wide at the butt
# end (H 52-59 at L 860), 10 at the front (H 66-76 at L 780)
FLUTE = ((867.0, 55.0), (774.0, 71.0))
BUTT_REAR = [(-0.5, 904.0), (0.0, 904.6), (5.0, 906.8), (12.0, 906.2), (30.0, 905.2), (48.0, 905.2), (62.0, 906.2),
             (72.0, 907.5), (82.0, 908.9), (92.0, 909.6), (96.8, 908.5)]         # (H, L) of the butt plate's rear face
# the left side (c_005 and L1): the long slanting pocket the receiver's rail lies in when the stock is folded, the
# latch at the butt, the swivel bolt's head
POCKET = [(706.0, 88.5), (826.0, 70.5), (829.5, 67.0), (825.0, 43.0), (821.0, 40.5), (704.0, 66.5), (701.5, 70.0),
          (702.5, 85.5)]
LATCH = [(872.5, 40.0), (872.5, 54.5), (895.0, 54.5), (895.0, 40.0)]
# the sling swivel on the right (user, 2026-12-10, on pass 1's loop: "fix the clip. that's supposed to be where a
# sling can be attached"): a wire loop a sling goes through, hinged in a short tube on the stock's side. R1 at 18 px
# a mm: the tube is the bright bar from L 693 / H 73 to L 696.8 / H 84.3 on a round boss, the wire leaves both its
# ends over a shoulder each and runs round a three-cornered loop out to L 716.7 and down to H 53.2. Passes 0-2 drew
# a thin many-cornered wire lying flat in the stock's skin with a disc under it: it read as a scratch
SWIVEL_TUBE = ((693.0, 73.0), (696.8, 84.3))
SWIVEL_LOOP = [(696.8, 84.3), (699.0, 85.2), (701.0, 86.2), (703.2, 88.2), (706.0, 91.2), (709.0, 93.2),
               (712.0, 93.6), (715.0, 92.0), (716.7, 88.5), (716.6, 84.5), (715.2, 79.0), (712.3, 69.0), (709.5, 62.0),
               (707.0, 57.2), (704.2, 54.2), (700.8, 53.2), (698.0, 54.5), (696.9, 57.5), (696.9, 61.5), (696.2, 64.8),
               (694.6, 67.6), (693.4, 70.3), (693.0, 73.0)]


def stock_half(L):
    """The stock's half width at L: 13.5 at the hinge, 16 at the butt (a guess: no top view; the AK-74M's folding
    stock is slim, it has to lie flat on the receiver)."""
    return 13.5 + 2.5 * min(max((L - 690.0) / 190.0, 0.0), 1.0)


def interp(table, L):
    for (la, ha), (lb, hb) in zip(table, table[1:]):
        if L <= lb:
            return ha + (hb - ha) * (L - la) / (lb - la)
    return table[-1][1]


def handguard_section(L):
    """The handguard's section at L, [(x, H)]: a flat top between two rims under the gas tube, a cove along each
    upper side (R1: L 212-400, H 109-121), a round belly with the chequered panels. Widths are a guess (48 mm)."""
    hb, ht = interp(HG_BOTTOM, L), interp(HG_TOP, L)
    ws = 0.5 + 0.5 * step(187.0, 208.0, L)                       # the nose, rounded in plan
    c = step(205.0, 218.0, L) * (1.0 - step(392.0, 405.0, L))    # the cove fades out at both ends
    # pass 4: the cove is taller and softer (R1: its lower lip at H 109, its floor at H 115-118)
    half = [(18.5, 1.0), (19.0, 0.975), (17.2 + (1.0 - c) * 2.6, 0.93), (16.6 + (1.0 - c) * 3.9, 0.86),
            (18.4 + (1.0 - c) * 3.0, 0.78), (22.2, 0.72), (WH, 0.60), (WH, 0.40), (23.0, 0.25), (20.5, 0.14),
            (16.0, 0.06), (9.0, 0.015)]
    right = [(-w * ws, hb + f * (ht - hb)) for w, f in half]
    return right + [(0.0, hb)] + [(-x, h) for x, h in right[::-1]]


def build_body():
    b = kit.Builder()
    # barrel
    lathe_y(b, BORE, [(432.0, 0.0), (432.0, 10.8), (NUT - 2.0, 10.8), (NUT - 2.0, 0.0)], seg=20, mat="steel")
    # handguard
    stations = [188.2, 189.0, 190.0, 191.2, 192.5, 195.0, 197.5, 200.0, 203.5, 207.0, 212.0, 218.0, 225.0, 245.0,
                265.0, 285.0, 305.0, 325.0, 345.0, 365.0, 385.0, 392.0, 399.0, 405.0, 413.0]
    loft(b, [(L, handguard_section(L)) for L in stations], mat="poly")
    # gas block (with a web down into the handguard's nose), sight base and bead, gas tube on its web with the rib on
    # top, the collar at the trunnion
    lathe_y(b, 128.3, [(252.2, 0.0), (252.2, 8.4), (198.5, 8.4), (195.0, 7.4), (193.3, 5.5), (193.3, 0.0)], seg=20,
            mat="steel")
    slab(b, [(193.6, 111.0), (193.6, 126.0), (212.0, 126.0), (212.0, 118.0)], half=6.0, bevel=0.8, res=0, mat="steel")
    slab(b, [(250.0, 120.0), (250.0, 126.0), (396.0, 126.0), (396.0, 120.0)], half=4.0, bevel=0.5, res=0, mat="steel")
    slab(b, SIGHT_BASE, half=4.0, bevel=0.8, res=1, mat="steel")
    rod(b, G(FRONT_POST[0], 137.0), G(FRONT_POST[0], FRONT_POST[1] - 1.2), 0.9, seg=8, mat="steel")
    b.lathe("z", G(FRONT_POST[0], FRONT_POST[1] - 1.4), [(-1.4, 0.0), (-1.0, 1.1), (0.0, 1.5), (1.0, 1.1), (1.4, 0.0)],
            seg=10, mat="bright")
    lathe_y(b, GAS_H, [(414.0, 0.0), (414.0, 7.3), (392.0, 7.3), (392.0, 5.8), (250.0, 5.8), (250.0, 0.0)], seg=16,
            mat="steel")
    slab(b, [(250.0, 131.0), (250.0, 134.6), (394.0, 134.6), (394.0, 131.0)], half=4.5, bevel=0.6, res=0, mat="steel")
    # receiver, front trunnion with the rear sight, rear block
    slab(b, RECEIVER, half=WR, bevel=1.5, res=1, mat="steel")
    slab(b, TRUNNION, half=WR, bevel=2.0, res=1, mat="steel")
    slab(b, REAR_BASE, half=6.0, bevel=0.6, res=0, mat="steel")
    slab(b, REAR_LEAF, half=5.0, bevel=0.4, res=0, mat="steel")
    slab(b, COVER_TAB, half=5.0, bevel=0.5, res=0, mat="steel")
    slab(b, [(412.0, 88.0), (412.0, 112.0), (414.6, 112.0), (414.6, 88.0)], half=0.9, bevel=0.3, res=0, mat="bright",
         x0=-(WR + 0.5))                                              # the handguard's retainer lever
    slab(b, GUIDE_BUTTON, half=4.5, bevel=1.0, res=1, mat="steel")
    # safety lever (right side)
    disc_x(b, SAFETY_PIVOT[0], SAFETY_PIVOT[1], 8.0, -WR, -(WR + 2.6), seg=24, mat="steel")
    disc_x(b, SAFETY_PIVOT[0], SAFETY_PIVOT[1], 5.4, -WR, -(WR + 4.2), seg=18, mat="steel")
    slab(b, SAFETY_ARM, half=0.9, bevel=0.3, res=0, mat="steel", x0=-(WR + 1.4))
    slab(b, SAFETY_TAB, half=3.2, bevel=0.6, res=0, mat="steel", x0=-(WR + 3.6))      # its finger tab, bent out
    # the optics rail on the left, the raised panels, the cover's pressed panel
    slab(b, RAIL_BAR, half=2.2, bevel=1.0, res=0, mat="steel", x0=WR + 1.8)
    slab(b, RAIL_BASE, half=0.8, bevel=0.3, res=0, mat="steel", x0=WR + 0.4)
    slab(b, RAIL_STOP, half=1.6, bevel=0.4, res=0, mat="steel", x0=WR + 1.2)
    slab(b, RIGHT_PANEL, half=0.6, bevel=0.3, res=0, mat="steel", x0=-(WR + 0.2))
    slab(b, LEFT_PANEL, half=0.6, bevel=0.3, res=0, mat="steel", x0=WR + 0.2)
    slab(b, COVER_RIB, half=WC + 0.9, bevel=1.0, res=1, mat="steel")
    disc_x(b, 660.5, 81.0, 4.5, WR - 1.0, WR + 1.4, seg=14, mat="steel")          # the stock latch's pin, left
    # grip, guard, trigger, hold-open, magazine catch
    slab(b, GRIP, half=14.0, bevel=5.0, res=3, mat="grip")
    outer, inner = band(smooth(GUARD_LINE), 1.6)
    b.strip(outer, inner, -7.5, 7.5, mat="steel")
    slab(b, GUARD_FLANGE, half=7.5, bevel=0.4, res=0, mat="steel")
    slab(b, TRIGGER, half=3.2, bevel=0.5, res=1, mat="steel")
    slab(b, HOLD_OPEN, half=2.4, bevel=1.0, res=1, mat="steel", x0=-8.5)
    slab(b, MAG_CATCH, half=6.0, bevel=0.6, res=0, mat="steel")
    slab(b, MAG_PADDLE, half=9.0, bevel=0.2, res=0, mat="steel")
    # the bright plate the grip's screw pulls against, seen edge on between guard and grip (R1: L 592-600, H 60-62.5)
    slab(b, [(591.5, 60.2), (591.5, 62.8), (600.5, 62.8), (600.5, 60.2)], half=8.0, bevel=0.3, res=0, mat="bright")
    # the sling swivel under the handguard
    slab(b, [(230.5, 70.0), (230.5, 78.0), (237.5, 78.0), (237.5, 70.0)], half=3.0, bevel=0.8, res=0, mat="steel")
    loop = [(-6.5, 70.5), (-7.5, 66.0), (-5.0, 61.5), (5.0, 61.5), (7.5, 66.0), (6.5, 70.5)]
    for (xa, ha), (xb, hb) in zip(loop, loop[1:]):
        rod(b, G(233.0, ha, xa), G(233.0, hb, xb), 0.9, seg=6, mat="steel", over=0.4)
    ob = b.to_object("SAIGA12_BODY")
    # the cover, its port a pocket in the right side
    c = kit.Builder()
    loft(c, [(L, arch(WC, bottom, top, COVER_R, bottom_left=left)) for L, bottom, top, left in COVER_TOP],
         mat="steel")
    cover = c.to_object("cover")
    p = kit.Builder()
    p.prism("x", PL(PORT), -40.0, -6.0, mat="dark")
    cut(cover, [p.to_object("port")])
    # the thread protector: a knurled nut with a wrench flat a side (R1's bright strip along it at L 8.6-22 is the
    # flat's shine, not a slot)
    n = kit.Builder()
    lathe_y(n, BORE, [(NUT, 0.0), (NUT, 12.0), (1.5, 12.0), (0.0, 10.6), (0.0, 9.3), (8.0, 9.3), (8.0, 0.0)], seg=24,
            mat="steel")
    nut = n.to_object("nut")
    f = kit.Builder()
    for side in (1, -1):
        y0, y1 = sorted((L0 - 8.6, L0 - 22.0))
        f.box(*sorted((side * 10.9, side * 20.0)), y0, y1, BORE - H0 - 20.0, BORE - H0 + 20.0, mat="steel")
    cut(nut, [f.to_object("flats")])
    return join(ob, [cover, nut])


def build_bolt():
    b = kit.Builder()
    slab(b, CARRIER, half=4.6, bevel=0.8, res=1, mat="steel", x0=-10.9)
    b.lathe("x", G(HANDLE[0], HANDLE[1]), [(-38.0, 0.0), (-38.0, 3.6), (-36.5, 4.5), (-32.0, 4.5), (-30.0, 3.8),
                                           (-12.0, 4.4), (-12.0, 0.0)], seg=14, mat="steel")
    return b.to_object("SAIGA12_BOLT")


def build_stock():
    """Modelled open, where R1 has it, then moved so its origin is the hinge pin."""
    bottom = STOCK_BOTTOM[::-1]
    # pass 3: the body is a skin over rounded sections (passes 0-2: a slab narrowed by moving its vertices, whose
    # flat sides then shaded as wedges, the AK-74 "plank" of the Bizon's notes)
    b = kit.Builder()
    stations = [678.0, 684.0, 690.0, 700.0, 710.0, 720.0, 730.0, 740.0, 745.0, 750.0, 755.0, 760.0, 765.0, 770.0,
                780.0, 790.0, 800.0, 810.0, 820.0, 830.0, 840.0, 850.0, 860.0, 870.0, 880.0, 890.0, 897.0, 903.5]
    loft(b, [(L, round_rect(stock_half(L), interp(bottom, L), interp(STOCK_TOP, L), 6.5)) for L in stations],
         mat="poly")
    ob = b.to_object("SAIGA12_STOCK")
    c = kit.Builder()
    # the sling slot through the toe, the long scoop down each side, the pocket in the left side
    c.prism("x", PL(SLING_SLOT), -30.0, 30.0, mat="poly")
    (La, Ha), (Lb, Hb) = FLUTE
    a = Vector(G(La, Ha, -(stock_half(La) + 1.6)))
    z = Vector(G(Lb, Hb, -(stock_half(Lb) + 3.6)))
    n = (z - a).length
    rot = Vector((0, 1, 0)).rotation_difference((z - a) / n).to_matrix().to_4x4()
    c.lathe("y", (0, 0, 0), [(-4.0, 0.0), (-2.0, 2.6), (3.0, 4.0), (n * 0.5, 5.2), (n - 5.0, 6.2), (n + 1.0, 4.6),
                              (n + 4.0, 0.0)], seg=16, mat="poly", xf=Matrix.Translation(a) @ rot)
    ob = cut(ob, [c.to_object("cuts")])
    c = kit.Builder()
    c.prism("x", PL(POCKET), stock_half(765.0) - 2.4, 30.0, mat="poly")
    ob = cut(ob, [c.to_object("pocket")])
    d = kit.Builder()
    # the butt plate, following the rear face's bow, its edge rounded; the trap's button
    ring = round_rect(stock_half(903.5), interp(bottom, 903.5), interp(STOCK_TOP, 903.5), 6.5, side=7)
    mid = (interp(bottom, 903.5) + interp(STOCK_TOP, 903.5)) / 2.0
    rear = [interp(BUTT_REAR, H) for _, H in ring]
    loft3(d, [[(x, 901.0, H) for x, H in ring],
              [(x, L - 1.4, H) for (x, H), L in zip(ring, rear)],
              [(x * 0.86, L, mid + (H - mid) * 0.985) for (x, H), L in zip(ring, rear)],
              # pass 5: the rear face closes on a spine down its middle and the ring has points up its sides (one
              # flat cap over a bowed ring of corner points only stood 2-3 mm proud of R1's butt)
              [(x * 0.03, L + 0.3, mid + (H - mid) * 0.985) for (x, H), L in zip(ring, rear)]], mat="grip")
    lathe_y(d, 36.5, [(903.0, 0.0), (903.0, 5.5), (909.0, 5.5), (909.8, 4.6), (909.8, 0.0)], seg=14, mat="steel")
    # the hinge: a knuckle on the leaning pin, a steel block from it into the stock's front
    lean = math.radians(HINGE_LEAN)
    py, pz = P(*STOCK_PIVOT)
    axis = Vector((0.0, -math.sin(lean), math.cos(lean)))
    pin = Vector((HINGE_X, py, pz))
    rod(d, pin - axis * 17.0, pin + axis * 18.0, 4.4, seg=14, mat="steel")
    slab(d, [(675.0, 64.0), (675.0, 97.5), (686.0, 97.5), (686.0, 64.0)], half=(HINGE_X + 3.0) / 2.0, bevel=1.0,
         res=0, mat="steel", x0=(HINGE_X + 3.0) / 2.0 - 3.0)
    # the sling swivel (see SWIVEL_LOOP): boss, tube, and the wire loop standing a little off the side
    w = stock_half(700.0)
    disc_x(d, 695.0, 78.6, 5.8, -w + 1.0, -w - 2.8, seg=18, mat="steel")       # pass 5: up to the tube's middle
    (La, Ha), (Lb, Hb) = SWIVEL_TUBE
    rod(d, G(La, Ha, -w - 2.8), G(Lb, Hb, -w - 2.8), 2.0, seg=10, mat="bright", over=0.3)
    loop = smooth(SWIVEL_LOOP, 2)
    out = [-w - 2.8 - 1.8 * min(max((L - 696.0) / 20.0, 0.0), 1.0) for L, _ in loop]
    for (La, Ha), (Lb, Hb), xa, xb in zip(loop, loop[1:], out, out[1:]):
        rod(d, G(La, Ha, xa), G(Lb, Hb, xb), 1.1, seg=5, mat="steel", over=0.5)
    disc_x(d, 699.0, 79.0, 3.2, w - 1.0, w + 1.2, seg=12, mat="steel")            # the swivel bolt's head, left
    # the folded stock's latch on the left of the butt: its housing proud of the side, the hook behind it
    wl = stock_half(884.0)
    slab(d, LATCH, half=1.2, bevel=0.5, res=0, mat="steel", x0=wl - 0.2)
    slab(d, [(893.0, 42.5), (893.0, 52.5), (901.5, 50.5), (901.5, 44.5)], half=1.4, bevel=0.4, res=0, mat="steel",
         x0=wl + 0.6)
    ob = join(ob, [d.to_object("fittings")])
    for v in ob.data.vertices:
        v.co.x -= HINGE_X * K
        v.co.y -= py * K
        v.co.z += pz * K            # mesh data z is game -z
    return ob


def build_mount():
    """GoM's AK_Mount item drawn as the Saiga's mount, in the gun's space (point `rail_up` at the origin)."""
    b = kit.Builder()
    Ca, Cb = MOUNT_CLAMP
    Sa, Sb = MOUNT_SEAT
    slab(b, [(Ca, 78.0), (Ca, 92.0), (Cb, 92.0), (Cb, 78.0)], half=3.0, bevel=1.0, res=1, mat="steel", x0=WR + 6.0)
    slab(b, [(Ca + 4.0, 90.0), (Ca + 4.0, SCOPE_H - 6.0), (Sb - 4.0, SCOPE_H - 6.0), (Cb - 20.0, 90.0)], half=2.5,
         bevel=0.8, res=1, mat="steel", x0=WR + 6.5)
    slab(b, [(Sa, SCOPE_H - 8.0), (Sa, SCOPE_H - 2.5), (Sb, SCOPE_H - 2.5), (Sb, SCOPE_H - 8.0)], half=17.25,
         bevel=1.0, res=1, mat="steel", x0=WR + 9.0 - 17.25)
    slab(b, [(Sa + 2.0, SCOPE_H - 3.0), (Sa + 2.0, SCOPE_H), (Sb - 2.0, SCOPE_H), (Sb - 2.0, SCOPE_H - 3.0)],
         half=9.0, bevel=0.5, res=1, mat="steel")
    mid = (Ca + Cb) / 2.0
    b.lathe("x", G(mid, 85.0), [(WR + 8.5, 0.0), (WR + 8.5, 5.0), (WR + 12.5, 5.0), (WR + 12.5, 0.0)], seg=12,
            mat="steel")                                                 # the lever's boss
    slab(b, [(mid, 80.0), (mid, 90.0), (Cb + 20.0, 87.5), (Cb + 20.0, 82.5)], half=1.5, bevel=0.4, res=1,
         mat="steel", x0=WR + 13.5)                                      # the lever, swung back
    return b.to_object("SAIGA12_MOUNT")


def build_magazine(name, outline):
    """A magazine where the gun has it, then moved so its origin is MAG_O."""
    b = kit.Builder()
    slab(b, outline, half=WM, bevel=2.2, res=2, mat="poly")
    # the two ribs under the receiver (R1: H 57.5-60.5 and 62.5-65.5)
    for ha in (57.5, 62.5):
        slab(b, [(437.5, ha), (437.5, ha + 3.0), (505.0, ha + 3.0), (505.0, ha)], half=WM + 0.9, bevel=0.5, res=0,
             mat="poly")
    ob = b.to_object(name)
    oy, oz = P(*MAG_O)
    for v in ob.data.vertices:
        v.co.y -= oy * K
        v.co.z += oz * K
    return ob


def drum_axes():
    """(centre, forward along the axis, up the rake) of the drum in (L, H)."""
    f = (-math.cos(DRUM_RAKE), math.sin(DRUM_RAKE))
    u = (math.sin(DRUM_RAKE), math.cos(DRUM_RAKE))
    c = (DRUM_REAR[0] + f[0] * DRUM_DEPTH / 2.0, DRUM_REAR[1] + f[1] * DRUM_DEPTH / 2.0)
    return c, f, u


def build_drum(name):
    """The twenty round drum where the gun has it, then moved so its origin is MAG_O. Built in its own frame (x
    across, y forward along its axis, z up the rake, the origin its middle) and laid on the rake."""
    c, _, _ = drum_axes()
    xf = Matrix.Translation(G(*c)) @ Matrix.Rotation(DRUM_RAKE, 4, 'X')
    hd, r = DRUM_DEPTH / 2.0, DRUM_R
    hf = hd + 1.0               # the front face 1 mm proud of the tower's, so the two never lie in one plane
    b = kit.Builder()
    # the body: a wider band under the cover, a rounded front shoulder, the hub's funnel and winding hole
    # (open at the rear, under the cover: a cap there would only take texture)
    b.lathe("y", (0, 0, 0), [(-hd, r), (-hd + 26.0, r), (-hd + 28.0, r - 2.5), (hf - 6.0, r - 2.5),
                             (hf - 2.5, r - 4.5), (hf, r - 9.0), (hf, 19.0), (hf - 5.0, 15.0), (hf - 5.0, 9.5),
                             (hf - 14.0, 9.5), (hf - 14.0, 0.0)], seg=32, mat="poly", xf=xf)
    # the cover and its six screw bosses
    cr = DRUM_COVER_R
    b.lathe("y", (0, 0, 0), [(-hd - 4.0, 0.0), (-hd - 4.0, cr - 2.0), (-hd - 2.5, cr), (-hd + 1.0, cr),
                             (-hd + 1.0, r - 1.0)], seg=32, mat="poly", xf=xf)
    for k in range(6):
        a = math.radians(30.0 + 60.0 * k)
        b.lathe("y", (DRUM_EAR_R * math.sin(a), 0, DRUM_EAR_R * math.cos(a)),
                [(-hd - 4.0, 0.0), (-hd - 4.0, 6.0), (-hd - 3.0, 7.5), (-hd + 9.0, 7.5), (-hd + 12.0, 5.0),
                 (-hd + 12.0, 0.0)], seg=10, mat="poly", xf=xf)
    # the raised bars round the side (none under the receiver)
    for k in range(12):
        a = 15.0 + 30.0 * k
        if min(a, 360.0 - a) < 20.0:
            continue
        b.box(-8.0, 8.0, -hd + 30.0, hf - 8.0, r - 3.5, r - 0.5, mat="poly", bevel=0.8,
              xf=xf @ Matrix.Rotation(math.radians(a), 4, 'Y'))
    b.box(-7.0, 7.0, -hd - 6.5, -hd - 3.0, -15.0, 15.0, mat="dark", bevel=0.8, xf=xf)       # the cover clip
    slab(b, TOWER_FOOT, half=16.0, bevel=1.5, res=1, mat="poly")
    slab(b, TOWER, half=WM, bevel=2.2, res=2, mat="poly")
    ob = b.to_object(name)
    oy, oz = P(*MAG_O)
    for v in ob.data.vertices:
        v.co.y -= oy * K
        v.co.z += oz * K
    return ob


# ---------------------------------------------------------------------------------------------- painting
# pass 5: a step lighter (the workbench and the game both crush near-black into a silhouette: the Mk 14's lesson)
BASE = {"steel": (82, 83, 87), "poly": (66, 66, 68), "grip": (58, 58, 60), "bright": (172, 174, 176),
        "dark": (16, 16, 18)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.86 + 0.3 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 40.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def chequer(L, H, pitch=2.4):
    return (np.mod((L + H) / pitch, 2.0) < 1.0) ^ (np.mod((L - H) / pitch, 2.0) < 1.0)


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    if kind == "stock":
        x, L, H = x + HINGE_X, L + (STOCK_PIVOT[0] - L0), H + (STOCK_PIVOT[1] - H0)
    elif kind in ("mag", "mag8", "drum"):
        L, H = L + (MAG_O[0] - L0), H + (MAG_O[1] - H0)
    side = np.abs(n[..., 0]) > 0.6
    sel = {name: mat == MATS.index(name) for name in MATS}
    if kind == "body":
        col = paint_body(col, x, n, L, H, side, sel)
    elif kind == "stock":
        col = paint_stock(col, x, n, L, H, side, sel)
    elif kind in ("mag", "mag8"):
        col = paint_mag(col, x, n, L, H, side, sel, kind8=kind == "mag8")
    elif kind == "drum":
        col = paint_drum(col, x, n, L, H, sel)
    col = common(maps, col)
    return np.clip(col, 0, 255)


def paint_body(col, x, n, L, H, side, sel):
    steel, poly, grip = sel["steel"], sel["poly"], sel["grip"]
    right = side & (x < 0)
    # the handguard's chequered panels
    a, z, lo, hi = PANEL
    # (a texel of the 512 map is about 2 mm: a true 2 mm chequer averages away, so the panels are a lighter, rougher
    # field inside a dark line, as they read from a step back in R1)
    pan = poly & side & kit.rounded_rect(L, H, a, z, lo, hi, 5.0)
    col[pan] *= 1.28
    col[pan & chequer(L, H, 4.5)] *= 0.86
    col[poly & side & kit.rounded_rect(L, H, a - 1.6, z + 1.6, lo - 1.6, hi + 1.6, 6.0) & ~pan] *= 0.55
    # the port's pocket, the bore
    col[sel["dark"]] = 14
    col[steel & (n[..., 1] > 0.6) & (L < 9.0) & (np.hypot(x, H - BORE) < 9.4)] = 6
    # rivets and pins on the right side (r1_receiver)
    for cL, cH, r in ((472.0, 83.0, 2.6), (430.0, 83.0, 2.6), (419.5, 83.0, 2.6), (655.5, 97.0, 2.8),
                      (648.0, 70.0, 2.6), (624.0, 84.0, 2.6)):
        d = np.hypot(L - cL, H - cH)
        col[steel & right & (d < r)] = 104
        col[steel & right & (d >= r) & (d < r + 0.7)] = 34
    for cL, cH in ((550.0, 77.0), (590.0, 70.5)):
        col[steel & right & (np.hypot(L - cL, H - cH) < 2.3)] = 176
    left = side & (x > 0)
    for cL, cH in ((474.7, 80.4), (517.6, 75.7), (664.5, 98.0), (658.0, 69.0)):
        d = np.hypot(L - cL, H - cH)
        col[steel & left & (d < 2.6)] = 104
        col[steel & left & (d >= 2.6) & (d < 3.3)] = 34
    for cL, cH in ((553.0, 74.0), (593.5, 67.7)):
        col[steel & left & (np.hypot(L - cL, H - cH) < 2.3)] = 176
    col[steel & left & (np.hypot(L - 660.5, H - 81.0) < 2.0)] = 176
    # the stock latch's bright plate at the rear of the right side
    col[steel & right & kit.rounded_rect(L, H, 650.5, 670.0, 78.0, 86.0, 3.5)] = 168
    col[steel & right & (np.hypot(L - 656.0, H - 82.0) < 1.2)] = 40
    # the cover's pressed rib behind the port, the line where cover and receiver meet
    col[steel & side & (np.abs(H - 103.4) < 0.5) & (L > 432.0) & (L < 668.0)] = 30
    # the grip's chequered panels
    # (R1: its top edge at H 40 from L 619 to 642, both sides leaning back 0.275 a mm down to H -31)
    lean = (40.0 - H) * 0.275
    gp_ = grip & side & (H < 40.0) & (H > -31.0) & (L > 619.0 + lean) & (L < 642.0 + lean)
    rim = grip & side & (H < 41.5) & (H > -32.5) & (L > 617.5 + lean) & (L < 643.5 + lean) & ~gp_
    col[gp_] *= 1.3
    col[gp_ & chequer(L, H, 4.5)] *= 0.86
    col[rim] *= 0.55
    return col


def paint_stock(col, x, n, L, H, side, sel):
    poly, grip, steel = sel["poly"], sel["grip"], sel["steel"]
    left = side & (x > 0)
    # the butt plate's ribs
    col[grip & (n[..., 1] < -0.5) & (np.mod(H, 4.0) < 1.6)] *= 0.7
    # the left pocket's inner step (c_005, L1: a second outline 5 mm inside the first)
    inner = poly & left & (x < stock_half(765.0) - 1.2)
    t = (L - 704.0) / 122.0
    top, bot = 88.0 - 18.0 * t, 67.0 - 26.0 * t
    col[inner & ((np.abs(H - (top - 5.0)) < 0.5) | (np.abs(H - (bot + 5.0)) < 0.5)) & (L > 709.0) & (L < 823.0)] *= 0.6
    col[inner & ((np.abs(L - 709.0) < 0.5) | (np.abs(L - 823.0) < 0.5)) & (H < top - 5.0) & (H > bot + 5.0)] *= 0.6
    # the two moulding marks and the latch's dark window
    for cL, cH in ((856.7, 50.2), (890.0, 62.5)):
        d = np.hypot(L - cL, H - cH)
        col[poly & left & (d < 6.0) & (d > 5.2)] *= 0.62
    col[steel & left & kit.rounded_rect(L, H, 875.0, 890.0, 42.5, 52.0, 1.5)] = 22
    return col


def mag8_frame(L, H):
    """(u across the eight round magazine from its middle line, v along that line from its top) of points (L, H)."""
    line = np.array(MAG8_LINE)
    seg = np.diff(line, axis=0)
    ln = np.hypot(seg[:, 0], seg[:, 1])
    start = np.concatenate(([0.0], np.cumsum(ln)[:-1]))
    best = np.full(L.shape, 1e9)
    u = np.zeros(L.shape)
    v = np.zeros(L.shape)
    for (a, d, n_, s0) in zip(line[:-1], seg, ln, start):
        t = np.clip(((L - a[0]) * d[0] + (H - a[1]) * d[1]) / (n_ * n_), 0.0, 1.0)
        px, py = a[0] + t * d[0], a[1] + t * d[1]
        dist = np.hypot(L - px, H - py)
        cross = ((L - a[0]) * d[1] - (H - a[1]) * d[0]) / n_
        m = dist < best
        best[m], u[m], v[m] = dist[m], cross[m], (s0 + t * n_)[m]
    return u, v


def paint_mag(col, x, n, L, H, side, sel, kind8=False):
    poly = sel["poly"]
    if kind8:
        # the eight's long pressed pills, three in a row twice down each side (c_016), along the body's curve
        u, v = mag8_frame(L, H)
        for v0, v1 in ((18.0, 78.0), (96.0, 150.0)):
            for u0 in (-22.0, 0.0, 22.0):
                pill = kit.rounded_rect(u, v, u0 - 4.0, u0 + 4.0, v0, v1, 4.0)
                inner = kit.rounded_rect(u, v, u0 - 2.6, u0 + 2.6, v0 + 1.4, v1 - 1.4, 2.6)
                col[poly & side & pill & ~inner] *= 0.6
        return col
    # the seam down the middle of each side (R1: from L 464 / H 55 to L 441 / H -55)
    seam = np.abs((L - 464.0) - (H - 55.0) * (464.0 - 441.0) / 110.0)
    col[poly & side & (seam < 0.9) & (H < 55.0)] *= 1.4
    return col


def web(rho, th, rings, spokes, r_in, r_out, phase=0.0):
    """Distance (mm) to the nearest line of a spider web: rings at the radii `rings`, `spokes` spokes from r_in to
    r_out."""
    d = np.full(rho.shape, 1e9)
    for r in rings:
        d = np.minimum(d, np.abs(rho - r))
    pitch = 2.0 * math.pi / spokes
    da = np.mod(th - phase + pitch / 2.0, pitch) - pitch / 2.0
    sp = np.where((rho > r_in) & (rho < r_out), np.abs(rho * np.sin(da)), 1e9)
    return np.minimum(d, sp)


def paint_drum(col, x, n, L, H, sel):
    c, f, u = drum_axes()
    hd = DRUM_DEPTH / 2.0
    t = (L - c[0]) * f[0] + (H - c[1]) * f[1]              # forward along the axis
    s = (L - c[0]) * u[0] + (H - c[1]) * u[1]              # up the rake
    rho, th = np.hypot(x, s), np.arctan2(x, s)
    nf = n[..., 1] * math.cos(DRUM_RAKE) + n[..., 2] * math.sin(DRUM_RAKE)
    poly = sel["poly"]
    # the front face's moulded web (search/md_arms_20_round_drum_saiga_12/04.jpg: rings 27, 49 and 78 mm out, fourteen
    # spokes between the first and the last) and the winding hole
    front = poly & (nf > 0.6) & (t > hd - 2.0) & (rho < 83.5)
    d = web(rho, th, (27.0, 49.0, 78.0), 14, 27.0, 78.0, math.pi / 14.0)
    col[front & (d < 0.9)] *= 1.7
    col[front & (d >= 0.9) & (d < 1.9)] *= 0.7
    col[poly & (rho < 10.2) & (t > hd - 16.0)] = 10
    # the cover's (the same folder's 17.jpg: rings 24, 47, 69 and a double one at 84, sixteen spokes), its screws
    rear = poly & (nf < -0.6) & (rho < DRUM_COVER_R) & (t < -hd - 3.0)
    col[rear] *= 0.9
    d = web(rho, th, (24.0, 47.0, 69.0, 83.0, 86.0), 16, 24.0, 83.0)
    col[rear & (d < 0.9)] *= 1.8
    col[rear & (d >= 0.9) & (d < 1.9)] *= 0.7
    for k in range(6):
        a = math.radians(30.0 + 60.0 * k)
        e = np.hypot(x - DRUM_EAR_R * math.sin(a), s - DRUM_EAR_R * math.cos(a))
        col[poly & (nf < -0.6) & (e < 3.4)] = 24
        col[poly & (nf < -0.6) & (e >= 3.4) & (e < 4.3)] *= 1.3
    col[poly & (nf < -0.6) & (rho < 10.0) & (t < -hd - 3.0)] = 30       # the clip's seat
    return col


def texture(objects, kinds, size, path):
    bake = max(size * 4, kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, kind in zip(objects, kinds):
        maps = kit.bake_maps(ob, [ob], bake)
        c = paint(maps, kind)
        m = maps["cover"]
        col[m] = c[m]
        cover |= m
    col = kit.dilate(col, cover, 4 * (bake // size))
    kit.save_png(col, size, path)


def weighted_normals(objects):
    for ob in objects:
        mod = ob.modifiers.new("weighted", 'WEIGHTED_NORMAL')
        mod.mode = 'FACE_AREA'
        mod.weight = 100
        mod.keep_sharp = True
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier=mod.name)


def gp(L, H, x=0.0):
    return [round(x * K, 4) + 0.0, round((L0 - L) * K, 4) + 0.0, round((H - H0) * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def points(bounds):
    pivot = gp(STOCK_PIVOT[0], STOCK_PIVOT[1], HINGE_X)
    out = {"SAIGA12": {
        "muzzle": {"offset": gp(0.0, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(NUT, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_O), "rotate": ZERO},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        "rail_up": {"offset": ZERO, "rotate": ZERO},
        "scope": {"offset": gp(sum(MOUNT_SEAT) / 2.0, SCOPE_H), "rotate": ZERO},
        "stock": {"offset": pivot, "rotate": ZERO},
        # a half turn about the leaning pin: Rx(lean) Rz(180) Rx(-lean) = Rx(2 lean) Rz(180)
        "stock_folded": {"offset": pivot, "rotate": [2.0 * HINGE_LEAN, 0.0, 180.0]},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }}
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "our 12GMagazine5_SAIGA12 / 12GMagazine8_SAIGA12 / 12GMagazine20_SAIGA12 (the drum), origin at the "
                    "front of the lips",
        "canon": "the thread protector's rear face on the bore: muzzle parts are drawn over the protector from here",
        "stock": "SAIGA12_STOCK, origin at its hinge pin; stock_folded turns it a half turn onto the left side",
        "bolt_fired": "SAIGA12_BOLT (the carrier and its handle) back %.0f mm" % BOLT_TRAVEL,
        "mount": "SAIGA12_MOUNT (GoM's AK_Mount drawn as the gun's own) in the gun's space at rail_up; scope = its seat",
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K, "half_width_mm": WR,
                      "stock_pivot_mm": list(STOCK_PIVOT), "hinge_x_mm": HINGE_X, "mag_origin_mm": list(MAG_O),
                      "photo": {"file": "references/saiga12/r1_saygakz_right.jpg", "x0": 1756.0, "y0": 591.0,
                                "s": 1.8516, "size": [1800, 1473]}}
    out["_bounds"] = bounds
    return out


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.seed = 0
    scene.cycles.use_denoising = False
    scene.render.bake.margin = 0
    scene.world = bpy.data.worlds.new("w")
    scene.world.color = (0, 0, 0)
    parts = [build_body(), build_bolt(), build_stock(), build_mount()]
    mags = [build_magazine("12GMagazine5_SAIGA12", MAG5), build_magazine("12GMagazine8_SAIGA12", MAG8)]
    drum = build_drum("12GMagazine20_SAIGA12")
    weighted_normals(parts + mags + [drum])
    kit.unwrap(parts, 0.003)
    kit.unwrap(mags, 0.006)
    kit.unwrap([drum], 0.004)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(parts, ["body", "bolt", "stock", "mount"], 512, os.path.join(TEX_DIR, "SAIGA12.png"))
    texture(mags, ["mag", "mag8"], 256, os.path.join(TEX_DIR, "SAIGA12_parts.png"))
    texture([drum], ["drum"], 512, os.path.join(TEX_DIR, "SAIGA12_drum.png"))
    mags.append(drum)
    bounds = {o.name: kit.bounds_of(o) for o in parts + mags}
    out = points(bounds)
    # the off hand's point on each magazine for GoM's AK reload: GoM's AK-74 magazine's own, its offset moved by the
    # two meshes' centres (build_9a91.py's way)
    gom_mag = kit.import_mesh(os.path.join(kit.GOM, "models_X/weapons/magazines/assault_rifles.fbx"),
                              "545x39Magazine30")
    out["_mag_prop2"] = {m.name: kit.bip01_prop2(m, gom_mag, ([0.0328, 0.0820, -0.0021],
                                                              [-86.2737, 31.4012, -93.4148])) for m in mags}
    with open(POINTS_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")
    kit.export(parts, FBX_GUN)
    kit.export(mags, FBX_MAGS)
    for name, bd in bounds.items():
        print("%-28s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
