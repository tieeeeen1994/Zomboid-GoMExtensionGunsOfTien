"""AN-94 model and texture for GoM Extension: Guns of Tien's Post-93 add-on (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_an94.py

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_AN94.fbx   AN94_BODY, AN94_BOLT (the charging handle), AN94_STOCK
    M/textures/weapons/GunsOfTienPost93/AN94.png            512
    scripts/post93/an94_points.json                         attachment points (game space)

Nikonov's AN-94 "Abakan" (adopted 1997, so Post-93; user, 2026-12-04: "Can we do 1 gun an-94 only? ... Do 10 passes
for this so i can see if you're doing it correctly. Be sure to collect a lot of angles for accuracy! Assume only as
last resort."). 5.45x39mm on GoM's AK-74 magazines, which it takes canted to the right (Wikipedia: "canted several
degrees to the right of center"); the two-chamber muzzle brake, the barrel over the lower tube with the bayonet
bracket, the ribbed polymer handguard, the rotary rear sight drum, the AK-74M-pattern stock folding to the right.

Measured on Commons' "AN-94 Abakan (3)" (references/an94/raw/c_002.jpg: a production gun's RIGHT side, muzzle on
the right, 1920 px, from slightly above): 2.012 px a mm from 943 mm muzzle to butt, muzzle tip column 1911, bore
row 557; frame (L, H) mm with L back from the brake's tip and the bore at H 100, read off 5 mm grid crops
(`py -I scripts/photo_grid.py references/an94/raw/c_002.jpg 1911 557 2.012 L_FROM L_TO H_FROM H_TO 3.2 OUT --flip`).
Checked against Modern Firearms' studio right side (mf_001) and the left-side controls close-up (mf_002), the
close-ups of the 2014 Tank Biathlon gun (c_010-c_021; a test gun with another stock and a scope bracket: only its
receiver, front end and controls are used) and Izhmash's catalogue drawing (c_006).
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_AN94.fbx")
POINTS_JSON = os.path.join(HERE, "an94_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "poly", "dark", "grip", "bright"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 692.0, 62.0                 # the grip's rear-top (the SCAR's and RPD's origin rule)
STOCK_PIVOT = (712.0, 78.0)          # the hinge's pin on the receiver's right
HINGE_X = -21.0
BOLT_TRAVEL = 90.0
# the magazine: GoM's 545x39Magazine30 (origin at its feed lips); MAG_CANT turns it about the bore's direction
# (+ = foot to the right). Fitted 2026-12-04: GoM's magazine rendered over c_002's dark pixels below the well (IoU
# 0.81) at lips (546, 103), pitched 2 degrees nose-down. The real gun's cant has no figure in any source and photos
# could not settle it (camera fits gave 18 and 12); 15 and 10 both looked ridiculous to the user, who picked 0 from
# front views at 0-10 (2026-12-04): the magazine hangs straight
MAG_LIPS = (546.0, 103.0)
MAG_PITCH = 2.0
MAG_CANT = 0.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)]."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def rod(b, a, c, r, seg=10, mat="steel", over=0.0):
    a, c = Vector(a), Vector(c)
    d = c - a
    n = d.length
    u = d / n
    rot = Vector((0, 1, 0)).rotation_difference(u).to_matrix().to_4x4()
    xf = Matrix.Translation(a) @ rot
    b.lathe("y", (0, 0, 0), [(-over, 0.0), (-over, r), (n + over, r), (n + over, 0.0)], seg=seg, mat=mat, xf=xf)


def disc_x(b, L, H, r, x0, x1, seg=24, mat="steel"):
    """A cylinder across the gun (axis along x) from x0 to x1."""
    b.lathe("x", G(L, H), [(x0, 0.0), (x0, r), (x1, r), (x1, 0.0)], seg=seg, mat=mat)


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


# ---------------------------------------------------------------------------------------------- the profiles
# the receiver: front at the handguard (L 430), the rear sight's housing L 575-640, the rear sloping down to the
# hinge; its bottom H 66 ahead of the well, the well L 512-578 at H 80, the trigger housing to H 62
# remodel pass 5 (12 px a mm crop of c_002, L 395-520): the housing ahead of the well comes down to H 60
RECEIVER = [(430.0, 60.0), (430.0, 124.5), (575.0, 124.5), (575.0, 129.5), (640.0, 129.5), (648.0, 123.0),
            (659.0, 118.5), (665.0, 113.0), (690.0, 106.0), (703.0, 103.0), (703.0, 62.0), (640.0, 62.0),
            (640.0, 79.5), (578.0, 79.5), (578.0, 82.0), (512.0, 82.0), (512.0, 80.0), (505.0, 60.0)]
# remodel pass 2: the guard's window top is H 57.5 (c_002's dark pixels, L 600-630)
TRIGGER_HOUSING = [(578.0, 80.0), (641.0, 80.0), (641.0, 57.5), (578.0, 57.5)]
GRIP = [(640.0, 62.0), (645.0, 50.0), (653.0, 30.0), (661.0, 0.0), (665.0, -25.0), (668.0, -30.0), (678.0, -31.5),
        (700.0, -31.5), (709.0, -29.0), (711.0, -20.0), (706.0, 0.0), (702.0, 30.0), (696.0, 55.0), (692.0, 62.0)]
# remodel pass 2, column by column off c_002: the bottom bar H 33.5-38.5, the front upright at L 593, the rear 638
GUARD_LINE = [(593.0, 58.5), (593.0, 41.0), (596.0, 37.0), (602.0, 36.0), (632.0, 36.0), (636.5, 37.5),
              (638.5, 41.5), (638.5, 58.5)]
GUARD_THICK, GUARD_HALF = 4.0, 5.0
# remodel pass 2: traced off c_002 (scripts/trace_part.py, dark < 80): the blade leans forward, tip at L 619 / H 43
TRIGGER = [(626.0, 59.0), (632.5, 59.0), (631.8, 57.5), (630.2, 55.3), (628.9, 52.9), (627.3, 50.5), (625.5, 48.0),
           (623.7, 45.7), (621.5, 43.8), (619.8, 42.9), (618.7, 43.3), (618.5, 44.2), (619.4, 46.0), (621.4, 48.2),
           (623.1, 50.5), (624.6, 53.1), (625.9, 55.7), (626.2, 57.5)]
# the user, 2026-12-04, with a crop of references/an94/search/an_94_stock_folded/10.jpg (kept as
# references/an94/user_trigger_2026-12-04.jpg): "Look at this trigger. Make it like this" (an 18 degree tilt of the
# trace above came first: "Make it more vertical"). Its blade, traced on that crop (x, y px): broad at the top, the front
# edge near vertical then sweeping forward, the rear edge slanting, the tip low and forward. One scale both ways off the
# window's depth (the housing y 280 = H 57.5, the guard's bar y 366 = H 38: 0.2267 mm a px), the top's middle (x 346.5)
# where the trace's was (L 630): that photo is shot from the front left, so it shortens lengths along the gun (its
# window is 1.3 times as long as deep, c_002's square-on one 2.1), and fitting the trace to our window's length squashed
# it back into the old slant; the top runs on into the housing (H 59)
TRIGGER_PHOTO = [(335.0, 273.4), (335.0, 280.0), (341.0, 300.0), (348.0, 320.0), (358.0, 340.0), (367.0, 354.0),
                 (370.4, 357.6), (373.0, 356.8), (373.6, 354.0), (366.0, 340.0), (360.0, 320.0), (357.0, 300.0),
                 (358.0, 280.0), (358.0, 273.4)]
TRIGGER = [(630.0 - (x - 346.5) * 0.2267, 57.5 - (y - 280.0) * 0.2267) for x, y in TRIGGER_PHOTO]
# remodel pass 7 (trig crop): the catch hangs just ahead of the guard's front upright, its toe curled forward
MAG_CATCH = [(585.0, 80.0), (592.0, 80.0), (592.0, 45.0), (590.5, 40.0), (587.0, 37.5), (584.0, 38.5), (583.5, 41.0),
             (585.0, 45.0)]
HINGE_BLOCK = [(703.0, 100.0), (716.0, 103.0), (722.0, 100.0), (722.0, 56.0), (712.0, 52.0), (703.0, 55.0)]
# remodel pass 11 (user: "The stock looks bad"): re-traced column by column off c_002 (the stock's dark pixels
# against the floor, every 6 mm, and a 14 px a mm grid crop of the butt): pass 1's bottom line hung up to 7 mm low
# round the wrist (it is a slimmer stock) and too high at the butt, whose toe drops to H -5.5 and reaches L 942; the
# butt's rubber pad is a 5 mm band behind a cut parallel to the butt (STOCK_CUT)
STOCK_TOP = [(722.0, 94.5), (740.0, 91.8), (760.0, 90.0), (780.0, 89.2), (840.0, 88.7), (915.0, 88.4)]
STOCK_PAD = [(918.8, 88.3), (920.5, 88.0), (923.5, 86.2), (925.0, 83.0), (931.0, 60.0), (935.5, 30.0), (938.5, 15.0),
             (941.0, 8.0), (942.0, 3.5), (941.0, 0.0), (938.3, -3.4)]
STOCK_BOTTOM = [(934.0, -5.5), (925.0, -5.6), (915.0, -4.0), (908.0, -1.9), (896.0, 2.1), (884.0, 6.1),
                (872.0, 10.5), (860.0, 14.5), (848.0, 18.5), (836.0, 22.5), (824.0, 26.4), (812.0, 30.4),
                (800.0, 34.4), (788.0, 38.9), (776.0, 42.3), (764.0, 44.8), (752.0, 46.8), (740.0, 47.8),
                (728.0, 48.5), (722.0, 49.0)]
STOCK = STOCK_TOP + STOCK_PAD + STOCK_BOTTOM
# the handguard: the ribbed upper half over the barrel, the bulky lower half round the lower tube
HG_UPPER = [(263.0, 103.0), (263.0, 121.0), (264.5, 125.5), (268.0, 128.0), (271.0, 128.5), (430.0, 128.5),
            (430.0, 103.0)]
# remodel pass 5: the rear foot (L 435-451, down to H 46) and the top's rear corner cut back to H 93 (L 414-447),
# where the receiver's side shows above it
HG_LOWER = [(263.0, 104.0), (263.0, 78.0), (264.5, 73.0), (268.0, 70.5), (271.0, 70.0), (340.0, 70.0), (345.0, 66.0), (370.0, 61.5),
            (400.0, 52.0), (430.0, 49.7), (436.0, 47.0), (449.0, 46.0), (451.0, 49.0), (451.0, 62.0), (448.0, 80.0),
            (447.0, 93.0), (422.0, 93.0), (414.0, 103.0), (410.0, 104.0)]
# the front: the sight block, the brake's rear block and its two cross-wise chambers, the bayonet bracket
# remodel pass 2, off a 14 px a mm crop of c_002 (tmp g_sight): the base on the barrel L 114-134, the tower L 111.5-126.5
# up to the hood ring (centre L 120.5 / H 134, its sight hole low and forward), the post's drum at L 111.6 / H 118.5
SIGHT_BLOCK = [(114.0, 88.0), (114.0, 107.5), (134.0, 107.5), (134.0, 88.0)]
# remodel pass 1: the ear is a ring (L 118-132, top H 143) on a neck, the post's round drum below it
SIGHT_NECK = [(111.5, 107.0), (111.5, 127.0), (126.5, 127.0), (126.5, 107.0)]
D_BOSS = [(108.0, 101.0), (108.0, 112.0), (103.0, 112.0), (100.0, 110.5), (98.3, 106.5), (100.0, 102.5), (103.0, 101.0)]
BRAKE_BLOCK = [(66.0, 89.0), (66.0, 113.0), (114.0, 113.0), (114.0, 89.0)]
MUZZLE_LUG = [(0.0, 96.0), (0.0, 104.5), (13.0, 104.5), (13.0, 96.0)]
CHAMBERS = (28.0, 55.5)        # remodel pass 2: the chambers' tops peak at L 26-30 and 54-56 (H 117.2 / 117.7)
BAYONET = [(128.0, 72.0), (128.0, 88.0), (183.0, 88.0), (183.0, 72.0), (178.0, 72.0), (168.0, 62.0), (158.0, 61.0),
           (148.0, 70.0), (138.0, 72.0)]
# remodel pass 3, the left side off c_003 (grid crop g_left; that photo is from above, so only its L is used): the
# selector bar from its cam disc (L 592) to a knurled tab rising at its rear (L 655-663), the marks over it, a button
# at L 667, the hinge pin's stud at L 686; the optics rail in a long recess up the receiver (L 520-640, tapered front)
SELECTOR_BAR = [(592.0, 77.0), (592.0, 81.0), (655.0, 81.0), (657.0, 86.0), (663.0, 86.0), (663.0, 77.0)]
RAIL_RECESS = [(516.0, 108.0), (528.0, 114.5), (641.0, 114.5), (643.0, 112.0), (643.0, 104.0), (528.0, 104.0)]
RAIL = [(524.0, 109.0), (532.0, 112.5), (637.0, 112.5), (637.0, 106.0), (532.0, 106.0)]
# the optic mount (GoM's AK side mount drawn as the real gun's, as on the PKM): clamped along the whole rail, its seat
# over the receiver's rear on the bore's line, as on references/an94/search/an_94_stock_folded/10.jpg (a 1P29-type
# sight, the mount's clamp L 551-645, the sight's eyecup back over the hinge); the bridge clears the rear sight's drum
# (top H 138)
MOUNT_L = (552.0, 636.0)
SCOPE_H = 152.0
# the mount and every optic on it 28 mm forward (user, 2026-12-10: "can we move the AN-94 sight positions a little bit
# forward?"): the clamp slides to the front end of its rail (the rail is L 524-637, the clamp then L 524-608). The
# mesh stays where it was built; the `rail_up` point it is drawn at and the `scope` point move. The seat's middle is
# then 126 mm ahead of the origin (it was 98; GoM's own AK-74 has it at about 150)
MOUNT_SHIFT = 28.0


def brake_outline(sh=0.0):
    """The brake's side outline: the two chambers (r 15.3) joined by the waist and the core, L 8 to 73, `sh` mm
    inside."""
    r = 15.3 - sh
    def top(L):
        h = 110.5 - sh
        for c in CHAMBERS:
            if abs(L - c) < r:
                h = max(h, 102.0 + math.sqrt(r * r - (L - c) ** 2))
        return h
    def bot(L):
        h = 91.0 + sh
        for c in CHAMBERS:
            if abs(L - c) < r:
                h = min(h, 102.0 - math.sqrt(r * r - (L - c) ** 2))
        return h
    Ls = list(np.linspace(CHAMBERS[0] - r, CHAMBERS[1] + r, 40))
    # pass 10: the rear end at L 73, behind the arcs' last point (L 70.8); ending at L 70 folded the outline back on
    # itself, which grew the silhouette by the bevel (3 mm), left spikes at the neck and turned the shell inside out
    # (the left faces' keyhole ports showed on the right)
    pts = [(8.0 + sh, 92.0 + sh), (8.0 + sh, 109.5 - sh)] + [(L, top(L)) for L in Ls] + [(73.0, 110.5 - sh),
                                                                                        (73.0, 91.0 + sh)]
    pts += [(L, bot(L)) for L in Ls[::-1]]
    return pts


def lower_bottom(L):
    """The lower handguard's bottom line at L."""
    pts = HG_LOWER[1:13]                                 # the bottom line, front to the foot
    return float(np.interp(L, [q[0] for q in pts], [q[1] for q in pts]))


def build_body():
    b = kit.Builder()
    # barrel: thick from the receiver to L 185, thinner forward into the sight block
    lathe_y(b, BORE, [(440.0, 0.0), (440.0, 7.0), (186.0, 7.0), (186.0, 5.2), (106.0, 5.2), (106.0, 0.0)], seg=18)
    # the muzzle brake: its rear block, the core, the two chambers across the gun, the lug at its tip
    # remodel pass 4 (c_021, the brake from above left; c_001): one flat figure-8 body with rounded edges, the two
    # chambers' outlines joined by a waist (top H 112.7 at L 42), on a round neck back to the sight block
    lathe_y(b, 101.0, [(62.0, 0.0), (62.0, 11.6), (112.0, 11.6), (114.0, 10.5), (114.0, 0.0)], seg=24)
    slab(b, brake_outline(), half=11.5, bevel=3.0, res=2)
    lathe_y(b, BORE + 0.5, [(4.0, 0.0), (4.0, 8.0), (14.0, 9.5), (14.0, 0.0)], seg=20)
    for cL in ():
        # remodel pass 3: the chambers' rims rounded (c_001, the production gun from the front left)
        b.lathe("x", G(cL, 102.0), [(-12.0, 0.0), (-12.0, 12.8), (-11.3, 14.5), (-9.6, 15.3), (9.6, 15.3),
                                     (11.3, 14.5), (12.0, 12.8), (12.0, 0.0)], seg=32)
        disc_x(b, cL, 102.0, 10.0, -12.6, 12.6, seg=24)           # the face's inner disc, each side
    slab(b, MUZZLE_LUG, half=3.0, bevel=0.8, res=1)
    # the front sight: block on the barrel, the ear with its hole at the top
    slab(b, SIGHT_BLOCK, half=10.0, bevel=1.5, res=1)
    # the base's stepped side plate (c_021): a thinner upper half over the barrel
    slab(b, [(116.0, 100.0), (116.0, 112.0), (132.0, 112.0), (132.0, 100.0)], half=7.5, bevel=1.0, res=1)
    slab(b, SIGHT_NECK, half=3.4, bevel=0.8, res=1)
    ring = [(120.5 + 7.8 * math.cos(a), 134.0 + 7.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28,
                                                                                         endpoint=False)]
    hole = [(118.0 + 2.6 * math.cos(a), 130.0 + 2.2 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16,
                                                                                         endpoint=False)]
    slab(b, ring, holes=[hole], half=3.4, bevel=0.7, res=1)
    disc_x(b, 111.6, 118.5, 7.0, -5.0, 5.0, seg=24)                  # the post's drum
    for sx in (1, -1):
        slab(b, D_BOSS, half=1.0, bevel=0.4, res=1, x0=sx * 10.6)
    # the handguard's front cap: a steel collar round the barrel and the lower tube (L 257-264)
    slab(b, [(257.0, 69.0), (257.0, 108.0), (264.0, 108.0), (264.0, 69.0)], half=9.5, bevel=1.5, res=1,
         mat="metal")
    # the lower tube and its bayonet bracket
    lathe_y(b, 77.0, [(448.0, 0.0), (448.0, 7.0), (133.0, 7.0), (133.0, 0.0)], seg=18, mat="bright")
    # remodel pass 8 (c_021 from above left): the bracket is a plate about as wide as the tube, a raised rim round a
    # recessed panel on its lug
    slab(b, BAYONET, half=7.0, bevel=1.0, res=1)
    # the sight base's sleeve on the barrel behind it (14 px a mm crop: L 134-150, H 92.5-107.5)
    lathe_y(b, BORE, [(150.0, 0.0), (150.0, 7.5), (133.0, 7.5), (133.0, 0.0)], seg=20)
    # the handguard
    slab(b, HG_UPPER, half=18.5, bevel=6.0, res=3, mat="poly")
    for i in range(24):
        L = 270.0 + i * 4.8
        slab(b, [(L, 114.0), (L, 129.5), (L + 2.6, 129.5), (L + 2.6, 114.0)], half=19.6, bevel=1.4, res=2,
             mat="poly")
    slab(b, HG_LOWER, half=23.0, bevel=8.0, res=3, mat="poly")
    # remodel pass 1: the lower half's ribs stand proud between deep grooves (c_002), every 10.4 mm, L 280-445
    for i in range(16):
        L = 281.0 + i * 10.4
        lo = lower_bottom(L + 1.3) + 1.0
        hi = 103.0 if L < 412.0 else 92.0
        slab(b, [(L, lo), (L, hi), (L + 2.6, hi), (L + 2.6, lo)], half=23.8, bevel=2.0, res=2, mat="poly")
    # the handguard's latch clip and retainer on the right
    slab(b, [(358.0, 106.0), (358.0, 118.0), (366.0, 118.0), (366.0, 106.0)], half=1.0, bevel=0.3, res=1,
         mat="metal", x0=-21.6)
    slab(b, [(402.0, 115.0), (402.0, 123.0), (411.0, 123.0), (411.0, 115.0)], half=1.2, bevel=0.3, res=1,
         mat="metal", x0=-20.8)
    # the receiver, its trigger housing, the rear sight
    slab(b, RECEIVER, half=19.0, bevel=3.5, res=3)
    slab(b, TRIGGER_HOUSING, half=12.0, bevel=1.0, res=1)
    b.lathe("z", G(612.0, 129.0), [(0.0, 0.0), (0.0, 9.0), (9.5, 9.0), (10.0, 7.5), (10.0, 0.0)], seg=20,
            mat="metal")
    b.lathe("z", G(612.0, 129.0), [(9.0, 0.0), (9.0, 4.0), (12.0, 4.0), (12.0, 0.0)], seg=14, mat="metal")
    # remodel pass 1: the drum's guards rise outward from the housing, a shallow U round it
    for ear in ([(583.0, 129.0), (589.0, 136.0), (596.0, 136.0), (598.0, 129.0)],
                [(627.0, 129.0), (630.0, 136.0), (637.0, 136.0), (643.0, 129.0)]):
        for sx in (1, -1):
            slab(b, ear, half=1.6, bevel=0.5, res=1, x0=sx * 11.0)
    # the right side: the raised plate over the trigger group and the receiver's lower ledge
    slab(b, [(580.0, 114.0), (580.0, 121.0), (646.0, 121.0), (646.0, 114.0)], half=0.8, bevel=0.3, res=1,
         x0=-19.4)
    slab(b, [(448.0, 79.0), (448.0, 82.5), (640.0, 82.5), (640.0, 79.0)], half=0.8, bevel=0.3, res=1, x0=-19.4)
    # grip, guard, trigger, magazine catch, the stock's hinge block
    slab(b, GRIP, half=15.5, bevel=5.0, res=3, mat="grip")
    outer, inner = band(GUARD_LINE, GUARD_THICK)
    b.strip(outer, inner, -GUARD_HALF, GUARD_HALF, mat="metal")
    slab(b, TRIGGER, half=3.0, bevel=0.8, res=2, mat="metal")
    slab(b, MAG_CATCH, half=5.0, bevel=1.0, res=1, mat="metal")
    b.lathe("x", G(579.0, 82.0), [(-18.5, 0.0), (-18.5, 3.0), (-21.0, 3.0), (-21.0, 0.0)], seg=12, mat="bright")
    slab(b, HINGE_BLOCK, half=20.0, bevel=1.5, res=1)
    # the selector bar along the left of the receiver's lower edge, its cam disc in front
    slab(b, SELECTOR_BAR, half=1.0, bevel=0.3, res=1, mat="metal", x0=19.9)
    b.lathe("x", G(592.0, 77.0), [(18.5, 0.0), (18.5, 6.5), (21.6, 6.5), (21.6, 0.0)], seg=18, mat="metal")
    b.lathe("x", G(667.0, 83.0), [(18.0, 0.0), (18.0, 4.0), (20.6, 4.0), (20.6, 0.0)], seg=14, mat="metal")
    slab(b, [(681.0, 77.0), (681.0, 81.5), (691.0, 81.5), (691.0, 77.0)], half=1.0, bevel=0.8, res=1, mat="metal",
         x0=20.0)
    # the optics rail: a dark recess with the dovetail plate in it and its two latch blocks
    slab(b, RAIL_RECESS, half=0.6, bevel=0.2, res=1, mat="dark", x0=18.7)
    slab(b, RAIL, half=1.0, bevel=0.4, res=1, x0=19.5)
    for La, Lb in ((541.0, 556.0), (615.0, 635.0)):
        slab(b, [(La, 107.0), (La, 111.0), (Lb, 111.0), (Lb, 107.0)], half=0.7, bevel=0.3, res=1, mat="metal",
             x0=20.6)
    return b.to_object("AN94_BODY")


def build_mount():
    """GoM's AK_Mount item drawn as the AN-94's mount, in the gun's space (point `rail_up` at the origin): the clamp on
    the left rail with its lever swung back, the upright beside the receiver, the bridge across the cover and the
    seat (point `scope`) where GoM's optics stand."""
    b = kit.Builder()
    L0m, L1m = MOUNT_L
    slab(b, [(L0m, 101.0), (L0m, 127.0), (L1m, 127.0), (L1m, 101.0)], half=4.0, bevel=1.0, res=1, x0=24.5)
    slab(b, [(L0m + 6.0, 125.0), (L0m + 6.0, SCOPE_H - 8.0), (L1m - 6.0, SCOPE_H - 8.0), (L1m - 6.0, 125.0)],
         half=3.0, bevel=0.8, res=1, x0=24.5)
    slab(b, [(L0m, SCOPE_H - 11.0), (L0m, SCOPE_H - 3.0), (L1m, SCOPE_H - 3.0), (L1m, SCOPE_H - 11.0)], half=20.0,
         bevel=1.0, res=1, x0=8.0)
    slab(b, [(L0m + 2.0, SCOPE_H - 3.0), (L0m + 2.0, SCOPE_H), (L1m - 2.0, SCOPE_H), (L1m - 2.0, SCOPE_H - 3.0)],
         half=9.0, bevel=0.5, res=1, x0=0.0)
    b.lathe("x", G((L0m + L1m) / 2.0, 114.0), [(28.5, 0.0), (28.5, 5.0), (32.5, 5.0), (32.5, 0.0)], seg=12,
            mat="dark")                                                  # the lever's boss
    slab(b, [((L0m + L1m) / 2.0, 109.0), ((L0m + L1m) / 2.0, 119.0), (L1m + 22.0, 116.5), (L1m + 22.0, 111.5)],
         half=1.5, bevel=0.4, res=1, mat="dark", x0=34.0)               # the lever, swung back
    return b.to_object("AN94_MOUNT")


def lathe_along(b, a, d, profile, seg=16, mat="metal"):
    """Revolved about the line from point `a` along direction `d`: profile [(t mm along it, radius)]."""
    u = Vector(d).normalized()
    rot = Vector((0, 1, 0)).rotation_difference(u).to_matrix().to_4x4()
    b.lathe("y", (0, 0, 0), profile, seg=seg, mat=mat, xf=Matrix.Translation(Vector(a)) @ rot)


# remodel pass 11 (user, 2026-12-04: "The charging handle looks bad"): the production guns show a flat arm rising out
# of the slot at the receiver's top right with a round knob on its top pointing straight out to the right. c_002 (the
# right side, 28 px a mm): the arm's foot L 430-439 at H 117-123, a bright bent strip rising to the knob, whose end
# face is the dark oval at L 432-439 / H 131-138 (seen end on, so the knob points at the camera); c_001 and c_004
# (from the front right and above) show the knob as a cylinder about twice as long as it is thick running down-left,
# which from there is the gun's outward direction (forward would run right, up would run up); c_022 (the right side)
# shows the stubby arm with the knob's round end on top. The 2014 test gun's handle (c_014, c_016: a knob lying back
# along the receiver) is another design and is not used.
CH_KNOB = (435.5, 134.0)
CH_DIR = (-0.99, 0.12, 0.0)            # (x, back along L, up): straight out, a touch back (c_004)


def build_bolt():
    """The charging handle at rest on the receiver's front right: a flat arm out of the slot, a round knob on its
    top pointing out to the right."""
    b = kit.Builder()
    slab(b, [(431.0, 116.5), (439.5, 116.5), (439.5, 124.0), (438.8, 130.0), (438.6, 135.5), (432.4, 135.5),
             (432.8, 130.5), (434.2, 126.0), (431.0, 122.5)], half=1.4, bevel=0.5, res=1, mat="metal", x0=-20.4)
    dx, dL, dH = CH_DIR
    lathe_along(b, G(CH_KNOB[0], CH_KNOB[1], -20.6), Vector((dx, -dL, dH)),
                [(0.0, 0.0), (0.0, 3.0), (1.0, 3.4), (13.0, 3.4), (14.2, 3.2), (15.0, 2.6), (15.5, 1.4),
                 (15.6, 0.0)], seg=16)            # c_004: about 2.5 times as long as it is thick
    return b.to_object("AN94_BOLT")


def stock_half(L):
    """The stock's half width at L: 20 at the butt, 16.5 at the hinge (pass 11, an estimate)."""
    return 16.5 + 3.5 * min(max((L - 722.0) / 200.0, 0.0), 1.0)


def build_stock():
    """The stock out, origin at its hinge pin: `stock_folded` turns it a half turn onto the receiver's right side."""
    b = kit.Builder()
    # remodel pass 11 (user: "The stock looks bad"): a separate rubber butt pad 5 mm deep (c_028, c_002: a band at
    # the butt end with its own rounded edges), the body ending at a cut parallel to the butt; the stock tapers from
    # the butt to the wrist (half width 20 at the butt, 16.5 at the hinge: an estimate, no top or rear view of the
    # production stock was found, the only top view (c_017) is the test gun's other stock); the sling slot's dark
    # recess at the top rear (c_028 right side, c_002: L 901-917, H 81-86); area-weighted normals (main) so the flat
    # sides stop shading as light and dark wedges off the rounded edges
    body = STOCK_TOP + [STOCK_PAD[0], STOCK_PAD[-1]] + STOCK_BOTTOM
    pad = STOCK_PAD
    verts = slab(b, body, half=20.0, bevel=6.0, res=3, mat="poly")
    verts += slab(b, pad, half=20.0, bevel=2.5, res=2, mat="grip")
    for v in verts:
        v.co.x *= stock_half(L0 - v.co.y) / 20.0
    slab(b, [(901.0, 81.0), (902.5, 86.0), (916.5, 86.0), (917.0, 81.0)], half=0.5, bevel=0.2, res=0, mat="dark",
         x0=-stock_half(908.0) + 0.1)
    # remodel pass 6 (c_002's rear crop): the latch knob on the right behind the hinge, the sling loop hanging
    # under the stock's front, its wire running into the stock
    slab(b, [(725.0, 79.0), (725.0, 87.5), (734.0, 87.5), (734.0, 79.0)], half=3.0, bevel=1.2, res=1, mat="metal",
         x0=-stock_half(729.0) - 0.5)
    # remodel pass 9 (c_003, the left side): the stock's release lever on the left of its top front, a round knob on
    # a short arm pointing back
    w = stock_half(735.0)
    slab(b, [(726.0, 86.0), (726.0, 93.0), (744.0, 91.0), (744.0, 87.0)], half=1.2, bevel=0.4, res=1, mat="metal",
         x0=w + 0.8)
    b.lathe("x", G(744.0, 89.0), [(w - 1.0, 0.0), (w - 1.0, 4.2), (w + 3.5, 4.2), (w + 3.5, 0.0)], seg=14,
            mat="metal")
    loop = [(728.0 + 6.0 * math.cos(a), 44.0 + 6.0 * math.sin(a)) for a in np.linspace(0.0, 2 * math.pi, 13)]
    for p0, p1 in zip(loop, loop[1:]):
        if p0[1] < 49.0 or p1[1] < 49.0:
            rod(b, G(p0[0], p0[1], -8.0), G(p1[0], p1[1], -8.0), 1.0, seg=6, mat="metal", over=0.4)
    ob = b.to_object("AN94_STOCK")
    py, pz = P(*STOCK_PIVOT)
    ob.data.transform(Matrix.Translation(Vector((-HINGE_X * K, -py * K, pz * K))))
    return ob


# remodel pass 7: the production gun's lower tube is bright steel (c_002, mf_001), the rest black paint and polymer
# remodel pass 10: a step lighter (charcoal, the A-91M's lesson: black reads as a silhouette), polymer a touch warmer
BASE = {"steel": (67, 68, 71), "metal": (80, 81, 84), "poly": (60, 59, 58), "dark": (24, 24, 25),
        "grip": (57, 56, 55), "bright": (150, 152, 156)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.86 + 0.3 * np.clip(n[..., 2], -1, 1))[..., None]                # top light (pass 10: stronger)
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 58.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    poly = mat == MATS.index("poly")
    steel = (mat == MATS.index("steel")) | (mat == MATS.index("metal"))
    if kind == "body":
        # the lower handguard's grooves round it, every 10 mm (the photo: L 280-445)
        col[poly & (H < 104.0) & (L > 275.0) & (L < 446.0) & (np.mod(L - 279.0, 10.4) < 1.4)] *= 0.45
        # the row of slots under the upper handguard's ribs
        col[poly & side & (np.abs(H - 112.0) < 1.2) & (L > 270.0) & (L < 400.0) & (np.mod(L - 270.0, 6.8) < 3.0)] = 16
        # the dust cover's slot on the right, the bolt carrier showing in it
        col[steel & (n[..., 0] < -0.6) & (np.abs(H - 119.5) < 1.6) & (L > 440.0) & (L < 575.0)] = 18
        # the right side's stamped ring and the pins (pass 5: the pin at L 487 / H 71 sits in a recess)
        col[steel & side & (np.abs(np.hypot(L - 487.0, H - 111.0) - 7.0) < 0.6)] *= 0.6
        col[steel & side & (L > 479.0) & (L < 496.0) & (H > 66.0) & (H < 76.0)] *= 0.55
        col[steel & side & (np.hypot((L - 487.0) / 1.4, H - 71.0) < 2.4)] = 150
        for sL, sH in ((444.0, 108.0), (604.0, 72.0), (630.0, 72.0), (690.0, 76.0)):
            col[steel & side & (np.hypot(L - sL, H - sH) < 2.4)] += 18
        # the brake chambers' faces: on the right a recessed disc's groove (r 10.3) and the centre hole (c_002,
        # c_015), on the left a keyhole port in each (c_021)
        right, left = steel & (n[..., 0] < -0.6), steel & (n[..., 0] > 0.6)
        for cL in CHAMBERS:
            rr = np.hypot(L - cL, H - 102.0)
            col[right & (np.abs(rr - 10.3) < 0.7) & (L < 72.0)] *= 0.5
            key = (np.hypot(L - cL, H - 103.5) < 2.6) | ((np.abs(L - cL) < 1.3) & (H > 97.0) & (H < 103.5))
            col[left & key & (L < 72.0)] = 8
        # the magazine catch's hole
        col[steel & side & (np.hypot(L - 586.0, H - 60.0) < 1.8)] = 10
        # the bayonet lug's recessed panel (inset 2 mm from its outline, c_021)
        lug = (L > 150.0) & (L < 176.0) & (H < 71.0) & (H > 63.5) & (H < 71.0 - (L - 150.0) * 0.0)
        col[steel & side & lug] *= 0.6
        # the rear sight drum's knurled rim and its top's index marks
        rr = np.hypot(L - 612.0, x)
        col[(mat == MATS.index("metal")) & (H > 129.5) & (H < 138.0) & (np.abs(rr - 9.0) < 0.8) & (np.mod(
            np.degrees(np.arctan2(x, L - 612.0)), 12.0) < 6.0)] *= 0.55
        # the brake chambers' centre holes
        col[steel & side & (np.abs(H - 102.0) < 1.6) & ((np.abs(L - CHAMBERS[0]) < 1.6) | (np.abs(L - CHAMBERS[1]) < 1.6)) & (n[..., 0] < -0.6)] = 6
        # the left side's marks over the selector: "ОД 2 АВ" as three short white strokes (L 608-632, c_003)
        col[steel & (n[..., 0] > 0.6) & (np.abs(H - 86.5) < 1.2) & (((L > 608.0) & (L < 614.0)) | ((L > 619.0) & (
            L < 622.0)) | ((L > 626.0) & (L < 633.0)))] = 200
        # the selector tab's knurling
        col[(mat == MATS.index("metal")) & (n[..., 0] > 0.6) & (L > 656.0) & (L < 663.0) & (H > 80.0) & (np.mod(L, 1.4)
                                                                                                 < 0.6)] *= 0.55
    if kind == "stock":
        # pass 11: the stock's mesh has its origin at the hinge pin, so its baked positions are relative to it (every
        # stock mark up to pass 10 landed 20 mm forward and 16 mm low)
        L, H = L + (STOCK_PIVOT[0] - L0), H + (STOCK_PIVOT[1] - H0)
        # the slot along the lower edge where the stock's latch runs (pass 11, the g_stslot crop of c_002: L 728-785,
        # on the side's flat just over the rounded lower edge; c_003 has it on the left too)
        bot = np.interp(L, [q[0] for q in STOCK_BOTTOM[::-1]], [q[1] for q in STOCK_BOTTOM[::-1]])
        col[poly & side & (np.abs(H - bot - 6.5) < 1.0) & (L > 728.0) & (L < 785.0)] = 10
    grip = mat == MATS.index("grip")
    # the grip's chequered panel (pass 7: a recessed panel, diamonds at 2.6 mm, which the 512 texture can hold)
    gl = 658.0 + (52.0 - H) * 0.17                       # the panel's front edge follows the grip's slant
    panel = grip & side & (H < 50.0) & (H > -20.0) & (L > gl + 3.0) & (L < gl + 31.0)
    col[panel] *= 0.78
    chk = (np.mod((L + H) / 2.6, 2.0) < 1.0) ^ (np.mod((L - H) / 2.6, 2.0) < 1.0)
    col[panel & chk] *= 0.7
    # worn paint: the edges of steel rub to bare metal
    wear = ((mat == MATS.index("steel")) | (mat == MATS.index("metal"))) & (maps["occ"][..., 2] > 0.06)
    col[wear] += 22.0
    col = common(maps, col)
    return np.clip(col, 0, 255)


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
    """Pass 11: vertex normals weighted by face area, sharp edges kept (the Kedr's fix): a rounded edge's 22.5 degree
    steps sit under the kit's 35 degree sharp angle, so they tilted the normals round every large flat face and its
    triangles shaded as light and dark wedges (the stock's sides)."""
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
    out = {"AN94": {
        "muzzle": {"offset": gp(0.0, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(74.0, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_LIPS), "rotate": [MAG_PITCH, MAG_CANT, 0.0]},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        "rail_up": {"offset": [0.0, round(MOUNT_SHIFT * K, 4), 0.0], "rotate": ZERO},
        "scope": {"offset": gp(sum(MOUNT_L) / 2.0 - MOUNT_SHIFT, SCOPE_H), "rotate": ZERO},
        "stock": {"offset": gp(STOCK_PIVOT[0], STOCK_PIVOT[1], HINGE_X), "rotate": ZERO},
        "stock_folded": {"offset": gp(STOCK_PIVOT[0], STOCK_PIVOT[1], HINGE_X), "rotate": [0.0, 0.0, 180.0]},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }}
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "GoM's 545x39Magazine30 family at 0.603 / 0.6457 (its feed lips), cant %.0f degrees about the "
                    "bore's direction (+ = foot to the right)" % MAG_CANT,
        "stock": "AN94_STOCK, origin at its hinge pin; stock_folded turns it a half turn onto the right side",
        "bolt_fired": "AN94_BOLT (the charging handle) back %.0f mm" % BOLT_TRAVEL,
        "mount": "AN94_MOUNT (GoM's AK_Mount drawn as the gun's own) in the gun's space at rail_up; scope = its seat",
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K}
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
    weighted_normals(parts)
    kit.unwrap(parts, 0.003)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(parts, ["body", "bolt", "stock", "mount"], 512, os.path.join(TEX_DIR, "AN94.png"))
    bounds = {o.name: kit.bounds_of(o) for o in parts}
    with open(POINTS_JSON, "w") as fh:
        json.dump(points(bounds), fh, indent=2)
        fh.write("\n")
    kit.export(parts, FBX_GUN)
    for name, bd in bounds.items():
        print("%-12s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
