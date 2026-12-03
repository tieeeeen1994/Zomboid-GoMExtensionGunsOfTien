"""Galil ARM and SAR models and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_galil.py -- [--size 512] [--samples 48] [--debug DIR]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_GALIL.fbx         GALIL_ARM_BODY, GALIL_SAR_BODY, GALIL_BOLT (the
                                                             charging handle), GALIL_STOCK, GALIL_BIPOD_FOLDED,
                                                             GALIL_BIPOD_DEPLOYED
    M/models_X/weapons/magazines/GunsOfTien_GALIL_magazines.fbx 556x45Magazine35_GALIL, 556x45Magazine50_GALIL
    M/textures/weapons/GunsOfTien/GALIL.png                   512 (both guns, handle, stock, bipod)
    M/textures/weapons/GunsOfTien/556x45Magazine35_GALIL.png  128 (both magazines)
    scripts/galil_points.json                                 attachment points per gun (game space)

Israel Military Industries' Galil of 1972 (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?"),
main mod: the 5.56mm ARM (the squad gun: 460 mm barrel, wooden handguard, folding bipod with its wire cutter, folding
carrying handle) and the short SAR (332 mm, no bipod or handle), both with the milled receiver, the charging handle
bent up beside the rear of the gas tube, the side-folding tubular stock (to the right), the left thumb selector over
the grip and the right AK-pattern lever. Action Arms imported both as semi-automatics (Models 392 / 386) until 1989.

Measured on Rock Island Auction's photo of an Action Arms Model 392 (the ARM, its left side, 4798 px; lot 79/794,
references/galil/raw/ria_000.jpg): level within a pixel, 4.839 px a mm from 979 mm muzzle to butt; frame (L, H) mm
with L back from the brake's tip and the bore at H 100, read off 5 mm grid crops (scripts/photo_grid.py, e.g.
`photo_grid.py references/galil/raw/ria_000.jpg 30 372.5 4.839 420 720 -125 170 0.95 OUT.png`). The SAR's front
(Armemuseum's FFV 890, the Swedish trial Galil SAR, both sides: raw/s_019.jpg right, s_021 left) is placed against the
same receiver: its flash hider from L 101, the front sight block 45 mm further back than the ARM's, its handguard's
lower front rounded. The right side (charging handle, AK lever) is from s_019. Widths are the real gun's: receiver
34, wooden handguard 50, gas tube 20, grip 30, magazine 25, stock tubes 19 / 17, butt plate 42.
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_GALIL.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_GALIL_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "galil_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "dark", "wood", "grip", "mag"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 678.0, 68.0                 # the grip's rear-top (the SCAR's and RPD's origin rule)
SAR_SHIFT = 45.0                     # the SAR's front sight block and bipod-less gas block, back from the ARM's
MAG_TOP = (517.5, 86.0)              # the middle of the magazine's top, up in the well
STOCK_PIVOT = (736.0, 91.0)          # the hinge's pin, on the receiver's right
HINGE_X = -22.0
BOLT_TRAVEL = 80.0                   # the handle's slot (GoM's FNC moves its bolt 66 mm at 0.65)
BIPOD_HINGE = (160.0, 66.0)        # in the yoke under the gas block; the legs fold back into the handguard
BIPOD_LEG = 240.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)] from the rear forward."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def rod(b, a, c, r, seg=10, mat="steel", over=0.0):
    """A round rod between game points a and c (mm), `over` mm past each end."""
    a, c = Vector(a), Vector(c)
    d = c - a
    n = d.length
    u = d / n
    rot = Vector((0, 1, 0)).rotation_difference(u).to_matrix().to_4x4()
    xf = Matrix.Translation(a) @ rot
    b.lathe("y", (0, 0, 0), [(-over, 0.0), (-over, r), (n + over, r), (n + over, 0.0)], seg=seg, mat=mat, xf=xf)


def G(L, H, x=0.0):
    """Photo (L, H) and x -> game point (x, y, z) mm."""
    y, z = P(L, H)
    return (x, y, z)


def tube(b, pts, r, x=0.0, seg=12, mat="steel"):
    """A bent tube through photo points (L, H)."""
    for p, q in zip(pts, pts[1:]):
        rod(b, G(*p, x), G(*q, x), r, seg, mat, over=r * 0.35)


def band(centre, thick):
    """Outer and inner polylines `thick` apart about a centre line [(L, H)], in game (y, z) (build_m3.py's)."""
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
RECEIVER = [(432.0, 86.0), (432.0, 140.5), (630.0, 142.5), (688.0, 141.0), (705.0, 126.0), (705.0, 72.0),
            (678.0, 69.0), (622.0, 70.5), (583.0, 71.0), (550.0, 73.0), (485.0, 84.0)]
DUST_COVER = [(436.0, 120.0), (436.0, 141.5), (630.0, 143.5), (688.0, 142.0), (703.0, 127.0), (703.0, 120.0)]
HINGE_BLOCK = [(703.0, 70.0), (703.0, 118.0), (736.0, 118.0), (736.0, 68.0)]
# remodel pass 1 (2026-12-03), off tmp/remodel/galil/g_trig*.png (ria_000 at 4.839 and 10.65 px a mm)
GRIP = [(622.0, 70.5), (624.5, 60.0), (625.5, 45.0), (627.0, 40.5), (630.0, 38.7), (635.7, 35.2), (638.5, 31.0),
        (640.5, 25.0), (644.8, 15.7), (650.3, 2.4), (655.2, -10.9), (659.4, -23.5), (661.5, -30.0), (661.8, -38.0),
        (660.5, -46.0), (658.6, -50.0), (659.6, -53.0), (668.0, -50.5), (684.0, -45.0), (700.0, -39.5), (709.0, -36.0),
        (711.0, -33.5), (710.0, -31.0), (706.3, -29.0), (704.0, -23.0), (701.0, -12.0), (697.0, -2.0), (692.0, 8.0),
        (687.0, 18.0), (683.5, 28.0), (682.0, 36.0), (681.5, 45.0), (681.5, 65.0), (681.0, 69.5)]
# the guard is an open flat bar: its front end rests on the magazine catch, its rear rises into the grip's front
GUARD_LINE = [(580.5, 35.2), (600.0, 35.2), (614.0, 35.3), (618.5, 36.0), (621.5, 37.8), (623.8, 40.5),
              (625.5, 44.5), (626.5, 48.0)]
GUARD_THICK, GUARD_HALF = 2.7, 4.5
# traced off ria_000's pixels (scripts/trace_part.py, 2026-12-03): the blade hangs from the trigger plate, its
# front concave, its rear convex down to the forward-curled tip
TRIGGER = [(606.9, 66.0), (607.3, 64.1), (608.1, 62.9), (608.8, 61.7), (609.4, 60.5), (609.8, 59.1), (610.2, 57.8),
           (610.4, 56.3), (610.5, 54.9), (610.6, 53.4), (610.5, 52.0), (610.4, 50.5), (610.1, 49.2), (609.8, 47.8),
           (609.5, 46.4), (608.9, 45.1), (608.4, 43.8), (607.7, 42.6), (607.4, 41.2), (607.7, 39.9), (608.9, 39.6),
           (609.7, 40.3), (610.9, 41.0), (611.5, 42.3), (612.1, 43.5), (612.7, 44.8), (613.3, 46.1), (613.7, 47.3),
           (614.1, 48.7), (614.6, 50.0), (614.8, 51.4), (615.1, 52.8), (615.3, 54.2), (615.4, 55.6), (615.4, 57.1),
           (615.6, 58.4), (616.3, 59.7), (616.8, 66.0)]
# the grey trigger plate under the receiver (ria_000: H 65 from the magazine catch to the trigger, down to 61.5
# behind it); the receiver alone left a 6 mm gap above the guard's window
TRIGGER_PLATE = [(576.0, 71.0), (623.0, 71.0), (623.0, 62.5), (620.5, 61.3), (617.0, 61.8), (616.3, 65.0),
                 (576.0, 65.2)]
# the catch's plate under the receiver (pivot L 562.2 / H 50.4), the thin front prong and the slanted paddle
MAG_CATCH = [(555.6, 72.0), (578.2, 72.0), (578.2, 45.0), (574.0, 42.0), (562.0, 42.0), (555.6, 45.0)]
CATCH_PRONG = [(556.6, 44.3), (561.7, 44.3), (562.2, 19.9), (560.2, 18.4), (558.0, 19.9)]
CATCH_PADDLE = [(568.8, 44.0), (579.1, 44.0), (584.0, 17.5), (581.0, 15.2), (577.2, 16.2)]
# the left thumb selector: an arm down from its pivot over the grip's tang to a knurled paddle
SELECTOR_LEFT = [(657.5, 78.0), (661.0, 78.0), (661.0, 61.0), (665.0, 59.0), (665.5, 48.0), (660.0, 45.0),
                 (655.0, 48.0), (655.5, 59.0), (658.5, 61.0)]
# remodel pass 3 (g_rsight.png, 14.5 px a mm): the low front ear, the aperture block, the tall round rear ear
REAR_SIGHT = [(625.0, 142.0), (627.5, 150.0), (631.5, 160.5), (633.0, 159.5), (633.5, 157.5), (640.0, 158.0),
              (641.0, 160.0), (651.0, 160.0), (654.0, 163.0), (657.0, 168.0), (661.0, 170.5), (665.0, 170.0),
              (669.0, 166.0), (672.0, 160.0), (674.0, 152.0), (675.0, 142.0)]
ARM_HANDGUARD = [(266.0, 131.0), (420.0, 131.0), (420.0, 64.0), (416.0, 61.5), (271.0, 61.5), (266.0, 66.0)]
SAR_HANDGUARD = [(266.0, 131.0), (420.0, 131.0), (420.0, 62.0), (300.0, 62.0), (282.0, 64.5), (270.0, 71.0),
                 (266.0, 80.0)]
HG_BAND = [(420.0, 62.0), (420.0, 138.0), (432.0, 138.0), (432.0, 62.0)]
FRONT_CAP = [(243.0, 80.0), (243.0, 112.0), (266.0, 113.0), (266.0, 80.0)]
SIGHT_BLOCK = [(150.0, 122.0), (153.0, 116.0), (178.0, 116.0), (178.0, 140.0), (156.0, 140.0), (150.0, 134.0)]
# the bipod's yoke on the gas block, its wire-cutter jaws hanging in front (the photo's L 125-150, H 48-72)
# remodel pass 3 (g_bipod.png, 12.6 px a mm): the yoke under the collar, the legs' head with its two jaws
BIPOD_MOUNT = [(133.5, 100.0), (133.5, 77.0), (136.0, 73.0), (153.0, 73.0), (153.0, 100.0)]
BIPOD_HEAD = [(131.0, 70.0), (134.0, 73.5), (158.0, 74.0), (163.0, 70.0), (163.0, 55.0), (155.0, 55.0),
              (155.0, 48.5), (147.0, 48.5), (146.6, 57.0), (141.0, 57.0), (141.0, 47.5), (133.0, 47.5), (131.0, 52.0)]
SAR_LUG = [(172.0, 84.0), (172.0, 112.0), (230.0, 114.0), (230.0, 84.0)]
SELECTOR_RIGHT = [(546.0, 94.5), (551.0, 100.5), (600.0, 96.0), (639.0, 91.0), (639.0, 83.5), (600.0, 90.0)]
# the carrying handle folded under the handguard (g_handle.png, 7.74 px a mm): the finger-grooved black grip on its
# block up into the receiver's front, and the spring hook from its front end up into the handguard
CARRY_GRIP = [(375.0, 57.0), (375.0, 42.0), (380.0, 39.5), (386.0, 40.0), (390.0, 43.0), (392.0, 44.5),
              (396.0, 42.0), (404.0, 41.0), (412.0, 42.5), (415.0, 45.0), (420.0, 42.5), (430.0, 42.0),
              (437.0, 44.0), (444.0, 45.5), (449.0, 46.5), (455.0, 46.5), (456.0, 50.0), (456.0, 78.0), (452.0, 81.0),
              (440.0, 81.0), (434.0, 77.0), (433.0, 62.0), (430.0, 57.5)]
CARRY_HOOK = [(373.0, 51.0), (366.0, 54.0), (361.5, 57.0), (360.0, 60.0), (361.0, 63.0)]
LEFT_PLATE = [(437.0, 84.0), (437.0, 97.0), (515.0, 97.0), (521.0, 93.0), (521.0, 87.0), (515.0, 84.0)]
MAG35 = [(486.0, 86.0), (549.0, 86.0), (550.0, 73.0), (545.0, 19.0), (533.0, -24.0), (516.0, -67.0),
         (505.0, -113.0), (444.0, -81.5), (452.6, -67.0), (468.0, -24.0), (483.0, 19.7)]
BUTT = [(952.4, 114.0), (978.7, 112.0), (972.0, -8.0), (965.6, -9.5), (943.0, -1.6), (942.0, 7.8), (950.5, 90.4)]
STOCK_YOKE = [(736.0, 69.0), (736.0, 113.0), (761.0, 113.0), (761.0, 69.0)]
STOCK_LOWER = [(756.0, 77.0), (834.0, 77.0), (858.0, 68.0), (887.0, 51.0), (915.0, 33.0), (944.0, 11.0)]


def front(b, sar):
    """Barrel, muzzle device, gas block and front sight, gas tube, the handguard's front cap."""
    s = SAR_SHIFT if sar else 0.0
    if sar:
        # the Galil's own flash hider (the FFV 890's), slots painted
        # remodel pass 4: 45 mm long as on s_021 (it was 38)
        lathe_y(b, BORE, [(94.0, 0.0), (94.0, 8.5), (95.5, 10.0), (137.0, 10.0), (139.0, 8.0), (139.0, 0.0)],
                seg=18, mat="metal")
        lathe_y(b, BORE, [(138.0, 0.0), (138.0, 7.6), (247.0, 7.6), (247.0, 0.0)], seg=16, mat="metal")
    else:
        # the Action Arms import's ported brake, then the barrel
        lathe_y(b, BORE, [(0.0, 0.0), (0.0, 9.5), (1.5, 10.7), (52.0, 10.7), (54.0, 9.0), (54.0, 0.0)], seg=18,
                mat="metal")
        lathe_y(b, BORE, [(53.0, 0.0), (53.0, 7.6), (186.0, 7.6), (186.0, 9.0), (247.0, 9.0), (247.0, 0.0)],
                seg=16, mat="metal")
    # the barrel's collar under the sight block (round, ria_000 L 128-170, H 92-110), and the web up to the block
    lathe_y(b, BORE, [(128.0 + s, 0.0), (128.0 + s, 8.5), (129.5 + s, 10.0), (168.5 + s, 10.0), (170.0 + s, 8.5),
                      (170.0 + s, 0.0)], seg=20)
    slab(b, [(152.0 + s, 106.0), (152.0 + s, 118.0), (174.0 + s, 118.0), (174.0 + s, 106.0)], half=7.0, bevel=1.0,
         res=1)
    slab(b, [(L + s, H) for L, H in SIGHT_BLOCK], half=12.0, bevel=1.5, res=1)
    # the front sight's ring (its axis along the bore) and post
    lathe_y(b, 157.0, [(160.0 + s, 0.0), (160.0 + s, 15.0), (176.0 + s, 15.0), (176.0 + s, 0.0)], seg=20)
    slab(b, [(165.0 + s, 140.0), (165.0 + s, 154.0), (170.0 + s, 154.0), (170.0 + s, 140.0)], half=1.6, bevel=0.4)
    # the gas tube from the sight block into the receiver
    lathe_y(b, 127.0, [(176.0 + s, 0.0), (176.0 + s, 10.0), (432.0, 10.0), (432.0, 0.0)], seg=18)
    if sar:
        slab(b, SAR_LUG, half=12.0, bevel=1.5, res=1)
    else:
        slab(b, BIPOD_MOUNT, half=11.0, bevel=1.5, res=1)
        slab(b, BIPOD_HEAD, half=13.0, bevel=1.5, res=1)
    slab(b, FRONT_CAP, half=15.0, bevel=1.5, res=1)


def build_body(sar):
    b = kit.Builder()
    front(b, sar)
    slab(b, SAR_HANDGUARD if sar else ARM_HANDGUARD, half=25.0, bevel=7.0, res=3, mat="wood")
    slab(b, HG_BAND, half=18.0, bevel=1.0, res=1)
    # the milled receiver, the dust cover over it, the hinge block
    slab(b, RECEIVER, half=16.5, bevel=3.0, res=2)
    slab(b, DUST_COVER, half=17.0, bevel=4.0, res=2)
    slab(b, HINGE_BLOCK, half=17.5, bevel=1.5, res=1)
    slab(b, REAR_SIGHT, half=9.0, bevel=1.2, res=1)
    slab(b, GRIP, half=15.0, bevel=6.0, res=4, mat="grip")
    outer, inner = band(GUARD_LINE, GUARD_THICK)
    b.strip(outer, inner, -GUARD_HALF, GUARD_HALF, mat="metal")
    slab(b, TRIGGER_PLATE, half=11.0, bevel=1.0, res=1, mat="metal")
    slab(b, TRIGGER, half=3.0, bevel=0.8, res=2, mat="metal")
    slab(b, MAG_CATCH, half=6.0, bevel=1.2, res=1, mat="metal")
    slab(b, CATCH_PRONG, half=3.0, bevel=0.8, res=1, mat="metal")
    slab(b, CATCH_PADDLE, half=6.0, bevel=1.0, res=1, mat="metal")
    slab(b, LEFT_PLATE, half=1.0, bevel=0.4, res=1, x0=17.2)
    # the selectors: the right AK-pattern lever on its pivot, the left thumb lever over the grip
    slab(b, SELECTOR_RIGHT, half=1.0, bevel=0.3, res=1, mat="metal", x0=-17.8)
    b.lathe("x", G(639.0, 87.0), [(-16.0, 0.0), (-16.0, 5.0), (-19.5, 5.0), (-19.5, 0.0)], seg=14, mat="metal")
    slab(b, SELECTOR_LEFT, half=1.1, bevel=0.4, res=1, mat="metal", x0=17.6)
    b.lathe("x", G(659.3, 76.0), [(15.5, 0.0), (15.5, 4.0), (18.8, 4.0), (18.8, 0.0)], seg=14, mat="metal")
    if not sar:
        # the folding carrying handle, folded down on the left under the handguard's rear
        slab(b, CARRY_GRIP, half=9.0, bevel=5.0, res=3, mat="grip", x0=-12.0)
        # remodel pass 2: the handle's wire bail (ria_003, the right side): from its hinge at the receiver's front
        # forward outside the handguard, down in front of the grip and in to its front end
        bail = [(436.0, 120.0, -24.0), (432.0, 120.0, -28.0), (366.0, 120.0, -28.0), (360.0, 115.0, -28.0),
                (360.0, 63.0, -28.0), (363.0, 57.0, -22.0), (372.0, 52.0, -14.0), (378.0, 50.0, -12.0)]
        for p0, p1 in zip(bail, bail[1:]):
            rod(b, G(p0[0], p0[1], p0[2]), G(p1[0], p1[1], p1[2]), 2.0, seg=8, over=0.7)
        b.lathe("x", G(436.0, 120.0), [(-15.0, 0.0), (-15.0, 4.5), (-27.0, 4.5), (-27.0, 0.0)], seg=12)
    return b.to_object("GALIL_SAR_BODY" if sar else "GALIL_ARM_BODY")


def build_bolt():
    """The charging handle at rest: its knurled knob over the receiver's front right, the stem down the right side to
    the carrier's lug (`bolt_fired` moves it back BOLT_TRAVEL)."""
    b = kit.Builder()
    b.lathe("z", G(458.5, 141.0, -6.0), [(0.0, 0.0), (0.0, 7.5), (8.5, 7.5), (9.5, 6.5), (9.5, 0.0)], seg=16,
            mat="metal")
    rod(b, G(458.5, 143.0, -6.0), G(458.5, 143.0, -20.0), 2.6, seg=8, mat="metal", over=1.0)
    rod(b, G(458.5, 143.0, -20.0), G(460.0, 106.0, -20.0), 2.6, seg=8, mat="metal", over=1.0)
    slab(b, [(452.0, 101.0), (452.0, 110.0), (500.0, 110.0), (500.0, 101.0)], half=2.0, bevel=0.6, res=1,
         mat="metal", x0=-19.0)
    return b.to_object("GALIL_BOLT")


def build_stock():
    """The tubular stock out, origin at its hinge pin (STOCK_PIVOT, HINGE_X): `stock` places it as it is, `stock_folded`
    turns it a half turn about the pin's vertical axis onto the receiver's right side."""
    b = kit.Builder()
    slab(b, STOCK_YOKE, half=12.0, bevel=1.5, res=1)
    lathe_y(b, 103.5, [(756.0, 0.0), (756.0, 9.5), (953.0, 9.5), (953.0, 0.0)], seg=16)
    tube(b, STOCK_LOWER, 8.5, seg=14)
    slab(b, [(808.7, 82.0), (808.7, 99.0), (833.0, 99.0), (833.0, 82.0)], half=8.0, bevel=1.0, res=1)
    slab(b, BUTT, half=21.0, bevel=7.0, res=3, mat="grip")
    ob = b.to_object("GALIL_STOCK")
    # origin at the pin: the mesh moves by -pin (and +x by -HINGE_X, so `stock` at the pin puts it back in place)
    py, pz = P(*STOCK_PIVOT)
    ob.data.transform(Matrix.Translation(Vector((-HINGE_X * K, -py * K, pz * K))))
    return ob


def build_bipod(deployed):
    """The ARM's bipod in the gun's space (drawn at the origin, as the RPK's): two legs from the hinge under the gas
    block, folded back under the handguard or swung down and splayed."""
    b = kit.Builder()
    hL, hH = BIPOD_HINGE
    for s in (1, -1):
        if deployed:
            ang, spread = math.radians(80.0), math.radians(14.0)          # down, 10 degrees forward
            d = Vector((s * math.sin(spread), math.cos(ang), -math.sin(ang)))
        else:
            d = Vector((0.0, -1.0, 0.0))
        a = Vector(G(hL, hH, s * 9.0))
        c = a + d.normalized() * BIPOD_LEG
        rod(b, a, c, 3.6, seg=10, over=1.0)
        rod(b, c - d.normalized() * 35.0, c, 4.6, seg=10, mat="dark", over=1.0)        # the foot
    rod(b, G(hL, hH, 12.0), G(hL, hH, -12.0), 4.0, seg=10, over=1.0)                    # the hinge pin
    return b.to_object("GALIL_BIPOD_DEPLOYED" if deployed else "GALIL_BIPOD_FOLDED")


def build_magazine(name, rounds):
    """The 35 as on the photo (it curves forward), the 50 continuing its curve 52 mm further; origin at the top's
    middle (MAG_TOP)."""
    pts = list(MAG35)
    if rounds == 50:
        def ext(p0, p1, p2, length, steps=4):
            """Continue the polyline p0-p1-p2 by `length` mm, turning each step as much as its last two segments do
            per mm."""
            p0, p1, p2 = (np.array(q, float) for q in (p0, p1, p2))
            d1, d2 = p1 - p0, p2 - p1
            turn = (math.atan2(d2[1], d2[0]) - math.atan2(d1[1], d1[0])) / np.linalg.norm(d2)
            ang, a, out = math.atan2(d2[1], d2[0]), p2, []
            for _ in range(steps):
                ang += turn * length / steps
                a = a + np.array([math.cos(ang), math.sin(ang)]) * length / steps
                out.append((round(a[0], 1), round(a[1], 1)))
            return out
        # from the floor's corners on (the floor slants: its front corner 31 mm higher), so the floor moves down whole
        rear = ext((533.0, -24.0), (516.0, -67.0), (505.0, -113.0), 52.0)
        frnt = ext((468.0, -24.0), (452.6, -67.0), (444.0, -81.5), 52.0)
        pts = [(486.0, 86.0), (549.0, 86.0), (550.0, 73.0), (545.0, 19.0), (533.0, -24.0), (516.0, -67.0),
               (505.0, -113.0)] + rear + frnt[::-1] + [(444.0, -81.5), (452.6, -67.0), (468.0, -24.0), (483.0, 19.7)]
    # the rear edge from the top rear down to the floor's rear corner, the front edge from its front corner up
    ri = pts.index((505.0, -113.0)) + (4 if rounds == 50 else 0)
    rear, front = pts[1:ri + 1], pts[ri + 1:] + [pts[0]]
    MAG_EDGES[rounds] = (sorted(front, key=lambda q: q[1]), sorted(rear, key=lambda q: q[1]))
    b = kit.Builder()
    mL, mH = MAG_TOP
    local = [(mL - L, H - mH) for L, H in pts]             # game (y, z) mm about the magazine's own origin
    kit.slab(b, local, [], 12.5, 1.6, 1, "mag", 0.0)
    return b.to_object(name)


MAG_EDGES = {}

BASE = {"steel": (44, 45, 47), "metal": (54, 55, 58), "dark": (24, 24, 25), "wood": (166, 86, 34),
        "grip": (36, 36, 38), "mag": (40, 41, 43)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.97 + 0.1 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 50.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    wood = mat == MATS.index("wood")
    # the handguard's grain along the gun, and its grooves (the ARM four, the SAR two) and screw heads on the sides
    grain = kit.vnoise(p * np.array([3.0, 0.12, 3.0]), 1.0, 11) * 0.6 + kit.vnoise(p * np.array([2.0, 0.3, 2.0]),
                                                                                  0.6, 12) * 0.4
    col[wood] *= (0.72 + 0.5 * grain[wood])[..., None]
    # remodel pass 2: the grooves and screws where ria_000 has them (round-ended, L 289-388)
    grooves = (115.0, 104.5, 94.5, 83.5) if kind == "arm" else (118.0, 108.0, 98.0)        # the SAR's: s_021
    for gH in grooves:
        dl = np.maximum(np.maximum(291.5 - L, L - 385.5), 0.0)
        g = wood & side & (np.hypot(dl, H - gH) < 2.4)
        col[g] *= 0.6
    for sL, sH in ((277.0, 117.0), (277.0, 104.0), (399.0, 117.0), (399.0, 104.0)):
        col[wood & side & (np.hypot(L - sL, H - sH) < 3.6)] = (18, 18, 18)
    steel = (mat == MATS.index("steel")) | (mat == MATS.index("metal"))
    if kind in ("arm", "sar"):
        # the gas tube's vents, the brake's ports / the hider's slots, the receiver's seam under the dust cover
        col[steel & (np.abs(H - 133.0) < 1.8) & (np.mod(L - 182.0, 9.0) < 3.4) & (L > 180.0) & (L < 210.0)] = 10
        if kind == "arm":
            col[steel & side & (np.abs(H - BORE) < 4.0) & (np.mod(L - 6.0, 12.0) < 6.0) & (L < 30.0)] = 8
        else:
            col[steel & side & (np.abs(H - BORE) < 6.0) & (L > 97.0) & (L < 130.0) & (np.mod(np.degrees(
                np.arctan2(x, H - BORE)), 60.0) < 18.0)] = 8
        col[steel & side & (np.abs(H - 120.5) < 0.6) & (L > 436.0) & (L < 700.0)] *= 0.55
        # the ejection port on the right
        col[steel & (n[..., 0] < -0.6) & (L > 462.0) & (L < 540.0) & (H > 104.0) & (H < 121.0)] = 14
        for sL, sH in ((545.0, 99.0), (600.0, 82.0), (640.0, 118.0), (676.0, 84.0)):
            col[steel & side & (np.hypot(L - sL, H - sH) < 3.0)] += 16
    grip = mat == MATS.index("grip")
    col[grip & side & (np.mod(H * 0.9 + L * 0.2, 3.0) < 0.8) & (H < 30.0)] *= 0.8
    if kind == "stock":
        col[grip & (n[..., 1] < -0.6) & (np.mod(H, 6.0) < 2.4)] *= 0.6          # the butt's ribbed pad
    if kind.startswith("mag"):
        # remodel pass 3: four pressed ribs along the magazine's curve (ria_003), at fixed fractions of its width
        ms = mat == MATS.index("mag")
        front, rear = MAG_EDGES[int(kind[3:])]
        mL, mH = MAG_TOP
        Lm, Hm = mL - p[..., 1], p[..., 2] + mH
        lf = np.interp(Hm, [q[1] for q in front], [q[0] for q in front])
        lr = np.interp(Hm, [q[1] for q in rear], [q[0] for q in rear])
        f = (Lm - lf) / np.maximum(lr - lf, 1.0)
        for c in (0.2, 0.4, 0.6, 0.8):
            col[ms & side & (np.abs(f - c) < 0.03) & (Hm < 70.0)] *= 0.6
            col[ms & side & (np.abs(f - c - 0.05) < 0.02) & (Hm < 70.0)] += 14
    col = common(maps, col)
    return np.clip(col, 0, 255)


def texture(objects, kinds, size, path):
    bake = max(size * 4, kit.BAKE // (256 // size) if size < 256 else kit.BAKE)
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


def gp(L, H, x=0.0):
    return [round(x * K, 4) + 0.0, round((L0 - L) * K, 4) + 0.0, round((H - H0) * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def points(bounds):
    out = {}
    for gun, sar in (("GALIL_ARM", False), ("GALIL_SAR", True)):
        muzzle = 94.0 if sar else 0.0
        canon = 139.0 if sar else 54.0
        out[gun] = {
            "muzzle": {"offset": gp(muzzle, BORE), "rotate": [-90.0, 0.0, -180.0]},
            "canon": {"offset": gp(canon, BORE), "rotate": ZERO},
            "magazine": {"offset": gp(*MAG_TOP), "rotate": ZERO},
            "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
            "stock": {"offset": gp(STOCK_PIVOT[0], STOCK_PIVOT[1], HINGE_X), "rotate": ZERO},
            "stock_folded": {"offset": gp(STOCK_PIVOT[0], STOCK_PIVOT[1], HINGE_X), "rotate": [0.0, 0.0, 180.0]},
            # GoM's optional top rail (its FNC's way) on the dust cover between the charging knob and the rear sight
            # (GoM's 125 mm rail: L 497-622), the scope where GoM's FNC has it from its rail: 38 mm ahead, 6 up
            "rail_up": {"offset": gp(560.0, 143.5), "rotate": ZERO},
            "scope": {"offset": gp(522.4, 149.8), "rotate": ZERO},
            "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                      "rotate": [180.0, 0.0, 180.0]},
        }
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "556x45Magazine35_GALIL / 50_GALIL, origin at the middle of the top",
        "stock": "GALIL_STOCK, origin at its hinge pin; stock_folded turns it a half turn onto the right side",
        "bolt_fired": "GALIL_BOLT (the charging handle) back %.0f mm" % BOLT_TRAVEL,
        "bipod": "GALIL_BIPOD_FOLDED / _DEPLOYED in the gun's space, drawn at the origin (as the RPK's)",
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K, "sar_shift_mm": SAR_SHIFT}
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
    size = 512
    arm, sar = build_body(False), build_body(True)
    bolt, stock = build_bolt(), build_stock()
    bip_f, bip_d = build_bipod(False), build_bipod(True)
    parts = [arm, sar, bolt, stock, bip_f, bip_d]
    mags = [build_magazine("556x45Magazine35_GALIL", 35), build_magazine("556x45Magazine50_GALIL", 50)]
    kit.unwrap(parts, 0.003)
    kit.unwrap(mags, 0.01)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(parts, ["arm", "sar", "bolt", "stock", "bipod", "bipod"], size, os.path.join(TEX_DIR, "GALIL.png"))
    texture(mags, ["mag35", "mag50"], 128, os.path.join(TEX_DIR, "556x45Magazine35_GALIL.png"))
    bounds = {o.name: kit.bounds_of(o) for o in parts + mags}
    pts = points(bounds)
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export(parts, FBX_GUN)
    kit.export(mags, FBX_MAGS)
    for name, bd in bounds.items():
        print("%-26s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
