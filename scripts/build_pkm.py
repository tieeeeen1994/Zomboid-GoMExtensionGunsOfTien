"""PKM general-purpose machine gun model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_pkm.py -- [--size 1024] [--samples 48] [--debug DIR]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_PKM.fbx        PKM_BODY, PKM_BIPOD_FOLDED, PKM_BIPOD_DEPLOYED
    M/models_X/weapons/magazines/GunsOfTien_PKM_box.fbx   762x54Box100_PKM, belt rounds 762x54_PKM_1..9
    M/textures/weapons/GunsOfTien/PKM.png                 512
    M/textures/weapons/GunsOfTien/762x54Box100_PKM.png    256
    scripts/pkm_points.json                               attachment points (game space)

Kalashnikov's general-purpose machine gun in its 1969 PKM form (user, 2026-12-02: "Can we add Kiparis, PKM, Galil
ARM and Galil SAR?"), main mod: 7.62x54mmR from a non-disintegrating belt in the 100-round box hung under the
receiver, the barrel with its folding wooden carrying handle and the flash hider, the front sight tower, the gas
cylinder under the barrel and the folding bipod on its gas block, the stamped receiver with the feed cover and its
rear sight, the charging handle in its slot on the right (it does not move with the bolt), the orange grip and the
skeleton stock of laminated birch, its opening empty (user, 2026-12-15: "it has a bar on the middle which shouldn't
be there"): the tube through it on the measuring photo is the Wise Lite semi-automatic build's, the military PKMs
(references/pkm/raw/c_000, c_003, c_017) show the opening clear.

Measured on Rock Island Auction's photo of a Wise Lite Arms PKM (lot 4098/1513, references/pkm/raw/ria_000.jpg, the
right side, 4800 px): level within a pixel (the barrel's middle at row 254.5 from x 3800 to 4780), 3.98 px a mm from
1192 mm butt to muzzle (the barrel then reads 18.8 mm across). Frame (L, H) mm: L back from the flash hider's tip, the
bore at H 100, read off 5 mm grid crops (`photo_grid.py references/pkm/raw/ria_000.jpg 4792 254.5 3.98 ... --flip`).
Widths are the real gun's: receiver and feed cover 44, stock 38, grip 30, the box 220.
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_PKM.fbx")
FBX_BOX = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_PKM_box.fbx")
POINTS_JSON = os.path.join(HERE, "pkm_points.json")
BOX = "762x54Box100_PKM"

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "dark", "wood", "grip", "box", "strap", "brass", "copper", "link"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 864.0, 50.0                 # the grip's rear-top (the SCAR's, RPD's and Galil's origin rule)
# on the box's top, up on the bracket's rail under the feed guide (2026-12-03, user: "The pkm mag looks like it's
# floating"; then "PKM mag looks bad" with photos: 84 along the gun, 145 tall, 220 across it)
BOX_TOP = (620.0, 37.0)
BOX_X = -6.0                         # the box hangs a little to the right, under the feed opening
# the belt (user, 2026-12-03: "Where is the belt of bullets in this PKM. The m60 from GoM had shows the belt"):
# centre (x, H) of each round from the feed tray (1, under the cover) out of the receiver's right side, then hanging:
# straight down from the feed and sagging out into the hole in the box's lid (9 inside) (user: "curve the belt
# downwards rather than upward"; "That top is the cover ... below that is a hole where the belt goes out"; a
# quadratic sag from (-29, 112) through (-34, 55) to (-68, 12), rounds spaced evenly along it); the rounds
# lie along the bore, case heads at L 660
BELT = [(-14.0, 112.0), (-29.0, 112.0), (-30.9, 96.6), (-34.0, 81.3), (-38.4, 66.4), (-44.0, 51.9), (-50.8, 37.9),
        (-58.9, 24.6), (-68.0, 12.0)]
HOLE = (-76.0, -33.0)                # the belt's hole in the box's lid, box x (gun x + 6), under its propped cover
ROUND_HEAD_L = 660.0
# the optic sits at the receiver's rear, low, its eyepiece over the stock's front, as on the scoped PKPs of
# references/pkm/raw/n_000.jpg and n_007.jpg (2026-12-04, user: long scopes "look awkward"; mid-receiver and 17 mm
# higher before)
SIDE_RAIL = [(812.0, 112.0), (812.0, 125.0), (872.0, 125.0), (872.0, 112.0)]
MOUNT_L = (816.0, 868.0)            # the mount's clamp and bridge along the rail
SCOPE_H = 152.0                     # the seat's top, where GoM's optics stand (over the cover's low tail, 136.5)
BIPOD_HINGE = (290.0, 40.0)         # in the yoke under the gas block
BIPOD_FOLDED = (268.0, 566.0, 33.0)  # the folded legs lie level from L 268 to their spade feet at 566, H 33
BIPOD_LEG = 300.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)], either end first."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def rod(b, a, c, r, seg=10, mat="steel", over=0.0):
    a, c = Vector(a), Vector(c)
    d = c - a
    n = d.length
    rot = Vector((0, 1, 0)).rotation_difference(d / n).to_matrix().to_4x4()
    b.lathe("y", (0, 0, 0), [(-over, 0.0), (-over, r), (n + over, r), (n + over, 0.0)], seg=seg, mat=mat,
            xf=Matrix.Translation(a) @ rot)


def stadium(L0_, L1, H0_, H1, n=8):
    """A slot with round ends, L0_ < L1, H0_ < H1."""
    r = (H1 - H0_) / 2.0
    c = (H0_ + H1) / 2.0
    pts = []
    for k in range(n + 1):
        a = -math.pi / 2 + math.pi * k / n
        pts.append((L1 - r + r * math.cos(a), c + r * math.sin(a)))
    for k in range(n + 1):
        a = math.pi / 2 + math.pi * k / n
        pts.append((L0_ + r + r * math.cos(a), c + r * math.sin(a)))
    return pts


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
SIGHT_TOWER = [(52.0, 108.0), (52.0, 158.0), (55.0, 162.0), (75.0, 162.0), (78.0, 155.0), (90.0, 110.0)]
SIGHT_WINDOW = [(62.0, 118.0), (71.0, 118.0), (71.0, 136.0), (62.0, 136.0)]       # remodel pass 1: the tall slot
GAS_BLOCK = [(280.0, 58.0), (280.0, 88.0), (315.0, 88.0), (315.0, 58.0)]
CYL_BLOCK = [(462.0, 60.0), (462.0, 90.0), (514.0, 90.0), (514.0, 60.0)]
# remodel pass 4 (g_handle.png, 9.95 px a mm): a wide plate from the barrel's collar up to the grip's front
HANDLE_ARM = [(538.0, 133.0), (529.5, 139.0), (495.0, 118.0), (487.0, 111.0), (534.0, 111.0), (536.5, 124.0)]
# the grip rises to the rear (the photo's: its front end H 133-145, its rear 146-158)
HANDLE_GRIP = [(526.0, 138.0), (530.0, 132.0), (562.0, 131.0), (600.0, 141.0), (606.0, 151.5), (602.0, 157.5),
               (530.0, 145.0)]                 # pass 4: its underside stays level to the cover (g_handle.png)
BIPOD_YOKE = [(278.0, 58.0), (304.0, 58.0), (302.0, 42.0), (280.0, 42.0)]
REG_LUG = [(212.0, 62.0), (212.0, 90.0), (245.0, 90.0), (245.0, 62.0)]
RECEIVER = [(514.0, 52.0), (514.0, 114.0), (556.0, 118.0), (556.0, 136.0), (870.0, 136.0), (878.0, 132.0),
            (886.0, 108.0), (886.0, 50.0)]
TOP_COVER = [(556.0, 128.0), (556.0, 147.0), (560.0, 150.5), (700.0, 150.5), (806.0, 149.5), (810.0, 139.0),
             (868.0, 136.5), (868.0, 128.0)]
REAR_SIGHT = [(716.0, 149.0), (752.0, 149.0), (750.0, 155.0), (745.0, 156.0), (741.0, 163.0), (725.0, 163.0),
              (722.0, 155.0)]
# remodel pass 1 (2026-12-03), off tmp/remodel/pkm/g_trig.png (ria_000 at 9.15 px a mm)
TRIGGER_HOUSING = [(724.0, 52.0), (724.0, 34.5), (776.0, 34.5), (788.0, 33.0), (795.0, 30.5), (799.0, 33.0),
                   (799.0, 52.0)]
# the guard: a strip from the housing's rear down, along the bottom and rising forward to the housing's front
GUARD_LINE = [(795.9, 31.0), (795.9, 28.3), (793.7, 20.7), (791.5, 10.8), (788.2, 4.3), (781.7, 1.6), (770.8, 2.1),
              (759.8, 4.8), (748.9, 7.0), (742.4, 9.2), (738.0, 14.1), (735.8, 24.0), (734.7, 35.0)]
GUARD_SPUR = [(735.5, 33.0), (733.0, 23.0), (725.0, 21.5), (723.8, 19.0), (730.0, 18.0), (736.0, 20.5), (737.5, 30.0)]
# the blade bows back and its tip curls forward
TRIGGER = [(781.0, 35.0), (780.0, 28.0), (779.8, 24.0), (778.8, 17.0), (776.0, 12.5), (772.5, 9.5), (768.5, 7.6),
           (767.8, 8.8), (770.5, 10.8), (773.8, 14.0), (775.8, 18.0), (776.6, 24.0), (776.2, 28.5), (774.0, 32.0),
           (772.0, 35.0)]
# the grip: the finger notch under the housing, the front's rake, the round heel
GRIP = [(799.0, 51.0), (799.2, 27.0), (801.9, 22.3), (806.0, 20.0), (810.0, 18.5), (814.5, 10.8), (818.8, -5.5),
        (823.2, -27.4), (826.0, -42.0), (826.5, -48.0), (828.7, -57.0), (833.0, -61.0), (845.0, -62.5),
        (858.0, -62.0), (869.0, -59.0), (875.0, -52.0), (875.6, -45.0), (874.5, -38.3), (868.0, -16.5),
        (864.7, 5.4), (862.5, 27.2), (862.0, 43.6), (862.0, 51.0)]
HANDLE = [(690.0, 66.0), (690.0, 80.0), (707.0, 80.0), (707.0, 66.0)]
# the feed tray's ribbed cartridge guide standing proud below the cover (g_top.png), the rear sight's long leaf
FEED_GUIDE = [(605.0, 57.0), (605.0, 103.0), (636.0, 103.0), (636.0, 57.0)]
PORT_COVER = [(661.0, 64.0), (664.0, 61.0), (743.0, 61.0), (746.0, 64.0), (746.0, 84.0), (743.0, 87.0),
              (664.0, 87.0), (661.0, 84.0)]
SIGHT_LEAF = [(730.0, 148.0), (730.0, 152.5), (800.0, 152.5), (807.0, 150.0), (807.0, 138.0), (800.0, 148.0)]
# remodel pass 4 (g_bracket.png, 11.9 px a mm): the box's mount is a solid web tapering down to its rail, with a
# spring wire at each end
BRACKET_WEB = [(661.0, 51.0), (641.0, 37.0), (602.0, 37.0), (580.0, 51.0)]
BRACKET_RAIL = [(653.0, 30.5), (653.0, 36.5), (651.0, 38.0), (590.0, 38.0), (586.0, 35.5), (586.0, 30.5)]
STOCK = [(886.0, 101.0), (935.0, 101.0), (958.0, 113.0), (965.0, 115.5), (1150.0, 115.5), (1186.0, 118.0),
         (1188.0, -17.0), (1168.0, -14.0), (1137.0, 5.0), (1053.0, 6.8), (1028.0, 2.6), (1005.0, -14.0),
         (992.0, -6.0), (990.0, 0.5), (944.6, 49.7), (886.0, 51.0)]
STOCK_HOLE = stadium(990.0, 1145.0, 42.4, 89.5)
BUTT_PLATE = [(1186.0, -17.5), (1186.0, 121.0), (1198.0, 121.0), (1198.0, -17.5)]


def build_body():
    b = kit.Builder()
    # the flash hider, the barrel with its collar and the front sight base, up to the receiver
    lathe_y(b, BORE, [(0.0, 0.0), (0.0, 9.5), (2.0, 10.6), (24.0, 10.6), (28.0, 8.6), (32.0, 8.6), (34.0, 10.0),
                      (48.0, 10.0), (49.0, 0.0)], seg=18, mat="metal")
    lathe_y(b, BORE, [(48.0, 0.0), (48.0, 9.2), (205.0, 9.2), (205.0, 12.3), (236.0, 12.3), (236.0, 10.7),
                      (476.0, 11.6), (476.0, 13.0), (481.0, 13.0), (481.0, 12.0), (514.0, 12.0), (514.0, 0.0)],
            seg=18, mat="metal")
    lathe_y(b, BORE, [(52.0, 0.0), (52.0, 11.2), (90.0, 11.2), (90.0, 0.0)], seg=18)
    slab(b, SIGHT_TOWER, [SIGHT_WINDOW], half=7.5, bevel=1.0, res=1)
    # the gas cylinder under the barrel: the block with the bipod's hinge, the thin tube, the cylinder, its rear block
    slab(b, GAS_BLOCK, half=12.0, bevel=1.5, res=1)
    slab(b, BIPOD_YOKE, half=14.0, bevel=1.2, res=1)
    # the gas regulator forward of the block, up to the port's lug under the barrel's collar
    lathe_y(b, 74.0, [(240.0, 0.0), (240.0, 7.0), (280.0, 7.0), (280.0, 0.0)], seg=14)
    slab(b, REG_LUG, half=9.0, bevel=1.2, res=1)
    lathe_y(b, 74.0, [(315.0, 0.0), (315.0, 6.0), (412.0, 6.0), (412.0, 8.0), (495.0, 8.0), (495.0, 0.0)], seg=16)
    slab(b, CYL_BLOCK, half=16.0, bevel=1.5, res=1)
    # the barrel's carrying handle, standing up (the PKM's sits upright beside the feed cover)
    slab(b, HANDLE_ARM, half=4.0, bevel=0.8, res=1)
    slab(b, HANDLE_GRIP, half=10.0, bevel=3.0, res=2, mat="wood")
    # the receiver, the feed cover and its rear sight, the trigger group, the grip
    slab(b, RECEIVER, half=21.0, bevel=1.5, res=1)
    slab(b, TOP_COVER, half=22.0, bevel=2.5, res=2)
    slab(b, REAR_SIGHT, half=9.0, bevel=0.8, res=1)
    slab(b, TRIGGER_HOUSING, half=12.0, bevel=1.2, res=1)
    outer, inner = band(GUARD_LINE, 2.4)
    b.strip(outer, inner, -3.0, 3.0, mat="metal")
    slab(b, GUARD_SPUR, half=3.0, bevel=0.6, res=1, mat="metal")
    slab(b, TRIGGER, half=3.0, bevel=0.8, res=2, mat="metal")
    slab(b, GRIP, half=15.0, bevel=8.0, res=3, mat="grip")
    slab(b, FEED_GUIDE, half=11.5, bevel=1.5, res=1, x0=-11.5)          # proud on the right only
    # remodel pass 2 (ria_002, the left side at 8.3 px a mm): the ejection port's cover on its hinge rod, the safety
    # disc and its lever back over the grip
    slab(b, PORT_COVER, half=1.2, bevel=0.6, res=1, x0=21.0)
    rod(b, G(650.0, 89.5, 21.6), G(756.0, 89.5, 21.6), 1.6, seg=8, over=0.5)
    b.lathe("x", G(787.6, 45.0), [(11.0, 0.0), (11.0, 8.0), (14.5, 8.0), (14.5, 0.0)], seg=18, mat="metal")
    slab(b, [(786.0, 43.0), (786.0, 47.5), (806.0, 44.5), (806.0, 42.0)], half=1.0, bevel=0.3, res=1, mat="metal",
         x0=15.2)
    slab(b, SIGHT_LEAF, half=6.0, bevel=0.8, res=1)
    # the charging handle in its slot on the right, the box's bracket under the feed
    slab(b, HANDLE, half=6.0, bevel=1.2, res=1, mat="metal", x0=-26.0)
    slab(b, BRACKET_WEB, half=8.0, bevel=1.0, res=1, mat="metal", x0=BOX_X)
    slab(b, BRACKET_RAIL, half=13.0, bevel=0.8, res=1, mat="metal", x0=BOX_X)
    for x in (BOX_X - 11.0, BOX_X + 11.0):
        for a, c in (((660.0, 50.0), (656.5, 33.0)), ((656.5, 33.0), (653.0, 31.0)),
                     ((581.5, 50.0), (584.0, 33.0)), ((584.0, 33.0), (587.0, 31.0))):
            rod(b, G(a[0], a[1], x), G(c[0], c[1], x), 0.9, seg=6, over=0.4)
    # the skeleton stock (its opening clear, as on the military guns) and the butt plate
    slab(b, STOCK, [STOCK_HOLE], half=19.0, bevel=6.0, res=3, mat="wood")
    slab(b, BUTT_PLATE, half=19.5, bevel=1.5, res=1)
    # the optic rail on the receiver's left (+x), behind the feed: a dovetail plate (the real gun's, always there)
    slab(b, SIDE_RAIL, half=1.5, bevel=0.4, res=1, mat="metal", x0=23.5)
    slab(b, [(SIDE_RAIL[0][0], 119.0), (SIDE_RAIL[0][0], 125.0), (SIDE_RAIL[2][0], 125.0), (SIDE_RAIL[2][0], 119.0)],
         half=1.2, bevel=0.3, res=1, mat="metal", x0=26.0)
    return b.to_object("PKM_BODY")


def build_mount():
    """The optic mount (drawn for GoM's AK side mount, user 2026-12-03: "PKM should accept AK mount but it can be a
    different shape ... like the reality version"), in the gun's space: its clamp on the left rail with the lever,
    the upright beside the cover, the bridge across the cover's low tail and the seat over the middle, at the receiver's rear, where
    GoM's AK optics sit (point `scope`)."""
    b = kit.Builder()
    L0m, L1m = MOUNT_L
    slab(b, [(L0m, 108.0), (L0m, 128.0), (L1m, 128.0), (L1m, 108.0)], half=5.0, bevel=1.0, res=1, mat="metal",
         x0=31.0)                                                       # the clamp on the rail
    slab(b, [(L0m + 6.0, 126.0), (L0m + 6.0, SCOPE_H - 8.0), (L1m - 6.0, SCOPE_H - 8.0), (L1m - 6.0, 126.0)], half=3.0, bevel=0.8,
         res=1, mat="metal", x0=31.0)                                   # the upright
    slab(b, [(L0m, SCOPE_H - 11.0), (L0m, SCOPE_H - 3.0), (L1m, SCOPE_H - 3.0), (L1m, SCOPE_H - 11.0)], half=22.5, bevel=1.0, res=1, mat="metal",
         x0=11.5)                                                       # the bridge over the cover
    slab(b, [(L0m + 2.0, SCOPE_H - 3.0), (L0m + 2.0, SCOPE_H), (L1m - 2.0, SCOPE_H), (L1m - 2.0, SCOPE_H - 3.0)], half=9.0,
         bevel=0.5, res=1, mat="metal", x0=0.0)                         # the seat
    b.lathe("x", (0.0, L0 - (L0m + L1m) / 2.0, 118.0 - H0), [(36.0, 0.0), (36.0, 5.0), (40.0, 5.0), (40.0, 0.0)],
            seg=12, mat="dark")                                         # the clamp's lever boss
    slab(b, [(L0m + 10.0, 112.0), (L0m + 10.0, 124.0), (L1m + 18.0, 121.0), (L1m + 18.0, 115.0)], half=1.5,
         bevel=0.4, res=1, mat="dark", x0=41.0)                         # its lever, swung back
    return b.to_object("PKM_MOUNT")


def build_bipod(deployed):
    """The bipod in the gun's space (drawn at the origin, as the RPD's): two legs from the hinge in the yoke under the
    gas block, folded back level under the gas cylinder (their tops past the hinge) or swung down and splayed, each
    ending in its spade foot."""
    b = kit.Builder()
    hL, hH = BIPOD_HINGE
    f0, f1, fH = BIPOD_FOLDED
    for s in (1, -1):
        if deployed:
            a = Vector(G(hL, hH, s * 10.0))
            ang, spread = math.radians(78.0), math.radians(16.0)
            d = Vector((s * math.sin(spread), math.cos(ang), -math.sin(ang))).normalized()
            a = a - d * (hL - f0)                       # the leg's top stands past the hinge, as folded
            c = a + d * (BIPOD_LEG + hL - f0)
        else:
            a, c = Vector(G(f0, fH, s * 11.0)), Vector(G(f1, fH, s * 11.0))
            d = (c - a).normalized()
        rod(b, a, c, 4.2, seg=10, over=1.0)
        # the spade foot: a plate across the leg's end, standing along the gun when folded
        side = Vector((s, 0.0, 0.0))
        up = d.cross(side).normalized()
        xf = Matrix((side.to_4d(), d.to_4d(), up.to_4d(), Vector((0, 0, 0, 1)))).transposed()
        xf.translation = c
        b.box(-12.0, 11.0, -5.0, 4.0, -40.0, 12.0, mat="dark", bevel=1.0, xf=xf)       # x along `side`
    rod(b, G(hL, hH, 14.0), G(hL, hH, -14.0), 4.5, seg=10, over=1.0)
    return b.to_object("PKM_BIPOD_DEPLOYED" if deployed else "PKM_BIPOD_FOLDED")


def build_round(i, x, H):
    """One 7.62x54R round of the belt in the gun's space (GoM's M60 way), lying along the bore, case head at
    ROUND_HEAD_L, with its link (the PKM's belt does not disintegrate)."""
    b = kit.Builder()
    y0 = L0 - ROUND_HEAD_L
    c = (x, 0.0, H - H0)
    b.lathe("y", c, [(y0, 0.0), (y0, 7.2), (y0 + 1.6, 7.2), (y0 + 1.7, 6.2), (y0 + 40.0, 5.8), (y0 + 44.5, 4.3),
                     (y0 + 53.6, 4.3)], seg=8, mat="brass")
    b.lathe("y", c, [(y0 + 53.6, 3.95), (y0 + 62.0, 3.9), (y0 + 72.0, 2.0), (y0 + 77.0, 0.0)], seg=8, mat="copper")
    for a, d in ((12.0, 10.0), (30.0, 8.0)):                       # the link's two loops round the case
        b.box(x - 7.4, x + 7.4, y0 + a, y0 + a + d, H - H0 - 7.4, H - H0 + 7.4, mat="link")
    return b.to_object("762x54_PKM_%d" % i)


def build_box():
    """The 100-round box, origin on the bracket's rail (BOX_TOP, BOX_X): a can 84 along the gun, 145 tall and 220
    across it (user, 2026-12-03: its long side runs ACROSS the gun; then a render of a PKM from the front right:
    the ribbed face toward the muzzle, the strap on the right end, the belt's hole in the lid over that end under its propped cover). The
    faces toward the muzzle and the stock carry a raised frame and two long ribs; the lid's latch at its front; the
    latch plate and knob on the left end (c_003). +X is the gun's left."""
    b = kit.Builder()
    bL, bH = BOX_TOP
    w = 110.0
    def loc(L, H):
        return (bL - L, H - bH)
    # the can and its lid's rim; the belt's hole in the lid over the right end is painted (dark, x HOLE): a cut would
    # split the can and its bevels show as seams
    kit.slab(b, [loc(L, H) for L, H in [(578.0, 37.0), (662.0, 37.0), (662.0, -108.0), (578.0, -108.0)]], [], w, 3.0,
             1, "box", 0.0)
    kit.slab(b, [loc(L, H) for L, H in [(576.5, 37.0), (663.5, 37.0), (663.5, 26.0), (576.5, 26.0)]], [], w + 1.2,
             1.0, 1, "box", 0.0)
    xh0, xh1 = HOLE
    # the hole's cover, hinged at its outer edge and propped open, leaning out over the right end
    a = math.radians(65.0)
    d, n = (-math.cos(a), math.sin(a)), (math.sin(a) * 2.5, math.cos(a) * 2.5)
    p1 = (xh0 + 40.0 * d[0], 40.0 * d[1])
    b.prism("y", [(xh0, 0.0), p1, (p1[0] + n[0], p1[1] + n[1]), (xh0 + n[0], n[1])], -38.0, 38.0, mat="box",
            bevel=0.5)
    b.box(xh0 - 3.0, xh0 + 3.0, -38.0, 38.0, -1.0, 3.0, mat="metal", bevel=0.5)                 # its hinge
    for y, d in ((bL - 578.0, 1.0), (bL - 662.0, -1.0)):             # the faces toward the muzzle and the stock
        def rib(x0, x1, z0, z1):
            b.box(x0, x1, min(y - d * 0.5, y + d * 1.3), max(y - d * 0.5, y + d * 1.3), z0, z1, mat="box", bevel=0.6)
        rib(-97.0, 97.0, -17.0, -14.0)                                 # the raised frame across the upper third
        rib(-97.0, 97.0, -50.0, -47.0)
        rib(-97.0, -94.0, -50.0, -14.0)
        rib(94.0, 97.0, -50.0, -14.0)
        rib(-37.0, 97.0, -72.0, -68.0)                                 # the two long ribs below it
        rib(-37.0, 97.0, -100.0, -96.0)
    yf = bL - 578.0
    b.box(30.0, 46.0, yf - 2.0, yf + 3.0, -14.0, 1.0, mat="metal", bevel=0.5)       # the lid's latch, front
    # the latch plate and knob on the left end (c_003)
    b.box(w - 0.5, w + 1.5, -15.0, 15.0, -125.0, -55.0, mat="box", bevel=0.4)
    b.lathe("x", (w + 1.5, 0.0, -112.0), [(0.0, 0.0), (0.0, 3.5), (4.5, 3.5), (4.5, 0.0)], seg=10, mat="metal")
    # the carrying strap: its two plates on the right end, the strap hanging between them in a loop
    for z0, z1 in ((-20.0, -8.0), (-122.0, -110.0)):
        b.box(-w - 1.5, -w + 0.5, -16.0, 16.0, z0, z1, mat="metal", bevel=0.3)
    band = [(-w - 1.0, -14.0), (-w - 7.0, -40.0), (-w - 11.0, -80.0), (-w - 9.0, -105.0), (-w - 1.0, -116.0)]
    b.prism("y", band + [(x + 2.5, z) for x, z in band[::-1]], -14.0, 14.0, mat="strap")
    return b.to_object(BOX)


BASE = {"steel": (46, 47, 49), "metal": (56, 57, 60), "dark": (24, 24, 25), "wood": (168, 74, 30),
        "grip": (178, 66, 30), "box": (84, 92, 46), "strap": (150, 138, 96),
        "brass": (150, 120, 64), "copper": (146, 90, 56), "link": (48, 48, 50)}   # the box: olive steel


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
    L, H = L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    right = n[..., 0] < -0.6
    wood = mat == MATS.index("wood")
    # laminated birch: the grain along the stock with the plies' bands, lacquered
    grain = kit.vnoise(p * np.array([3.0, 0.12, 3.0]), 1.0, 11) * 0.6 + kit.vnoise(p * np.array([2.0, 0.3, 2.0]),
                                                                                  0.6, 12) * 0.4
    col[wood] *= (0.74 + 0.48 * grain[wood])[..., None]
    col[wood & (np.mod(p[..., 0] + 0.3 * p[..., 2], 3.2) < 0.5) & ~side] *= 0.82
    grip = mat == MATS.index("grip")
    col[grip & side & (H < 22.0) & (H > -50.0) & (np.mod(H + L * 0.4, 2.4) < 0.9)] *= 0.72        # the checkering
    steel = (mat == MATS.index("steel")) | (mat == MATS.index("metal"))
    if kind == "body":
        # the flash hider's slots, the charging handle's slot, the feed opening, the receiver's rivets and ribs
        col[steel & side & (np.abs(H - BORE) < 6.0) & (L > 3.0) & (L < 22.0) & (np.mod(np.degrees(np.arctan2(
            p[..., 0], H - BORE)), 60.0) < 20.0)] = 8
        col[steel & right & (L > 690.0) & (L < 850.0) & (np.abs(H - 73.5) < 3.2)] = 12      # pass 1: g_top.png
        col[steel & right & (L > 606.0) & (L < 635.0) & (H > 58.0) & (H < 102.0) & (np.mod(H, 6.0) < 2.0)] *= 0.55
        col[steel & side & (np.abs(H - 100.0) < 0.7) & (L > 556.0) & (L < 866.0)] *= 0.5
        col[steel & right & (L > 592.0) & (L < 648.0) & (H > 96.0) & (H < 118.0)] = 14
        for rL in (540.0, 600.0, 650.0, 720.0, 760.0, 800.0, 845.0, 875.0):
            for rH in (64.0, 92.0):
                col[steel & side & (np.hypot(L - rL, H - rH) < 3.0)] += 18
        col[steel & side & (np.abs(H - 122.0) < 0.7) & (L > 600.0) & (L < 860.0)] *= 0.55
    if kind == "box":
        bx = mat == MATS.index("box")
        Hb = p[..., 2] + BOX_TOP[1]                                      # the box bakes in its own frame
        col[bx & (np.abs(Hb - 25.0) < 0.8)] *= 0.55                                   # the lid's seam
        x = p[..., 0]
        col[bx & (n[..., 2] > 0.6) & (Hb > 36.0) & (x > HOLE[0] + 1.0) & (x < HOLE[1]) & (np.abs(p[..., 1]) < 39.0)] = 12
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
    pts = {
        "muzzle": {"offset": gp(0.0, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(48.0, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(BOX_TOP[0], BOX_TOP[1], BOX_X), "rotate": ZERO},
        "belt": {"offset": ZERO, "rotate": ZERO},
        "rail_up": {"offset": ZERO, "rotate": ZERO},
        "scope": {"offset": gp(sum(MOUNT_L) / 2.0, SCOPE_H), "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "%s, origin at the middle of its top, hung on the bracket under the feed" % BOX,
        "bipod": "PKM_BIPOD_FOLDED / _DEPLOYED in the gun's space, drawn at the origin (as the RPD's)",
        "belt": "762x54_PKM_1..9 (in the box's FBX) in the gun's space, drawn at the origin (as the M249's)",
    }
    pts["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K}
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
    body = build_body()
    bip_f, bip_d = build_bipod(False), build_bipod(True)
    box = build_box()
    rounds = [build_round(i + 1, x, H) for i, (x, H) in enumerate(BELT)]
    mount = build_mount()
    parts = [body, bip_f, bip_d, mount]
    kit.unwrap(parts, 0.003)
    kit.unwrap([box] + rounds, 0.008)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(parts, ["body", "bipod", "bipod", "bipod"], 512, os.path.join(TEX_DIR, "PKM.png"))
    texture([box] + rounds, ["box"] + ["round"] * len(rounds), 256, os.path.join(TEX_DIR, BOX + ".png"))
    bounds = {o.name: kit.bounds_of(o) for o in parts + [box] + rounds}
    pts = points(bounds)
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export(parts, FBX_GUN)
    kit.export([box] + rounds, FBX_BOX)
    for name, bd in bounds.items():
        print("%-24s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
