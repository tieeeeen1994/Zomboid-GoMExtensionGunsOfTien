"""M3 submachine gun ("Grease Gun") model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_m3.py -- [--size 1024] [--samples 48] [--debug DIR]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_M3.fbx            M3_BODY, M3_STOCK
    M/models_X/weapons/magazines/GunsOfTien_M3_magazines.fbx 45Magazine30_M3, 45Magazine40_M3 (GoM's MAC-10
                                                             magazines drawn as M3 magazines on this gun),
                                                             45Magazine30_M3_GoM (ours on GoM's MAC-10)
    M/textures/weapons/GunsOfTien/M3.png                      512
    M/textures/weapons/GunsOfTien/45Magazine30_M3.png         128 (both magazines)
    scripts/m3_points.json                                   attachment points (game space)

The US Army's stamped-steel .45 submachine gun (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt
635"), main mod, as the M3A1 of 1944, the tank crews' gun until the 1990s: no cocking crank (the bolt is drawn back
with a finger through the long ejection port), the receiver tube with its domed rear cap, the front ring, the knurled
barrel nut and the 8" barrel, the long hinged ejection cover with its safety lug, the rear sight's bent strip and the
front blade, the lower receiver with the trigger housing's side panels, the stamped grip with its checkered panels
and the oiler's cap under it, the wide flat trigger in its spring-strip guard, the magazine housing and catch, the
stock's rear bracket, catch and guide tubes, and the sliding wire stock: one rod bent into two legs and a narrow butt
loop. Its magazine is the single-feed 30-round box the MAC-10 .45 also takes (Ingram built the MAC-10 for it): GoM's
MAC-10 magazines (30 and its extended 40) are the M3's, drawn here by our own magazine models.

Remodelled 2026-12-02 (user: "The triggers and some stocks are terrible"): the first model was an M3 with its crank,
read off a 1.66 px a mm museum crop, a wire outline for a trigger, a stub for a butt. Now measured on Rock Island
Auction lot 89/1363 (a Guide Lamp M3A1, right side, stock out, 4800 px; references/m3/raw/ria_000.jpg, its left side
ria_001.jpg): the muzzle at x 4799, the bore at y 295, 6.318 px a mm from the 757 mm overall length with the stock
out; the receiver cap's rear is then at L 505, the barrel shows 163 mm ahead of its bushing and is 19 mm thick, the
tube 50 across (2"), the magazine 38.5 deep and 245 long (173 below the housing). Profiles in (L, H) mm: L back from
the muzzle, H up with the bore at 100, read off 1 mm grids (scripts/photo_grid.py ... 4799 295 6.318 ... --flip).
Widths (not in the photos): the lower receiver 34, the grip 28, the magazine 22, the rods 41 apart.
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
sys.path.insert(0, os.path.join(HERE, "post93"))
import build_mp7 as kit  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_M3.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_M3_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "m3_points.json")
MAGS = {"45Magazine30_M3": 30, "45Magazine40_M3": 40}

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "dark", "mag", "brass"]
kit.MATS[:] = MATS

BORE = 100.0
R_TUBE, R_RING, R_NUT, R_BARREL = 25.0, 27.5, 29.0, 9.5
REAR = 505.0                                # the receiver cap's rear
TRIGGER_L = 424.0                           # the trigger's flat front face is at L 420.5
L0, H0 = TRIGGER_L + 57.5, BORE - 16.0      # GoM's M24 rule for a straight stock (build_ppsh41.py)
MAG_POINT = (238.75, 80.0)                  # the middle of the magazine's top, up in the housing
MAG_DEPTH, MAG_HALF = 38.5, 11.0
MAG_LEN = {30: 245.0, 40: 245.0 + 10 * 4.4}
# Our 30 on GoM's MAC-10 (user, 2026-12-02): GoM draws its MAC-10 magazines in the gun's own space (neither model has a
# "magazine" attachment), and GoM's MAC-10 is modelled upside down (the pistol rule: +z down, the magazine hanging
# along +z). GoM's 30 there (smgs.fbx, game frame): x -0.0106..0.0106, y 0.0254..0.0567, z -0.0433 (its top) ..0.1261.
# So ours is turned 180 degrees about y, scaled to GoM's length (0.1694 / 0.1477: GoM's MAC-10 at about 0.00069 a mm)
# and its top's middle put on GoM's.
GOM_MAC10_TOP = (0.0, (0.0254 + 0.0567) / 2, -0.0433)
GOM_MAC10_SCALE = round((0.1261 + 0.0433) / (MAG_LEN[30] * K), 4)
STOCK_TRAVEL = 178.0                        # 757 mm out, 579 in
ROD_X, ROD_H, ROD_R = 20.5, 77.0, 3.7       # the stock's two rods, outside the housing under the tube's sides
HOUSING_HALF, GRIP_HALF = 17.0, 14.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)] from the rear forward."""
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def tube(b, path, r, seg=8, mat="steel"):
    """A round wire along a 3D polyline [(x, L, H)] in photo mm (parallel-transported rings, capped ends;
    build_skorpion.py's)."""
    pts = [Vector((x, L0 - L, H - H0)) for x, L, H in path]
    n = len(pts)
    t_prev = (pts[1] - pts[0]).normalized()
    ref = Vector((1.0, 0.0, 0.0)) if abs(t_prev.x) < 0.9 else Vector((0.0, 0.0, 1.0))
    u = t_prev.cross(ref).normalized()
    v = t_prev.cross(u).normalized()
    rings = []
    for i, p in enumerate(pts):
        if i == 0:
            t = t_prev
        elif i == n - 1:
            t = (pts[i] - pts[i - 1]).normalized()
        else:
            t = ((pts[i + 1] - pts[i]).normalized() + (pts[i] - pts[i - 1]).normalized()).normalized()
        axis = t_prev.cross(t)
        if axis.length > 1e-9:
            rot = Matrix.Rotation(t_prev.angle(t), 3, axis.normalized())
            u, v = rot @ u, rot @ v
        t_prev = t
        rings.append([b.bm.verts.new(p + u * (r * math.cos(2 * math.pi * k / seg))
                                     + v * (r * math.sin(2 * math.pi * k / seg))) for k in range(seg)])
    faces = []
    for ra, rb in zip(rings, rings[1:]):
        for k in range(seg):
            k1 = (k + 1) % seg
            faces.append(b.bm.faces.new((ra[k], ra[k1], rb[k1], rb[k])))
    faces.append(b.bm.faces.new(rings[0][::-1]))
    faces.append(b.bm.faces.new(rings[-1]))
    return b._finish([w for ring in rings for w in ring], faces, mat, 0.0, None)


def smooth(points, n=4):
    """A Catmull-Rom curve through [(L, H)], n steps a span."""
    p = [points[0]] + list(points) + [points[-1]]
    out = []
    for i in range(1, len(p) - 2):
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p[i][a]) + (-p[i - 1][a] + p[i + 1][a]) * t
                                    + (2 * p[i - 1][a] - 5 * p[i][a] + 4 * p[i + 1][a] - p[i + 2][a]) * t * t
                                    + (-p[i - 1][a] + 3 * p[i][a] - 3 * p[i + 1][a] + p[i + 2][a]) * t ** 3)
                             for a in range(len(p[i]))))
    out.append(tuple(points[-1]))
    return out


def band(centre, thick):
    """Outer and inner polylines `thick` apart about a centre line [(L, H)], in game (y, z)."""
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


# Every profile below is read off the Rock Island photo's 1 mm grid (tmp/review/m3a1/g_*.png, photo_grid.py).
HOUSING = [(504, 90), (504, 70), (478, 60), (440, 60), (440, 41.5), (392, 41.5), (388, 37.5), (385, 31.5),
           (383, 31), (314, 31), (277, 54), (262, 52), (262, 90)]
PANEL = [(383, 86), (383, 33), (381.5, 31), (314, 31), (277, 54), (264, 53), (264, 86)]
BUMPS = [[(383, 73), (372, 73), (370.5, 72), (369.8, 70), (370.5, 68), (372, 67), (383, 67)],
         [(361, 73), (352, 73), (350.5, 72), (349.8, 70), (350.5, 68), (352, 67), (361, 67), (362.2, 68.5),
          (362.2, 71.5)]]
# the stock's rear bracket: its lower edge slants down to the grip, notched round the catch
BRACKET_LOW = [(504, 89), (436, 89), (436, 71), (441, 62), (448, 61.5), (455, 69), (462, 69), (462, 60.5),
               (480, 60.5), (504, 70)]
BRACKET_TOP = [(501, 98), (438, 98), (437, 88), (502, 88)]
CATCH = ((469.0, 73.0), 5.5)
GUIDE = (385.0, 284.0, 81.0, 4.3)           # the rods' guide tubes on the housing's sides: L rear, L front, H, radius
GRIP = [(504, 70), (500, 63), (492, 56.5), (487.5, 50), (485.5, 44), (486.5, 38), (490, 30), (494, 20), (497.5, 10),
        (500.5, 0), (503, -10), (506, -20), (508, -27), (508, -32), (505, -37.5), (498, -40.5), (462, -44.5),
        (455.5, -43), (451, -38), (449, -30), (447.5, -20), (446, -10), (444.5, 0), (442.5, 10), (440, 20),
        (437, 30), (433.5, 40), (432, 50), (433, 62), (440, 66), (470, 70)]
PANEL_TOP, PANEL_BOTTOM, PANEL_HALF = 46.0, -34.0, 15.5      # the checkered panel, along the grip's lean
OILER = (481.0, -41.0, -48.0, 7.5)          # the oiler's knurled cap under the grip: L, H top, H bottom, radius
TRIGGER = [(420.5, 44), (420.5, 18), (425, 14.5), (440, 15.5), (441, 44)]
GUARD = [(376, 34), (376, 27), (377, 22), (379.5, 17.5), (385, 13), (395, 9), (410, 6.5), (420, 6.8), (430, 8.5),
         (440, 11.5), (445, 13.5)]
MAG_HOUSING = [(261, 90), (261, 12), (259, 10), (218, 10), (216, 12), (216, 52), (211, 60), (206.5, 72),
               (206.5, 90)]
MAG_CATCH = [(262.5, 56), (252, 56), (252, 76), (257, 76), (257, 70), (262.5, 70)]
FRONT_SIGHT = [(215, 124), (213, 131), (211.5, 136.5), (203.5, 137), (201.5, 131), (200, 124)]
REAR_SIGHT = [(487, 124), (487.5, 143), (486, 146), (482.5, 146.5), (481, 140), (478, 135.5), (470, 131.5),
              (464, 128), (461.5, 124), (461.5, 121), (490, 121), (490, 124)]
PEEP = (140.5, 2.3)                         # the aperture through the upright: H, radius
COVER = (339.0, 216.0, 100.5, 129.5)        # the M3A1's long ejection cover: L rear, L front, H lower edge, H top
SAFETY_LUG = [(292, 101), (258, 101), (258, 110.5), (292, 110.5)]
COVER_RIVETS = ((318.0, 125.5), (291.0, 120.5), (238.0, 120.0))
LATCH = [(190, 75), (178, 72), (176, 66.5), (180, 64), (190, 70)]


def build_body():
    b = kit.Builder()
    # the receiver tube and its domed rear cap; the front ring, the knurled barrel nut, the bushing, the barrel
    lathe_y(b, BORE, [(REAR + 0.5, 0.0), (REAR + 0.5, R_TUBE - 4.5), (REAR - 0.5, R_TUBE - 1.6),
                      (REAR - 3.0, R_TUBE), (196.0, R_TUBE), (196.0, 0.0)], seg=32)
    lathe_y(b, BORE, [(197.5, 0.0), (197.5, R_RING - 1.0), (196.0, R_RING), (187.0, R_RING), (185.5, R_RING - 1.2),
                      (185.5, 0.0)], seg=32)
    lathe_y(b, BORE, [(186.0, 0.0), (186.0, R_NUT - 1.0), (185.0, R_NUT), (172.0, R_NUT), (171.0, R_NUT - 1.0),
                      (171.0, 15.5), (168.5, 14.5), (165.5, 12.5), (163.0, R_BARREL + 0.4), (163.0, 0.0)], seg=32)
    lathe_y(b, BORE, [(164.0, 0.0), (164.0, R_BARREL), (1.2, R_BARREL), (0.0, R_BARREL - 1.2), (0.0, 0.0)],
            seg=20, mat="metal")
    lathe_y(b, 98.5, [(REAR + 3.0, 0.0), (REAR + 3.0, 1.4), (REAR + 2.2, 1.9), (REAR - 1.0, 1.9), (REAR - 1.0, 0.0)],
            seg=8)
    # the lower receiver under the tube, the trigger housing's proud side panels with their two ribs
    slab(b, HOUSING, half=HOUSING_HALF, bevel=1.4, res=1)
    slab(b, PANEL, half=HOUSING_HALF + 0.9, bevel=0.8, res=0)
    for rib in BUMPS:
        slab(b, rib, half=HOUSING_HALF + 1.9, bevel=0.9, res=0)
    # the rear bracket the stock's rods run through, its catch on both sides, the guide tubes ahead of it
    slab(b, BRACKET_LOW, half=ROD_X + 5.0, bevel=1.4, res=1)
    slab(b, BRACKET_TOP, half=R_TUBE + 0.7, bevel=1.0, res=0)
    (cL, cH), cr = CATCH
    for s in (1, -1):
        x = s * (ROD_X + 5.0)
        b.lathe("x", (0.0, L0 - cL, cH - H0), [(x - s * 1.0, 0.0), (x - s * 1.0, cr), (x + s * 2.4, cr),
                                               (x + s * 3.2, cr - 1.0), (x + s * 3.2, 0.0)], seg=14,
                mat="metal")
        gr, gf, gh, grad = GUIDE
        lathe_y(b, gh, [(gr, 0.0), (gr, grad), (gf + 1.0, grad), (gf, grad - 1.2), (gf, 0.0)], seg=10, x=s * ROD_X)
    # the grip (a hollow stamping: the oiler's cap under it), the wide flat trigger, the spring-strip guard
    slab(b, GRIP, half=GRIP_HALF, bevel=4.5, res=2)
    oL, oT, oB, orad = OILER
    b.lathe("z", (0.0, L0 - oL, 0.0), [(oB - H0, 0.0), (oB - H0, orad - 1.0), (oB - H0 + 1.0, orad),
                                       (oT - H0 - 2.5, orad), (oT - H0 - 2.5, orad - 2.0), (oT - H0 + 3.0, orad - 2.0),
                                       (oT - H0 + 3.0, 0.0)], seg=14, mat="metal")
    slab(b, TRIGGER, half=5.0, bevel=1.1, res=1, mat="metal")
    outer, inner = band(smooth(GUARD, 3), 1.6)
    b.strip(outer, inner, -4.0, 4.0, mat="metal")
    # the magazine housing and its catch
    slab(b, MAG_HOUSING, half=13.8, bevel=1.4, res=1)
    for s in (1, -1):
        slab(b, MAG_CATCH, half=1.3, bevel=0.5, res=0, mat="metal", x0=s * 14.6)
    slab(b, LATCH, half=2.2, bevel=0.6, res=0, mat="metal")
    # sights: the front blade's housing, the rear sight's bent strip (its aperture is painted)
    slab(b, FRONT_SIGHT, half=3.2, bevel=0.8, res=0)
    slab(b, REAR_SIGHT, half=8.0, bevel=0.9, res=0)
    # the ejection cover: a curved stamping round the tube's upper right, hinged along the top, with its safety lug
    cr_, cf_, clow, ctop = COVER
    r_in, r_out = R_TUBE + 0.25, R_TUBE + 1.7
    a0 = math.degrees(math.asin((clow - BORE) / r_out))
    a1 = 80.0                                   # up to the hinge, just right of the top
    steps = 9
    arc_o = [(-r_out * math.cos(math.radians(a0 + (a1 - a0) * i / steps)),
              BORE - H0 + r_out * math.sin(math.radians(a0 + (a1 - a0) * i / steps))) for i in range(steps + 1)]
    arc_i = [(-r_in * math.cos(math.radians(a0 + (a1 - a0) * i / steps)),
              BORE - H0 + r_in * math.sin(math.radians(a0 + (a1 - a0) * i / steps))) for i in range(steps + 1)]
    b.prism("y", arc_o + arc_i[::-1], L0 - cr_, L0 - cf_, mat="dark", bevel=0.5)
    hx, hz = arc_o[-1]
    b.lathe("y", (hx, 0.0, hz + 1.2), [(L0 - cr_ - 1.0, 0.0), (L0 - cr_ - 1.0, 2.0), (L0 - cf_ - 4.0, 2.0),
                                       (L0 - cf_ - 4.0, 0.0)], seg=8, mat="dark")
    lug_x = -(math.sqrt(r_out ** 2 - 5.0 ** 2) + 0.6)
    slab(b, SAFETY_LUG, half=1.6, bevel=0.6, res=0, mat="metal", x0=lug_x)
    return b.to_object("M3_BODY")


def stock_path():
    """The single bent rod, [(x, L, H)]: forward along the right side, down the butt loop's rear leg, across the
    bottom, up its front leg and forward along the left side (the photo shows the two legs 14 mm apart along L)."""
    x = ROD_X
    h = ROD_H
    right = [(-x, 734.0, h), (-x, 743.0, h - 0.6), (-x, 749.5, h - 3.0), (-x, 753.5, h - 8.0),
             (-x + 0.3, 755.3, h - 16.0), (-x + 1.5, 755.5, 45.0), (-x + 4.0, 755.0, 20.0), (-x + 6.5, 754.2, 0.0),
             (-11.0, 753.5, -12.0), (-7.5, 752.0, -19.5)]
    bottom = [(-3.5, 750.2, -22.6), (0.0, 748.5, -23.3), (3.5, 746.8, -22.6)]
    left = [(7.5, 745.0, -19.5), (11.0, 743.5, -12.0), (x - 6.5, 742.3, 0.0), (x - 4.0, 741.5, 20.0),
            (x - 1.5, 741.5, 38.0), (x - 0.3, 743.0, 52.0), (x, 746.0, 62.0), (x, 748.0, 68.0), (x, 747.5, 73.0),
            (x, 744.0, h - 0.8), (x, 738.0, h), (x, 730.0, h)]
    bend = smooth(right + bottom + left, 3)
    return [(-x, 440.0, h)] + bend + [(x, 440.0, h)]


def build_stock():
    """The sliding wire stock pulled out (757 mm overall): one rod bent into two legs and a narrow butt loop;
    `stock_folded` slides it in."""
    b = kit.Builder()
    tube(b, stock_path(), ROD_R, seg=10, mat="metal")
    return b.to_object("M3_STOCK")


def build_magazine(name, rounds):
    """The single-feed .45 box in its own frame: origin at the middle of its top, straight down; the two ribs up
    its back, the floor plate."""
    b = kit.Builder()
    n = MAG_LEN[rounds]
    d, w = MAG_DEPTH / 2, MAG_HALF
    kit.slab(b, [(-d + 4.0, 0.0), (d, 0.0), (d, -n + 3.0), (-d + 4.0, -n + 3.0)], (), w, 1.2, 1, "mag", 0.0)
    kit.slab(b, [(-d, -9.0), (-d + 4.6, -9.0), (-d + 4.6, -n + 3.0), (-d, -n + 3.0)], (), w - 2.2, 1.3, 1, "mag", 0.0)
    kit.slab(b, [(-d - 0.8, -n + 3.5), (d + 0.8, -n + 3.5), (d + 0.8, -n), (-d - 0.8, -n)], (), w + 0.8, 0.8, 1,
             "mag", 0.0)
    b.lathe("y", (0.0, 0.0, -6.5), [(-12.0, 0.0), (-12.0, 5.9), (8.0, 5.9), (11.0, 5.4), (17.0, 3.6), (19.0, 0.0)],
            seg=10, mat="brass")
    return b.to_object(name)


BASE = {"steel": (76, 74, 69), "metal": (58, 56, 53), "dark": (42, 43, 40), "mag": (27, 28, 30),
        "brass": (156, 122, 64)}


def gom_mac10_copy(mag):
    """45Magazine30_M3 as 45Magazine30_M3_GoM, in GoM's MAC-10 space (GOM_MAC10_TOP). Mesh data is game (x, y, -z)
    (kit.Builder.to_object); the turn about y keeps the winding."""
    me = mag.data.copy()
    me.name = mag.name + "_GoM"
    s, (tx, ty, tz) = GOM_MAC10_SCALE, GOM_MAC10_TOP
    for v in me.vertices:
        x, y, z = v.co                                  # data: game z = -z
        v.co = (-x * s + tx, y * s + ty, -z * s - tz)   # game (-x, y, -z) s + t, back to data
    ob = bpy.data.objects.new(me.name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def common(maps, col, mat):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4      # parkerised: a fine mottle
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.97 + 0.1 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 55.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    if kind == "body":
        steel = mat == MATS.index("steel")
        metal = mat == MATS.index("metal")
        dark = mat == MATS.index("dark")
        rr = np.hypot(x, H - BORE)
        ang = np.degrees(np.arctan2(H - BORE, x))
        # the barrel nut's diamond knurling, the weld bead behind it
        nut = steel & (L > 171.5) & (L < 185.5) & (rr > R_NUT - 1.2)
        col[nut & ((np.mod(ang + L * 2.0, 7.0) < 2.4) | (np.mod(ang - L * 2.0, 7.0) < 2.4))] *= 0.55
        col[steel & (L > 187.0) & (L < 196.5) & (rr > R_RING - 0.8) & (np.mod(ang, 9.0) < 1.5)] *= 0.8
        # the grip's checkered panels (pressed diamonds), along the grip's lean
        gL = L + 0.224 * (H - PANEL_TOP) - 461.5
        gH = np.clip(H, PANEL_BOTTOM + 4.0, PANEL_TOP - 4.0)
        panel = (steel & side & (np.abs(x) > GRIP_HALF - 1.5) & (H < PANEL_TOP) & (H > PANEL_BOTTOM)
                 & (np.hypot(np.clip(np.abs(gL) - (PANEL_HALF - 4.0), 0, None), H - gH) < 4.0))
        edge_d = np.hypot(np.clip(np.abs(gL) - (PANEL_HALF - 4.0), 0, None), H - gH)
        col[panel] *= 0.86
        col[panel & (edge_d > 3.0)] *= 0.72                                    # the panel's pressed border
        col[panel & (edge_d <= 3.0) & ((np.mod(gL + H, 4.4) < 1.5) | (np.mod(gL - H, 4.4) < 1.5))] *= 0.62
        # the tube's welded seam along the top, the housing's pins, the cover's rivets
        col[steel & (np.abs(x) < 0.7) & (H > BORE + R_TUBE - 1.0) & (L > 345.0) & (L < 460.0)] *= 0.72
        for cL, cH, cr in ((425.0, 59.5, 2.0), (282.0, 62.0, 2.0), (265.0, 62.0, 2.0)):
            d = np.hypot(L - cL, H - cH)
            col[steel & side & (d < cr)] += 16
            col[steel & side & (np.abs(d - cr) < 0.45)] *= 0.5
        for cL, cH in COVER_RIVETS:
            d = np.hypot(L - cL, H - cH)
            col[dark & (x < 0) & (d < 2.6)] += 30
            col[dark & (x < 0) & (np.abs(d - 2.6) < 0.5)] *= 0.6
        col[metal & (x < -R_TUBE) & (L > 257.0) & (L < 293.0) & (H > 100.0) & (H < 111.5)] += 26   # the worn lug
        # the rear sight's aperture, the bore, the oiler cap's knurling
        ap = (np.abs(n[..., 1]) > 0.6) & (L > 480.0) & (L < 489.0) & (np.hypot(x, H - PEEP[0]) < PEEP[1])
        col[steel & ap] = 6
        col[metal & (rr < 5.7) & (L < 1.5)] = 8
        col[metal & (H < OILER[1] - 2.0) & (L > 470.0) & (L < 492.0)
            & (np.mod(np.degrees(np.arctan2(L - OILER[0], x)), 12.0) < 4.0)] *= 0.6
    elif kind == "stock":
        col *= (0.86 + 0.28 * kit.vnoise(p, 9.0, 7))[..., None]                 # a worn, browned rod
        col[..., 0] *= 1.08
    elif kind == "mag":
        ms = mat == MATS.index("mag")
        col[ms & side & (H < -8.0) & (H > -10.0)] *= 1.5                        # the catch band's lower edge
        col[ms & (np.abs(n[..., 1]) > 0.6) & (np.abs(np.abs(x) - 3.0) < 0.6) & (H < -12.0)] *= 0.6
    col = common(maps, col, mat)
    return np.clip(col, 0, 255)


def texture(objects, contexts, kinds, size, path):
    bake = max(size * 4, kit.BAKE // (256 // size) if size < 256 else kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, ctx, kind in zip(objects, contexts, kinds):
        maps = kit.bake_maps(ob, ctx, bake)
        c = paint(maps, kind)
        m = maps["cover"]
        col[m] = c[m]
        cover |= m
    col = kit.dilate(col, cover, 4 * (bake // size))
    kit.save_png(col, size, path)


def gp(L, H, x=0.0):
    return [round(x * K, 4) + 0.0, round((L0 - L) * K, 4) + 0.0, round((H - H0) * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def points(bounds):
    pts = {
        "muzzle": {"offset": gp(0.0, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(0.0, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_POINT), "rotate": ZERO},
        "stock": {"offset": ZERO, "rotate": ZERO},
        "stock_folded": {"offset": [0.0, round(STOCK_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = GoM's M24 rule for a "
                 "straight stock: the trigger 57.5 mm ahead, the bore 16 mm over it (photo L %.1f, H %.0f)" % (L0, H0),
        "magazine": "45Magazine30_M3 / 45Magazine40_M3 (GoM's MAC-10 magazines drawn as the M3's), origin at the "
                    "middle of the top",
        "stock_folded": "M3_STOCK slid in %.0f mm" % STOCK_TRAVEL,
    }
    pts["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K,
                      "photo": {"file": "references/m3/raw/ria_000.jpg", "x0": 4799.0, "y0": 295.0,
                                "px_per_mm": 6.318}}
    pts["_bounds"] = bounds
    return pts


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
    body, stock = build_body(), build_stock()
    mags = [build_magazine(n, r) for n, r in MAGS.items()]
    kit.unwrap([body, stock], 0.004)
    for m in mags:
        kit.unwrap([m], 0.01)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture([body, stock], [[body], [stock]], ["body", "stock"], 512, os.path.join(TEX_DIR, "M3.png"))
    for m in mags:
        texture([m], [[m]], ["mag"], 128, os.path.join(TEX_DIR, m.name + ".png"))
    mags.append(gom_mac10_copy(mags[0]))       # after the texture: it shares the 30's UVs and texture
    bounds = {o.name: kit.bounds_of(o) for o in [body, stock] + mags}
    pts = points(bounds)
    bounds["M3_STOCK_folded"] = kit.bounds_of(stock, (0, STOCK_TRAVEL * K, 0))
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export([body, stock], FBX_GUN)
    kit.export(mags, FBX_MAGS)
    for name, bd in bounds.items():
        print("%-24s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
