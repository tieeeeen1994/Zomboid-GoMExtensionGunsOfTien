"""PM-63 RAK machine pistol model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_pm63.py -- [--samples 48]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_PM63.fbx            PM63_BODY, PM63_SLIDE, PM63_STOCK_FOLDED / _DEPLOYED,
                                                               PM63_FOREGRIP_FOLDED / _DEPLOYED
    M/models_X/weapons/magazines/GunsOfTien_PM63_magazines.fbx 9x18Magazine15_PM63, 9x18Magazine25_PM63
    M/textures/weapons/GunsOfTien/PM63.png                      512
    M/textures/weapons/GunsOfTien/9x18Magazine15_PM63.png       128 (both magazines)
    scripts/pm63_points.json                                   attachment points (game space)

Poland's 9x18mm pistolet maszynowy wz. 1963 "RAK" (user, 2026-12-07: "let's add more tokarev and makarov chambered
guns"), main mod: an open-bolt machine pistol whose slide carries both sights and ends in a spoon-shaped
compensator ahead of the muzzle; a folding plastic foregrip under the frame's front, the magazine in the grip, and
a stock of two flat rails that run along the frame's sides and pull out to the rear, with a butt plate that folds
under the frame.

Measured on references/pm63/raw/sally_004.jpg (a 1971 gun, left side, stock in, foregrip up, 2560 px), levelled by
0.27 degrees to references/pm63/grids/sally_004_level.jpg: the spoon's tip at x 122, the datum row at y 728,
7.096 px a mm from the 333 mm length with the stock in. Profiles in (L, H) mm: L back from the spoon's tip, H up
with the datum at 100 (the axis of the recoil spring's guide tube under the spoon; the bore is at H 113.3, inside
the slide), read off 5 mm grids (scripts/photo_grid.py ... 122 728 7.096 ...; references/pm63/grids/l_*.png).
Pass 1 (2026-12-08) put four more photos in that frame (scripts/photo_level.py; grids/a0, a1, e10, w3_level.jpg,
listed in the points file's _extras.photos): the pulled stock hangs 6.5 degrees about the knob, 246 mm back, its
plate 67 degrees off the rails; the slide runs 55.5 mm; the 25-round magazine ends at H -67.5; the slide is round
on top with a flat rib ahead of the port (top and right, L 181-211); foregrip down = swung 88 degrees.
Guesses, named: every width (slide and frame 26, across the rails 32, grip and foregrip 27, magazine 20, spoon 17:
the top view raw/sally_005.jpg is oblique; the patent's section agrees within 1-2 mm), the 15-round magazine's top,
the darker lower band of the pulled rails (a thin flange).
"""

import sys as _sys
_sys.dont_write_bytecode = True
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
import build_mp7 as kit  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_PM63.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_PM63_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "pm63_points.json")

K = 0.000603
K_OLD = 0.00072
kit.K = K
MATS = ["steel", "metal", "rail", "plastic", "mag", "bolt"]
kit.MATS[:] = MATS
ZERO = [0.0, 0.0, 0.0]

BORE = 100.0                         # the grids' datum row: the axis of the spring guide under the barrel, not the bore
L0, H0 = 256.0, 84.0                 # the hollow under the frame's tail, over the grip's back (the Skorpion's origin rule)
BARREL_H, R_BARREL, MUZZLE = 113.3, 6.0, 61.0    # the barrel, inside the slide: its mouth at the spoon's root
R_GUIDE, GUIDE_TIP = 5.5, 39.5       # the recoil spring's guide tube under the spoon; it goes back with the slide
FRAME_HALF, SLIDE_HALF, GRIP_HALF, FORE_HALF, RAIL_HALF, MAG_HALF = 13.0, 13.0, 13.5, 13.5, 1.5, 10.0
RAIL_X = FRAME_HALF + RAIL_HALF
SLIDE_BOTTOM = 109.6                 # 0.7 mm into the frame (top 110.3): drawn edge to edge, daylight showed between them
PIVOT = (71.6, 79.6)                 # the foregrip's pivot
FORE_SWING = 88.3                    # degrees from folded (lying back under the frame) to down
KNOB = (313.4, 107.5, 7.5)           # the stock catch's round knob at the frame's rear: L, H, radius
STOCK_PULL = 246.0                   # the rails' way out (fw_010: the hinge pin 245 mm back; published 583 - 333 = 250)
DROOP = 6.5                          # the pulled stock hangs down about the knob: 6.5 degrees in fw_010, 5.1 propped in sally_000
HINGE = (330.0, 106.0)               # the butt plate's hinge pin at the rails' rear
PLATE_SWING = -113.0                 # from lying forward under the frame to 67 degrees off the rails (fw_010 65, sally_000 70)
MAG_TOP = (235.0, 92.0)              # the middle of the magazine's top, up in the grip
MAG_DEPTH = 30.0                     # fw_010: 30 mm, L 221.4 to 251.4 (sally_004's base plate ends at 248.5)
MAG_LEN = {15: 93.5, 25: 159.5}      # fw_010: the 25's base plate at H -67.5
BOLT_TRAVEL = 55.5                   # fw_010 (cocked): both sights 55.5 mm behind their place in sally_004


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)] from the rear forward."""
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def disc(b, L, H, r, xa, xb, seg=14, mat="metal"):
    """A round boss across the gun at (L, H), from x xa to xb."""
    b.lathe("x", (0.0, L0 - L, H - H0), [(xa, 0.0), (xa, r), (xb, r), (xb, 0.0)], seg=seg, mat=mat)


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
                             for a in range(2)))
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


def swing(points, pivot, deg, shift=0.0):
    """[(L, H)] turned about `pivot` by `deg` (from +L toward -H), then moved `shift` along L."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(pivot[0] + (L - pivot[0]) * c + (H - pivot[1]) * s + shift,
             pivot[1] - (L - pivot[0]) * s + (H - pivot[1]) * c) for L, H in points]


# Every profile below is read off the measuring photo's grids (references/pm63/grids/l_*.png).
# the slide: its spoon ahead of the muzzle, the body over the rails, the two sights
SPOON = [(60, 120), (55, 118.5), (40, 116.5), (25, 114.5), (1, 112.5), (0.3, 111), (0.3, 109.5), (1.5, 107),
         (5, 105.3), (60, 105.3)]
SLIDE = [(60, 110.5), (60, 120), (60.5, 123), (61.5, 126), (62.3, 127.6), (86, 127.7), (207.5, 128.3), (208.5, 130),
         (213, 131.2), (320, 130.8), (321.5, 129.5), (322, 118.5), (324, 117), (324.3, 111), (323, 110.5)]
FRONT_SIGHT = [(63, 126.5), (65, 130.3), (67, 132.5), (70, 134.6), (72, 135.3), (74.5, 135.5), (75, 134.5),
               (76, 132.5), (78, 130.5), (80, 129.2), (84, 126.5)]
REAR_EAR = [(213.5, 127.5), (213.5, 130.5), (215, 133.5), (218, 137), (220.5, 139.3), (222.5, 139.8), (225, 139.3), (228, 136.5),
            (230.5, 133.5), (232, 130.5), (232, 127.5)]
REAR_LEAF = [(216, 128.5), (217.5, 134.5), (221, 136.5), (225, 136.5), (228, 134.5), (229, 128.5)]
SERRATIONS = (230.0, 310.0, 121.0, 129.5)       # the slide's grip serrations: L, L, H, H
SPOON_FLOOR = [(1.5, 107), (5, 105.3), (60.5, 105.3), (60.5, 108.3), (3, 108.3)]
PORT = (181.0, 211.0, 122.0, 6.0)               # the ejection port, top and right: L, L, its lower edge on the right, how far past the middle
HUMP = [(137, 124), (140, 128.2), (181, 128.2), (183, 124)]     # the right shoulder's raised stretch ahead of the port
# the frame
FRAME_CORE = [(57.5, 110.3), (57.5, 96.5), (216, 96.5), (255, 97.5), (326, 99.6), (326, 110.3)]
FORE_BLOCK = [(60, 96.6), (60, 82), (61, 74), (65, 69.5), (71, 68), (80, 73), (86, 77.5), (105, 75.9), (130, 74.2),
              (165.2, 72), (165.2, 96.6)]         # its rear face 1 mm into the guard's root
FRAME_MID = [(163.5, 96.6), (163.5, 86.5), (166, 89), (172, 89.5), (188, 89), (199, 86.8), (203, 83), (207, 78),
             (209.5, 73), (210.8, 70), (210, 66), (212.5, 62.5), (214, 60.2), (215, 64), (216, 96.6)]
GUARD = [(164.3, 87), (164.2, 80), (165.5, 73), (169.5, 67.5), (176, 63.3), (186, 61.4), (196, 61.6), (204, 63.5),
         (210, 66.8)]
# the trigger: a broad blade, its front a hollow crescent down to a point (references/pm63/grids/l_trigger.png, 4x)
TRIGGER = [(188.3, 88.8), (190, 85), (190.9, 80), (190.8, 75), (190, 70), (188.5, 66), (187.2, 63.5), (187.4, 62.7),
           (188.3, 63), (190.5, 64.6), (194, 66.5), (197.5, 68.5), (199.5, 69.7), (199.8, 72), (200, 78),
           (200.5, 84), (201.3, 87)]
GRIP_FRAME = [(212.5, 97), (255, 97.6), (255, 76), (223, 76), (223, 6), (216, 5), (212, 14), (212.5, 50)]
GRIP = [(221.5, 78.5), (253.5, 78.5), (255, 70), (258, 60), (261.5, 50), (264.5, 40), (267, 30), (268.7, 22),
        (268.5, 16), (266.5, 10), (263, 6), (258, 4.2), (228, 5), (224, 7.5), (222, 12), (221.5, 40)]
GRIP_RIBS = (225.0, 245.0, 15.0, 78.0, 4.0)     # L, L, H, H, pitch
HEEL_CATCH = [(205, 4.5), (216, 4), (216, 8), (210.5, 8.5), (205, 7)]
FRAME_TAIL = [(253, 100.5), (253, 97.5), (254, 80), (256, 84), (259, 88.5), (264, 92), (272, 94.5), (285, 96),
              (300, 97), (326, 99.5), (326, 100.5)]
SAFETY = [(245, 96), (245, 80), (246.5, 78.5), (249.5, 78.5), (250.5, 80), (250.5, 96)]
SLING_LOOP = [(298, 98), (298, 91), (300, 88.2), (305, 88.2), (307, 91), (307, 98)]
SLING_HOLE = [(300.2, 96), (300.2, 92), (301.5, 90.4), (303.5, 90.4), (304.8, 92), (304.8, 96)]
# the foregrip, folded up under the frame
FOREGRIP = [(73, 67), (76, 62), (82, 59.5), (105, 57), (130, 55.5), (140, 55), (150, 53.5), (157, 50.5),
            (160, 49), (163.5, 49.2), (164.8, 52), (164.8, 60), (164.8, 72.8), (130, 75), (105, 76.7), (86, 78.3),
            (80, 74), (75, 70.5)]          # its top 1 mm into the fore block (scripts/gap_scan.py: a hairline along it)
# the stock, in: a rail on each side from the frame's front to its rear, the hinge block, the plate under the frame
# out: the same parts 246 mm back and hanging 6.5 degrees about the knob, the plate swung down; the rails show a
# darker lower band there (15 mm in all, fw_010 and sally_000), drawn as a thin flange only on the pulled stock
RAIL = [(57.5, 98), (59, 96.8), (322, 99.8), (322, 110), (59, 109.6), (57.5, 108.4)]
FLANGE = [(59, 92.3), (322, 95.3), (322, 100.3), (59, 97.3)]
HINGE_BLOCK = [(322, 99.5), (334, 99.5), (334, 112.5), (322, 112.5)]
PLATE = [(272, 93.0), (276, 92.4), (300, 92.2), (326, 92.6), (331, 93.8), (334, 98), (334.5, 103), (331.5, 103),
         (330.5, 100.5), (326, 100.0), (300, 97.6), (285, 96.6), (276, 96.2), (272, 95.6)]     # up against the frame's tail


def build_body():
    b = kit.Builder()
    lathe_y(b, BARREL_H, [(205.0, 0.0), (205.0, R_BARREL), (MUZZLE + 0.8, R_BARREL), (MUZZLE, R_BARREL - 0.8),
                          (MUZZLE, 0.0)], seg=16, mat="metal")
    slab(b, FRAME_CORE, half=FRAME_HALF, bevel=0.8)
    slab(b, FORE_BLOCK, half=FRAME_HALF, bevel=1.2, res=1)
    slab(b, FRAME_MID, half=FRAME_HALF - 0.5, bevel=1.0)
    outer, inner = band(smooth(GUARD, 3), 1.8)
    b.strip(outer, inner, -4.5, 4.5, mat="steel")
    slab(b, TRIGGER, half=3.0, bevel=0.9, res=1, mat="metal")
    slab(b, GRIP_FRAME, half=FRAME_HALF + 1.0, bevel=1.5, res=1)
    slab(b, GRIP, half=GRIP_HALF, bevel=5.0, res=2, mat="plastic")
    slab(b, HEEL_CATCH, half=5.0, bevel=0.8, mat="metal")
    slab(b, FRAME_TAIL, half=FRAME_HALF, bevel=1.5, res=1)
    slab(b, SAFETY, half=1.4, bevel=0.5, mat="bolt", x0=FRAME_HALF + 1.6)
    slab(b, SLING_LOOP, [SLING_HOLE], half=1.5, bevel=0.5, mat="metal")
    # the foregrip's knuckle and its screw, the latch's screw, the stock catch's knob
    disc(b, PIVOT[0], PIVOT[1], 11.5, -FRAME_HALF, FRAME_HALF, seg=18, mat="steel")
    disc(b, PIVOT[0], PIVOT[1], 4.5, -FRAME_HALF - 1.2, FRAME_HALF + 1.2, seg=12)
    disc(b, 155.0, 82.0, 4.0, -FRAME_HALF - 0.8, FRAME_HALF + 0.8, seg=12)
    disc(b, KNOB[0], KNOB[1], KNOB[2], -RAIL_X - 3.0, RAIL_X + 3.0, seg=18, mat="metal")
    return b.to_object("PM63_BODY")


def arch(half, side, top, flat=0.0, n=8):
    """A slide section [(x, H)]: flat under, upright sides to `side`, an elliptical arch to `top`, its crown flat
    for `flat` each side of the middle."""
    right = [(half, SLIDE_BOTTOM), (half, side)]
    for i in range(1, n + 1):
        a = math.radians(90.0 * i / n)
        right.append((flat + (half - flat) * math.cos(a), side + (top - side) * math.sin(a)))
    return right + [(-x, h) for x, h in right[::-1] if x > 1e-6]


def build_slide():
    b = kit.Builder()
    # the spoon: a trough (two walls and a floor), open to the front and above
    slab(b, SPOON_FLOOR, half=8.5, bevel=3.0, res=2)
    for s in (1, -1):
        slab(b, SPOON, half=1.6, bevel=0.8, res=1, x0=s * 7.2)
    # the body: a flat chequered rib between round shoulders up to the port, a round back behind the rear sight
    # (sally_005 from above, fw_002); the side outline SLIDE is the left shoulder's
    for half, side, top, flat, la, lb in ((SLIDE_HALF, 119.0, 128.0, 5.5, 59.2, 209.0),
                                          (SLIDE_HALF, 119.5, 131.2, 0.0, 208.0, 323.5)):
        b.prism("y", [(x, h - H0) for x, h in arch(half, side, top, flat)], L0 - lb, L0 - la, mat="steel", bevel=0.8)
    slab(b, HUMP, half=3.5, bevel=1.5, res=1, x0=-7.5)
    lathe_y(b, BORE, [(66.0, 0.0), (66.0, R_GUIDE), (GUIDE_TIP + 0.8, R_GUIDE), (GUIDE_TIP, R_GUIDE - 0.8),
                      (GUIDE_TIP, 0.0)], seg=16, mat="metal")
    slab(b, FRONT_SIGHT, half=1.5, bevel=0.5, mat="metal")
    for s in (1, -1):
        slab(b, REAR_EAR, half=1.2, bevel=0.5, mat="metal", x0=s * 6.0)
    slab(b, REAR_LEAF, half=4.8, bevel=0.5, mat="metal")
    return b.to_object("PM63_SLIDE")


def build_foregrip(name, down):
    b = kit.Builder()
    o = swing(FOREGRIP, PIVOT, FORE_SWING) if down else FOREGRIP
    slab(b, o, half=FORE_HALF, bevel=3.0, res=2, mat="plastic")
    return b.to_object(name)


def pulled(points):
    """[(L, H)] of the stock pushed in -> pulled out: back along the frame, then hanging about the knob."""
    return swing([(L + STOCK_PULL, H) for L, H in points], KNOB[:2], DROOP)


def pushed(L, H):
    """The other way, for arrays: where a point of the pulled stock sits when it is pushed in."""
    c, s = math.cos(math.radians(-DROOP)), math.sin(math.radians(-DROOP))
    dL, dH = L - KNOB[0], H - KNOB[1]
    return KNOB[0] + dL * c + dH * s - STOCK_PULL, KNOB[1] - dL * s + dH * c


def build_stock(name, out):
    """Two flat rails, each ending in a serrated knuckle, a tube between the knuckles, the plate on it (fw_001)."""
    b = kit.Builder()
    T = pulled if out else (lambda pts: pts)
    for s in (1, -1):
        slab(b, T(RAIL), half=RAIL_HALF, bevel=0.5, mat="rail", x0=s * RAIL_X)
        slab(b, T(HINGE_BLOCK), half=2.2, bevel=0.6, mat="steel", x0=s * (RAIL_X - 0.7))
        if out:
            slab(b, T(FLANGE), half=0.8, bevel=0.3, mat="steel", x0=s * (RAIL_X - 0.6))
    c = T([HINGE])[0]
    disc(b, c[0], c[1], 4.0, -RAIL_X, RAIL_X, seg=12, mat="steel")
    slab(b, T(swing(PLATE, HINGE, PLATE_SWING) if out else PLATE), half=12.0, bevel=0.8, mat="steel")
    return b.to_object(name)


def build_magazine(rounds):
    """A straight box in its own frame: origin at the middle of its top, hanging straight down."""
    b = kit.Builder()
    d, n = MAG_DEPTH / 2, MAG_LEN[rounds]
    kit.slab(b, [(-d, 0.0), (d, 0.0), (d, -(n - 3.0)), (-d, -(n - 3.0))], (), MAG_HALF, 1.5, 1, "mag", 0.0)
    kit.slab(b, [(-d - 0.5, -(n - 3.0)), (d + 3.0, -(n - 3.0)), (d + 3.0, -n), (-d - 0.5, -n)], (), MAG_HALF + 1.0,
             0.8, 0, "mag", 0.0)                                   # the base plate, its lip to the front
    return b.to_object("9x18Magazine%d_PM63" % rounds)


BASE = {"steel": (44, 46, 52), "metal": (58, 60, 64), "rail": (74, 80, 90), "plastic": (24, 24, 26),
        "mag": (52, 54, 60), "bolt": (120, 120, 118)}


def common(maps, col, mat):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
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
    steel, metal, plastic = (mat == MATS.index(m) for m in ("steel", "metal", "plastic"))
    if kind == "slide":
        a, z, h0, h1 = SERRATIONS
        ser = steel & (np.abs(n[..., 0]) > 0.3) & (L > a) & (L < z) & (H > h0) & (H < h1)
        col[ser & (np.mod(L, 1.6) < 0.7)] *= 0.45
        col[ser & (np.mod(L, 1.6) > 1.1)] *= 1.35
        col[steel & side & (np.abs(H - 114.6) < 0.4) & (L > 76.0)] *= 0.6
        col[steel & side & (H < 114.6) & (L > 76.0)] *= 1.2
        col[steel & (L < 59.0) & (np.abs(x) < 5.6) & (H > 107.5)] *= 0.4                     # inside the spoon
        rib = steel & (n[..., 2] > 0.8) & (np.abs(x) < 5.5) & (L > 90.0) & (L < PORT[0])
        col[rib & ((np.mod(L + x, 1.4) < 0.5) | (np.mod(L - x, 1.4) < 0.5))] *= 0.6          # the rib's chequering
        col[steel & (n[..., 2] > 0.8) & (np.abs(x) < 3.5) & (L > 269.0) & (L < 307.0)] *= 0.45   # the slot in the back
        port = steel & (L > PORT[0]) & (L < PORT[1]) & (H > PORT[2]) & (x < PORT[3])
        col[port] = (14, 13, 12)                                                             # the ejection port
        col[port & (np.abs(H - 124.6) < 1.3) & (x < -8.0) & (L < 200.0)] = (70, 68, 64)      # the barrel's breech in it
        col[steel & (n[..., 1] > 0.6) & (L < 62.0) & (np.hypot(x, H - BARREL_H) < 4.5)] = 8  # the muzzle in the front face
        col[metal & (np.abs(n[..., 1]) > 0.6) & (np.abs(x) < 1.0) & (H > 134.2) & (L > 214.0) & (L < 231.0)] = 10
    elif kind == "body":
        a, z, h0, h1, pitch = GRIP_RIBS
        ribs = plastic & side & (L > a) & (L < z) & (H > h0) & (H < h1)
        col[ribs & (np.mod(H, pitch) < 1.5)] *= 0.4
        col[ribs & (np.mod(H, pitch) > 3.0)] *= 1.6
        col[plastic & side & (np.hypot(L - 259.7, H - 12.6) < 4.4)] *= 0.5                   # the grip's round plug
        for cL, cH, r in ((PIVOT[0], PIVOT[1], 4.5), (155.0, 82.0, 4.0)):
            d = np.hypot(L - cL, H - cH)
            col[metal & side & (d < r) & (np.abs((H - cH) + (L - cL) * 0.3) < 0.6)] = 12      # screw slots
            col[metal & side & (d < r)] *= 1.3
        d = np.hypot(L - KNOB[0], H - KNOB[1])
        col[metal & side & (d < KNOB[2])] *= 1.25
        col[metal & side & (np.abs(d - KNOB[2] + 1.2) < 0.5)] *= 0.5
        col[steel & (x > 0) & side & (np.hypot(L - 259.5, H - 96.5) < 1.6)] = (170, 30, 26)   # the safety's red dot (left)
        bolt_m = mat == MATS.index("bolt")
        col[bolt_m & side & (np.mod(L, 1.3) < 0.5)] *= 0.6                                    # the safety lever's ribs
        col[metal & (L < MUZZLE + 0.5) & (np.hypot(x, H - BARREL_H) < 4.5)] = 8               # the bore
    elif kind in ("stock", "stock_out"):
        rail = mat == MATS.index("rail")
        col[rail] *= (0.9 + 0.2 * kit.vnoise(p, 8.0, 7))[rail][..., None]
        Ls, Hs = pushed(L, H) if kind == "stock_out" else (L, H)
        knuckle = steel & side & (Ls > HINGE_BLOCK[0][0]) & (Hs > HINGE_BLOCK[0][1]) & (np.abs(x) > RAIL_X - 3.5)
        col[knuckle & (np.mod(Ls, 1.3) < 0.55)] *= 0.5                                        # the knuckles' serrations
        col[knuckle & (np.hypot(Ls - HINGE[0], Hs - HINGE[1]) < 1.8)] = 14                    # the hinge pin
    elif kind == "mag":
        z, y = p[..., 2], p[..., 1]
        low = z[maps["cover"]].min()
        groove = side & (z < -96.0) & (z > low + 8.0)
        col[groove & ((np.abs(y - 4.4) < 0.9) | (np.abs(y + 3.6) < 0.9))] *= 0.5              # the 25's two long grooves
    elif kind == "fore":
        col[plastic & side & (np.abs(n[..., 0]) > 0.9)] *= 1.15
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
    return {"offset": [round(x * K, 4) + 0.0, round((L0 - L) * K, 4) + 0.0, round((H - H0) * K, 4) + 0.0]}


def points(bounds):
    pts = {
        "muzzle": dict(gp(MUZZLE, BARREL_H), rotate=[-90.0, 0.0, -180.0]),
        "magazine": dict(gp(*MAG_TOP), rotate=ZERO),
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
    }
    # held like a pistol: everything turned with the gun; the magazine gets TURN; GoM's MP5K floor pose
    pts = {k: kit.turned(v) for k, v in pts.items()}
    pts["magazine"]["rotate"] = list(kit.TURN)
    pts["world"] = {"offset": [round(-0.025 * K / K_OLD, 4), 0.0, 0.0], "rotate": ZERO}
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle; held like a pistol, so modelled upside down as GoM's "
                 "MP5K / MAC-10 and our Skorpion and Kiparis: +Z the gun's BOTTOM, +X its RIGHT; origin = the hollow "
                 "under the frame's tail (photo L %.0f, H %.0f)" % (L0, H0),
        "muzzle": "the barrel's mouth in the slide's front face, %.1f mm behind the spoon's tip" % MUZZLE,
        "magazine": "9x18Magazine15 / 25_PM63 hang straight down from here (their tops)",
        "bolt_fired": "PM63_SLIDE (the whole slide with its sights and spoon) back %.0f mm real" % BOLT_TRAVEL,
        "stocks": "PM63_STOCK_FOLDED / _DEPLOYED are drawn in place (no point): the rails along the frame with the "
                  "plate under it, or %.0f mm back, hanging %.1f degrees about the knob, the plate down" % (STOCK_PULL, DROOP),
        "toggle": "PM63_FOLDED / PM63_DEPLOYED = the stock and foregrip of each state joined: the nodes the game draws",
        "foregrips": "PM63_FOREGRIP_FOLDED / _DEPLOYED are drawn in place (no point): lying back under the frame, "
                     "or swung %.1f degrees down about its pivot" % FORE_SWING,
    }
    pts["_extras"] = {"handgun_hold": True, "photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K,
                      "photo": {"file": "references/pm63/grids/sally_004_level.jpg", "x0": 122.0, "y0": 728.0,
                                "px_per_mm": 7.096},
                      # more level photos in the same frame (scripts/photo_level.py): size, x0, y0, px a mm, muzzle to the
                      # right, and what the gun shows: stock out, foregrip down, magazine, slide back
                      "photos": {"a0": ["a0_level.jpg", 2560, 1244, 314.7, 358.0, 3.5922, False, True, True, 15, False],
                                 "a1": ["a1_level.jpg", 2560, 1244, 2372.3, 340.6, 3.6518, True, True, True, 15, False],
                                 "e10": ["e10_level.jpg", 1975, 765, -48.3, 179.0, 3.3085, False, True, True, 25, True],
                                 "w3": ["w3_level.jpg", 1417, 1417, 1440.7, 395.9, 4.1854, True, False, False, 25, False]}}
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
    os.makedirs(TEX_DIR, exist_ok=True)
    body, slide = build_body(), build_slide()
    stock_in, stock_out = build_stock("PM63_STOCK_FOLDED", False), build_stock("PM63_STOCK_DEPLOYED", True)
    fore_up, fore_down = build_foregrip("PM63_FOREGRIP_FOLDED", False), build_foregrip("PM63_FOREGRIP_DEPLOYED", True)
    gun = [body, slide, stock_in, stock_out, fore_up, fore_down]
    mags = [build_magazine(r) for r in MAG_LEN]
    kit.unwrap(gun, 0.004)
    kit.unwrap(mags, 0.012)
    texture(gun, [[body, slide, stock_in, fore_up], [body, slide], [body, stock_in], [stock_out], [body, fore_up],
                  [body, fore_down]], ["body", "slide", "stock", "stock_out", "fore", "fore"], 512,
            os.path.join(TEX_DIR, "PM63.png"))
    texture(mags, [[m] for m in mags], ["mag", "mag"], 128, os.path.join(TEX_DIR, "9x18Magazine15_PM63.png"))
    for o in gun:                                      # held like a pistol: turned 180 degrees about the bore
        o.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))
    # one toggle in game (Gunworks' FoldingStock moves one part): the stock in with the foregrip up, or both out
    def joined(name, parts):
        import bmesh
        bm = bmesh.new()
        for o in parts:
            bm.from_mesh(o.data)
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        for m in parts[0].data.materials:
            me.materials.append(m)
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        return ob
    gun += [joined("PM63_FOLDED", [stock_in, fore_up]), joined("PM63_DEPLOYED", [stock_out, fore_down])]
    bounds = {o.name: kit.bounds_of(o) for o in gun + mags}
    pts = points(bounds)
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export(gun, FBX_GUN)
    kit.export(mags, FBX_MAGS)
    for name, bd in bounds.items():
        print("%-26s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
