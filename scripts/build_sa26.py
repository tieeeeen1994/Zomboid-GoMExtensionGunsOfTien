"""Sa vz. 26 and vz. 24 submachine gun models and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_sa26.py -- [--size 1024] [--samples 48]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_SA26.fbx            SA26_BODY, SA26_BOLT, SA26_STOCK_DEPLOYED,
                                                               SA26_STOCK_FOLDED
    M/models_X/weapons/magazines/GunsOfTien_SA26_magazines.fbx 762x25Magazine32_SA26
    M/textures/weapons/GunsOfTien/SA26.png                      512
    M/models_X/weapons/firearms/GunsOfTien_SA24.fbx            SA24_BODY (the same receiver with the wooden stock)
    M/textures/weapons/GunsOfTien/SA24.png                      512
    M/textures/weapons/GunsOfTien/762x25Magazine32_SA26.png     128
    scripts/sa26_points.json                                   attachment points (game space)

Czechoslovakia's 7.62x25mm samopal vz. 26 of 1951 (user, 2026-12-07: "let's add more tokarev and makarov chambered
guns", both Sa guns picked; the wooden-stocked vz. 24 follows on this receiver), main mod: the 38 mm receiver tube
with its knurled rear cap, the barrel nut and its latch, the hooped front sight, the four-position rear sight on
its saddle, the cocking handle on the top left, the ejection port on the upper right, the brown plastic frame and
ribbed forend, the trigger in its strip guard with the safety block behind it, the grip that is the magazine
housing, leaning forward 5 degrees as the 7.62mm guns' does (the 9mm vz. 23 / 25 stand it square), the 32-round
magazine, the stock's grey hinge block and the folding stock on the gun's left: a channel arm and the slotted butt
plate that hangs under the muzzle as a foregrip when folded.

Measured on references/sa26/search/samopal_vz_26_top_view/02.jpg (a vz. 26 on orange, right side, stock open,
2560 px): the muzzle at x 2355, the bore at y 634.5, 3.308 px a mm from the 445 mm folded length (muzzle to the rear
cap, 1472 px). The tube then comes to 38.1 mm (1.5 in) and the open gun to 664 mm: the 686 mm the sources give is
the wooden-stocked gun's (the Prague museum's vz. 24 photo has the cap at 0.656 of its length, 450 of 686).
Profiles in (L, H) mm: L back from the muzzle, H up with the bore at 100, read off 5 mm grids (scripts/photo_grid.py
... 2355 634.5 3.308 ... --flip; references/sa26/grids/g_*.png). Widths from the top view raw/mz_002.jpg and the 3/4
views (docs/tok_mak_coverage.md): the stock folds along the LEFT side (raw/mz_004.jpg), the port is on the right.
Guesses, named: the frame 38, grip 29 and magazine 22.5 wide, the butt plate 12 thick.

The vz. 24 (SA24_BODY) is the same receiver, frame and block under the tube's rear (the Prague museum's photo shows
the block on the wooden-stocked gun too: the stock butts against its back) without the hinge pin, with the wooden
stock, its through bolt, the sling slot with its bar and the steel butt plate. Read off
references/sa26/search/samopal_vz_24_wooden_stock/02.jpg (left side, 1201 px, 1.704 px a mm from its 686 mm) on
references/sa26/grids/v24_stock.png and v24_socket.png, moved 3 mm back to sit against this model's block (that
photo's receiver reads 1.5 % longer than the measuring photo's: the gun then comes to 682 mm). Guesses, named: the
stock 34 mm wide and its right side, top and rear, which no photo shows (built as the left mirrored).
"""

import sys as _sys
_sys.dont_write_bytecode = True
import json
import math
import os
import sys

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
import build_mp7 as kit  # noqa: E402
from mathutils import Matrix  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_SA26.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_SA26_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "sa26_points.json")
MAG = "762x25Magazine32_SA26"

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "dark", "mag", "brown", "block", "bolt", "wood"]
kit.MATS[:] = MATS

BORE = 100.0
R_TUBE, R_CAP, R_BARREL = 19.2, 21.5, 5.75
REAR = 445.5                                # the rear cap's dome
TUBE_REAR, TUBE_FRONT = 420.0, 103.0
TRIGGER_L = 262.0
L0, H0 = 335.6, 67.5                        # the rear-top of the grip: both guns are held like the Uzi (user, 2026-12-08:
                                            # "Both Sa held like Uzi"), built upright and turned at export (build_uzi.py)
LEAN = math.radians(5.0)                    # the grip and magazine lean forward going down
FRAME_HALF, FOREND_HALF, GRIP_HALF, HOUSING_HALF, MAG_HALF = 19.0, 17.0, 14.5, 12.6, 11.25
PORT = (322.0, 281.0, 18.0, 82.0)           # ejection port, upper right: L rear, L front, angles from level (degrees)
BOLT_TRAVEL = 20.0
PIN = (372.0, 72.0, 19.5)                   # the stock's hinge pin: L, H, x (the gun's left)
ARM_X_OPEN, ARM_X_FOLDED, ARM_HALF = 17.0, 24.0, 2.5
PLATE_BOLT = (649.5, 28.0)                  # the butt plate's bolt, stock open
FOLD_H, FOLD_RISE = 81.5, 3.5 / 277.5       # folded, the arm lies beside the frame's strip: H at the pin, rise toward
                                            # the muzzle (raw/mz_004.jpg: its middle 45 mm over the guard's bottom)
OPEN_DROP = (PIN[1] - PLATE_BOLT[1]) / (PLATE_BOLT[0] - PIN[0])
PLATE_HANG = math.radians(8.0)              # folded, the plate hangs with its end 8 degrees toward the muzzle
PLATE_HALF = 6.0
MAG_TOP = (303.2, 84.0)                     # the middle of the magazine's top, up in the housing
MAG_DEPTH, MAG_SPINE, MAG_LEN = 37.0, 2.5, 190.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)] from the rear forward."""
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def arc_band(b, La, Lb, r_in, r_out, a0, a1, H=BORE, steps=10, mat="steel", bevel=0.4, left=False):
    """A curved plate round the bore from angle a0 to a1 (degrees up from level, on the right; left=True mirrors),
    from L La (rear) to Lb (front)."""
    s = 1.0 if left else -1.0
    out = [(s * r_out * math.cos(math.radians(a0 + (a1 - a0) * i / steps)),
            H - H0 + r_out * math.sin(math.radians(a0 + (a1 - a0) * i / steps))) for i in range(steps + 1)]
    inn = [(s * r_in * math.cos(math.radians(a0 + (a1 - a0) * i / steps)),
            H - H0 + r_in * math.sin(math.radians(a0 + (a1 - a0) * i / steps))) for i in range(steps + 1)]
    b.prism("y", out + inn[::-1], L0 - La, L0 - Lb, mat=mat, bevel=bevel)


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


# Every profile below is read off the measuring photo's grids (references/sa26/grids/g_*.png).
FRAME_TOP = [(105, 90.5), (105, 80), (338, 80), (338, 90.5)]                  # the frame's strip under the tube
FOREND = [(116, 81), (116, 55), (118, 51.5), (219, 51.5), (221, 53.5), (221, 81)]
FRONT_PLATE = [(114.5, 80.5), (114.5, 58), (116, 56.5), (131.5, 56.5), (131.5, 80.5)]   # the loader's bracket (right)
FOREND_LEFT = [(105, 81), (105, 63), (107.5, 56.5), (112, 52.8), (118, 51.5), (131, 51.5), (131, 81)]
FRONT_BLOCK = [(105, 80.5), (105, 73.5), (115, 73.5), (115, 80.5)]
HOUSING_TOP = [(218, 81), (218, 51.6), (225.5, 51), (226.5, 62), (229, 66), (235, 67.5), (279, 67.5), (283, 69.5),
               (300, 67.2), (334, 65.6), (336, 63.4), (339, 63.4), (339, 81)]      # its rear end inside the block
LOADER = [(131, 80.2), (131, 60), (133.5, 56), (219.5, 56), (219.5, 80.2)]      # the clip loader's steel plate (right)
# the guard's rear leg lies on the housing's front face and runs up into the frame (references/sa26/grids/
# guard_housing_5x.png; user, 2026-12-08: "how about the Sa trigger guard?" - it ended 3.5 mm short, in mid-air)
GUARD = [(225.5, 52), (227, 46.5), (230, 42), (235, 39.5), (241, 38.8), (262, 39.0), (268, 39.2), (271.0, 40.2),
         (273.0, 41.8), (274.5, 43.6), (275.7, 45.4), (276.3, 47.2), (277.3, 51), (277.9, 56), (278.1, 62),
         (278.1, 68.5)]            # the leg's middle = the photo's inner edge by row (scripts/gap_scan.py's rows) + 0.65
# the trigger: a crescent of even width, its middle behind its top and its tip (read at 6x: references/sa26/grids/trigger_6x_pass4.jpg)
TRIGGER = [(264.7, 68.5), (266.3, 61.5), (267.1, 56.0), (266.3, 50.6), (263.0, 45.2), (259.2, 42.4), (257.0, 42.0),
           (256.4, 42.9), (257.6, 43.8), (260.9, 47.9), (262.8, 52.8), (263.0, 57.1), (261.9, 61.5), (259.8, 68.5)]
SAFETY = [(265.6, 68.5), (265.8, 61), (267.5, 58.6), (275.5, 58.2), (278.0, 60.2), (278.2, 68.5)]     # from the trigger to the guard's leg
# the housing's front: upright, with a step forward at the guard's foot (not one slanted line, as first built).
# Its top runs up into the frame (underside H 67.2-69.5 here): at 66 the magazine's lighter top and a hole showed
# between housing and frame (user, 2026-12-08: "cover the whole thing with the darker one")
MAG_HOUSING = [(278.6, 72), (278.4, 58), (277.3, 51), (276.3, 47.2), (275.0, 44.4), (274.4, 42.5), (274.4, 39.6),
               (274.6, 20), (275.0, 0), (275.2, -8.0),    # under the guard's leg the front follows the leg: no slit
               (291.5, -8.5), (299.5, 66), (299.5, 72)]
GRIP = [(297.2, 67.5), (335.6, 67.5), (335.2, 63.5), (333.2, 55), (330.8, 46), (329.2, 40.5), (328, 35), (327.2, 28), (328, 21),
        (331, 18), (335, 16.5), (336.6, 10), (336.6, 2), (334.5, -4), (329.5, -9.2), (322, -11.5), (306, -12.6),
        (291.5, -12), (290, -8)]
GRIP_CATCH = [(326.2, 36.5), (329.4, 36), (331, 18.8), (327.6, 18)]
HINGE_TOP = [(337, 93), (337, 80), (376, 80), (376, 93)]
# the block's front lies on the housing's rear (photo: L 338, no gap; first built at 340 against a housing that
# ended at 338: daylight between them; user, 2026-12-08: "join this together as well")
HINGE_BLOCK = [(337, 81), (337, 63.6), (373, 61), (375, 62.2), (375, 81)]
REAR_BASE = [(353.5, 109), (353.5, 119.5), (355, 121.2), (368, 123.6), (373, 126), (376, 126), (377.5, 123.5),
             (377.5, 109)]
REAR_LEAF = [(373.5, 125.8), (374, 131.8), (370, 131.8), (361, 129.2), (356.5, 127.3), (355.6, 125), (357, 121.8)]
HANDLE = [(221.5, 118), (221.8, 124), (223.8, 133.4), (228.4, 134), (229, 125), (229, 118)]
# the front sight's hoop: a steel strip bent into an upside-down U across the front cap, its two legs straight and
# its top round (the measuring photo's columns, scripts/sa26_edges.py: the top at H 134 from L 88 to 102, square
# ends; the muzzle close-up search/..._muzzle_front_view_barrel_nut/19.jpg): L rear, L front, the round top's
# centre H, outer radius, thick, the legs' feet
HOOP = (103.5, 85.7, 121.5, 12.6, 2.4, 107.5)
# the stock's arm, 12.7 mm tall all along: two rails with a sunk web between them on both faces (the measuring
# photo and the museum's left side), bending down behind the rear cap. Its top edge, read by column.
ARM_TOP = [(376, 77.3), (416, 73.2), (440, 70.6), (452, 69.0), (500, 60.2), (548, 51.5), (596, 42.7), (620, 38.5),
           (636, 37.4)]
ARM_TALL, ARM_RAIL, ARM_WEB = 12.7, 2.6, 0.9
# the butt plate, read by row and column: a flat top with a notch at its rear corner and a low tab on it, the
# front edge straight, the rear one a little hollow
PLATE = [(663.3, 35.5), (659.4, 35.5), (659.2, 39.0), (657.6, 41.0), (653.4, 41.6), (652.3, 43.6), (651.2, 44.5),
         (646.2, 44.5), (644.8, 43.2), (643.4, 41.8), (640, 40.9), (637, 39.3), (634.2, 37.2), (632.2, 33),
         (631.2, 18), (630.9, 0), (630.3, -12), (630.0, -24), (630.3, -36), (631, -42), (632.6, -45.6), (636, -47.9),
         (644, -48.9), (652, -48.5), (656.5, -47.4), (659.8, -45), (661.4, -41), (661.4, -36), (660.8, -24),
         (660.5, -12), (660.8, 0), (661.4, 12), (662.6, 24), (663.2, 30)]
# the vz. 24's wooden stock (left side, the museum photo): top under the tube and cap, the comb, the wood's end at
# the butt plate, the belly back up to the block. Its top runs 3 mm up into the tube (underside H 81): the photo's
# wood lies tight against the tube and cap, and at 78.5 daylight showed between stock and gun (user, 2026-12-08)
WOOD = [(373, 84), (424, 84), (428.5, 80.5), (431, 75.2), (434, 73.5), (443, 69), (450, 66), (458, 63.8), (465, 62.4),
        (480, 61.3), (495, 60.1), (510, 58.9), (525, 57.8), (555, 56.2), (600, 54.3), (630, 52.7), (673.2, 50.2), (663.7, -68.5), (645, -61.7), (600, -41.7), (540, -15.9), (480, 9.3), (420, 35.2),
        (384, 51.0), (377.2, 55.4), (375.7, 58.5), (375.3, 60.5), (373, 62.5)]       # the belly by its bright edge: the shadow under it is not stock
WOOD_PLATE = [(673.2, 50.6), (679, 49.6), (681.6, 47.5), (682.2, 44), (680.9, 30), (676.2, 0), (673.8, -30),
              (672.1, -55), (671.0, -66), (669.5, -69.3), (663.7, -69.3)]
# the sling's mortise, painted (blind: the photo shows its dark floor, not the wall behind the gun): the deep
# pocket, the bar across it, the shallow bed behind the bar; each L, L, H, H
SLING_SLOT = (614.0, 643.6, -10.2, 18.5)
SLING_BAR = (643.6, 646.8, -15.0, 21.0)
SLING_BED = (646.8, 667.0, -13.0, 14.7)
WOOD_BOLT = (408.0, 59.5, 8.5)                                                  # the through bolt's head: L, H, radius
WOOD_HALF = 17.0
SLOTS = [14.4, 5.7, -2.9, -11.7, -20.0, -28.8, -37.7]


def slot(c, taper):
    """One of the butt plate's slots: 17.8 x 3.6 mm with round ends."""
    a, z, r = 638.6 - taper + 1.8, 656.4 - taper - 1.8, 1.8
    right = [(z + r * math.sin(math.radians(t)), c + r * math.cos(math.radians(t))) for t in range(0, 181, 36)]
    left = [(a - r * math.sin(math.radians(t)), c - r * math.cos(math.radians(t))) for t in range(0, 181, 36)]
    return right + left


def build_body(name="SA26_BODY", wooden=False):
    b = kit.Builder()
    # the receiver tube, its knurled rear cap, the barrel nut's band and latch, the front cap, the barrel
    lathe_y(b, BORE, [(TUBE_REAR + 0.5, 0.0), (TUBE_REAR + 0.5, R_TUBE), (TUBE_FRONT, R_TUBE), (TUBE_FRONT, 0.0)], seg=32)
    lathe_y(b, BORE, [(REAR, 0.0), (REAR, 14.0), (444.5, 17.5), (442.5, 20.3), (440.0, R_CAP), (421.5, R_CAP),
                      (421.0, R_CAP + 1.0), (419.5, R_CAP + 1.0), (419.5, 0.0)], seg=32)
    for ra, rf in ((115.5, 110.0), (105.8, 103.2)):
        lathe_y(b, BORE, [(ra, 0.0), (ra, R_TUBE + 0.2), (ra - 0.5, R_TUBE + 0.7), (rf + 0.5, R_TUBE + 0.7),
                          (rf, R_TUBE + 0.2), (rf, 0.0)], seg=32)
    b.lathe("x", (0.0, L0 - 112.6, 108.6 - H0), [(-R_TUBE - 2.4, 0.0), (-R_TUBE - 2.4, 1.8), (-R_TUBE - 1.6, 2.6),
                                                  (-R_TUBE + 2.0, 2.6), (-R_TUBE + 2.0, 0.0)], seg=10, mat="metal")
    # ahead of the tube: a shoulder down to the collar the hoop stands on, then the nut's flange (the flange's top at
    # H 115.6 in the measuring photo; the collar lower than the tube in the muzzle close-up, the hoop's wall down to H 113.5)
    lathe_y(b, BORE, [(103.6, 0.0), (103.6, 18.6), (102.4, 16.6), (101.2, 14.9), (100.2, 14.4), (86.2, 14.4),
                      (85.6, 15.6), (80.6, 15.6), (79.4, 14.6), (78.4, 12.6), (77.0, 10.7), (76.2, 7.0), (75.5, 6.2),
                      (75.5, 0.0)], seg=28)
    lathe_y(b, BORE, [(76.5, 0.0), (76.5, 5.2), (70.5, 5.2), (70.5, 0.0)], seg=18, mat="metal")
    lathe_y(b, BORE, [(71.0, 0.0), (71.0, R_BARREL), (1.0, R_BARREL), (0.0, R_BARREL - 1.0), (0.0, 0.0)], seg=18,
            mat="metal")
    slab(b, [(81.0, 87.0), (77.6, 87.0), (77.6, 83.8), (81.0, 83.8)], half=2.6, bevel=0.6)      # the cap's lug
    # the front sight: a hoop across the tube round the post
    hr, hf, hH, ro, th, foot = HOOP

    def u_bend(r, n=16):
        return [(r * math.cos(math.radians(180.0 * i / n)), hH - H0 + r * math.sin(math.radians(180.0 * i / n)))
                for i in range(n + 1)]
    b.prism("y", [(ro, foot - H0)] + u_bend(ro) + [(-ro, foot - H0), (th - ro, foot - H0)] + u_bend(ro - th)[::-1]
            + [(ro - th, foot - H0)], L0 - hr, L0 - hf, mat="steel", bevel=0.7)
    slab(b, [(97, 118), (97, 128.5), (94, 128.5), (94, 118)], half=1.1, bevel=0.3, mat="metal")
    # the rear sight: its saddle on the tube and the four-position leaf
    slab(b, REAR_BASE, half=11.5, bevel=2.0, res=1)
    for left in (False, True):                 # the saddle's skirts round the tube, down to H 108
        arc_band(b, 377.5, 353.5, R_TUBE - 0.3, R_TUBE + 1.9, 25.0, 62.0, steps=5, bevel=0.6, left=left)
    slab(b, REAR_LEAF, half=7.0, bevel=0.8, mat="metal")
    # the cocking handle on the top left
    slab(b, HANDLE, half=3.2, bevel=0.8, mat="metal", x0=6.0)
    # the frame: its strip under the tube, the ribbed forend with its steel front plate, the trigger housing
    slab(b, FRAME_TOP, half=FRAME_HALF, bevel=1.2, res=1, mat="brown")
    slab(b, FOREND, half=FOREND_HALF, bevel=3.0, res=2, mat="brown")
    slab(b, FRONT_PLATE, half=(FOREND_HALF + 0.6) / 2, bevel=1.0, res=0, x0=-(FOREND_HALF + 0.6) / 2)
    slab(b, FOREND_LEFT, half=FOREND_HALF / 2, bevel=3.0, res=2, mat="brown", x0=FOREND_HALF / 2)
    slab(b, LOADER, half=0.9, bevel=0.5, res=0, mat="dark", x0=-(FOREND_HALF + 0.3))
    slab(b, FRONT_BLOCK, half=FRAME_HALF, bevel=1.0, res=0, mat="brown")
    slab(b, HOUSING_TOP, half=15.5, bevel=1.5, res=1, mat="brown")
    outer, inner = band(smooth(GUARD, 3), 1.3)
    b.strip(outer, inner, -4.6, 4.6, mat="metal")
    slab(b, TRIGGER, half=2.6, bevel=0.9, res=1, mat="metal")
    slab(b, SAFETY, half=5.2, bevel=1.6, res=1, mat="bolt")
    # the grip: the steel magazine housing at its front, the ribbed plastic round it, the catch on its back
    slab(b, MAG_HOUSING, half=HOUSING_HALF, bevel=1.2, res=0, mat="dark")
    slab(b, GRIP, half=GRIP_HALF, bevel=4.0, res=2, mat="brown")
    slab(b, GRIP_CATCH, half=3.0, bevel=0.6, mat="metal")
    # the stock's hinge block under the tube's rear, its pin on the left
    slab(b, HINGE_TOP, half=R_TUBE + 1.2, bevel=1.2, res=0, mat="block")
    slab(b, HINGE_BLOCK, half=16.5, bevel=1.2, res=0, mat="block")
    if wooden:
        slab(b, WOOD, half=WOOD_HALF, bevel=5.0, res=2, mat="wood")
        slab(b, WOOD_PLATE, half=WOOD_HALF + 0.5, bevel=1.6, res=1, mat="steel")
        bL, bH, br = WOOD_BOLT
        b.lathe("x", (0.0, L0 - bL, bH - H0), [(-WOOD_HALF - 0.6, 0.0), (-WOOD_HALF - 0.6, br), (WOOD_HALF + 0.6, br),
                                                (WOOD_HALF + 0.6, 0.0)], seg=14, mat="metal")
    else:
        pL, pH, px = PIN
        b.lathe("z", (px, L0 - pL, 0.0), [(61.0 - H0, 0.0), (61.0 - H0, 3.2), (82.0 - H0, 3.2), (82.0 - H0, 0.0)],
                seg=10, mat="metal")
        b.box(16.0, px + 3.4, L0 - 376.0, L0 - 366.0, 63.0 - H0, 80.0 - H0, mat="block", bevel=0.8)
    return b.to_object(name)


def build_bolt():
    """The bolt's side in the ejection port's front half; `bolt_fired` slides it back over the rear half (the
    Uzi's way: the port is painted as the open chamber)."""
    b = kit.Builder()
    rear, front, a0, a1 = PORT
    arc_band(b, front + BOLT_TRAVEL, front + 0.4, R_TUBE - 0.6, R_TUBE + 0.25, a0 + 2.0, a1 - 2.0, mat="bolt",
             bevel=0.0)
    return b.to_object("SA26_BOLT")


def folded(L, H):
    """A stock point swung forward about the hinge pin: the arm then runs along the left side, rising 1.1 degrees."""
    s = L - PIN[0]
    h = H - (PIN[1] - s * OPEN_DROP)
    return PIN[0] - s, FOLD_H + s * FOLD_RISE + h


def hanging(L, H):
    """A butt plate point with the stock folded: mirrored with the arm, then swung about its bolt to hang."""
    bL, bH = PLATE_BOLT
    a, d = -(L - bL), H - bH
    fL, fH = folded(bL, bH)
    c, s = math.cos(PLATE_HANG), math.sin(PLATE_HANG)
    return fL + a * c + d * s, fH + d * c - a * s


def build_stock(name, fold):
    b = kit.Builder()
    def rail(d0, d1):
        return [(L, H - d0) for L, H in ARM_TOP] + [(L, H - d1) for L, H in ARM_TOP][::-1]
    arm = [(rail(0.0, ARM_RAIL), ARM_HALF), (rail(ARM_TALL - ARM_RAIL, ARM_TALL), ARM_HALF),
           (rail(ARM_RAIL - 0.4, ARM_TALL - ARM_RAIL + 0.4), ARM_WEB)]
    plate = PLATE
    slots = [slot(c, 0.03 * (SLOTS[0] - c)) for c in SLOTS]
    bolt = PLATE_BOLT
    x_arm = ARM_X_OPEN
    if fold:
        arm = [([folded(L, H) for L, H in o][::-1], half) for o, half in arm]
        plate = [hanging(L, H) for L, H in plate][::-1]
        slots = [[hanging(L, H) for L, H in s][::-1] for s in slots]
        bolt = folded(*bolt)
        x_arm = ARM_X_FOLDED
    for outline, half in arm:
        slab(b, outline, half=half, bevel=0.6 if half > 1.0 else 0.0, res=0, mat="steel", x0=x_arm)
    slab(b, plate, slots, half=PLATE_HALF, bevel=0.8, res=0, mat="steel", x0=x_arm)
    c = (0.0, L0 - bolt[0], bolt[1] - H0)
    b.lathe("x", c, [(x_arm - PLATE_HALF - 0.8, 0.0), (x_arm - PLATE_HALF - 0.8, 7.0), (x_arm + PLATE_HALF + 0.8, 7.0),
                     (x_arm + PLATE_HALF + 0.8, 0.0)], seg=14, mat="metal")                 # the washers
    b.lathe("x", c, [(x_arm - PLATE_HALF - 3.2, 0.0), (x_arm - PLATE_HALF - 3.2, 4.6), (x_arm + PLATE_HALF + 3.2, 4.6),
                     (x_arm + PLATE_HALF + 3.2, 0.0)], seg=6, mat="metal")                  # the bolt's hex ends
    return b.to_object(name)


def lean(points):
    """Magazine-frame (d forward, n down the magazine) -> its own (y, z): the top's middle at the origin, the
    body running down and LEAN forward."""
    c, s = math.cos(LEAN), math.sin(LEAN)
    return [(d * c + n * s, -n * c + d * s) for d, n in points]


def build_magazine():
    """The 32-round box in its own frame: origin at the middle of its top, leaning as it sits in the grip."""
    b = kit.Builder()
    d, n = MAG_DEPTH / 2, MAG_LEN
    kit.slab(b, lean([(-d, 0.0), (d, 0.0), (d, n - 3.0), (-d, n - 3.0)]), (), MAG_HALF, 1.2, 1, "mag", 0.0)
    kit.slab(b, lean([(-d - MAG_SPINE, 8.0), (-d + 2.0, 8.0), (-d + 2.0, n - 3.0), (-d - MAG_SPINE, n - 3.0)]), (),
             MAG_HALF - 4.0, 1.0, 0, "mag", 0.0)
    kit.slab(b, lean([(-d - MAG_SPINE - 0.8, n - 4.0), (d + 0.8, n - 4.0), (d + 0.8, n), (-d - MAG_SPINE - 0.8, n)]),
             (), MAG_HALF + 0.7, 0.7, 0, "mag", 0.0)
    return b.to_object(MAG)


BASE = {"steel": (80, 85, 90), "metal": (60, 62, 64), "dark": (70, 72, 74), "mag": (98, 97, 90),
        "brown": (108, 62, 40), "block": (116, 117, 114), "bolt": (150, 147, 138), "wood": (160, 104, 44)}


def common(maps, col, mat):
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
    if kind == "body":
        steel = mat == MATS.index("steel")
        brown = mat == MATS.index("brown")
        metal = mat == MATS.index("metal")
        rr = np.hypot(x, H - BORE)
        ang = np.degrees(np.arctan2(H - BORE, -x))          # up from level, on the right side
        # the rear cap's knurled band, the bore, the barrel nut's band
        col[steel & (L > 434.0) & (L < 440.2) & (rr > R_CAP - 0.6) & (np.mod(np.degrees(np.arctan2(H - BORE, x)), 7.5) < 3.4)] *= 0.5
        col[steel & (L > 434.0) & (L < 440.2) & (rr > R_CAP - 0.6)] *= 1.35
        col[metal & side & (L > 355.5) & (L < 374.0) & (H > 122.0) & (np.mod(L, 2.2) < 0.9)] *= 0.55      # the rear sight's ribs
        col[metal & (rr < 3.9) & (L < 1.6)] = 8
        col[steel & (L > 103.5) & (L < 115.5) & (rr > R_TUBE + 0.5)] *= 1.12
        # the ejection port on the upper right, open on the chamber; the cocking slot along the top left
        pr, pf, a0, a1 = PORT
        port = steel & (rr > R_TUBE - 0.5) & (rr < R_TUBE + 0.3) & (L > pf) & (L < pr) & (ang > a0) & (ang < a1)
        ends = np.minimum(L - pf, pr - L)
        col[port & ((ends > 6.0) | (np.abs(ang - (a0 + a1) / 2) < (a1 - a0) / 2 - (6.0 - ends) * 2.2))] = (20, 17, 14)
        lang = np.degrees(np.arctan2(x, H - BORE))          # round from the top toward the left
        slot_ = steel & (rr > R_TUBE - 0.5) & (rr < R_TUBE + 0.3) & (L > 229.0) & (L < 318.0) & (np.abs(lang - 17.0) < 5.0)
        col[slot_] = (24, 22, 20)
        col[steel & (rr > R_TUBE - 0.5) & (rr < R_TUBE + 0.3) & (L > 318.0) & (L < 327.0) & (lang > 12.0) & (lang < 34.0)] = (24, 22, 20)
        # the grip's ribs, the forend's two grooves and its screw, the frame's parting line
        gL = L + (H - 63.5) * math.tan(LEAN)                 # along the grip's lean
        grip = brown & side & (H < 63.2) & (gL > 297.0)
        col[grip & (np.mod(H + 0.03 * (gL - 300.0), 3.3) < 1.3)] *= 0.42
        col[grip & (np.mod(H + 0.03 * (gL - 300.0), 3.3) > 2.3)] *= 1.3
        dark = mat == MATS.index("dark")
        load = dark & side & (x < -FOREND_HALF) & (L > 131.0) & (L < 220.0)
        for gh in (73.0, 62.6):
            col[load & (np.abs(H - gh) < 0.8)] *= 0.45
            col[load & (np.abs(H - gh - 1.4) < 0.6)] *= 1.3
        col[load & (np.abs(H - 77.0) < 0.4)] *= 1.25
        d = np.hypot(L - 194.0, H - 68.0)
        col[load & (d < 3.4)] = (96, 95, 90)
        col[load & (np.abs(d - 3.4) < 0.5)] = (26, 26, 26)
        col[load & (d < 3.0) & (np.abs((L - 194.0) + (H - 68.0) * 0.4) < 0.55)] = (22, 22, 22)
        fore = brown & side & (x > 0) & (L > 112.0) & (L < 216.0) & (H < 80.0)       # the left side's long groove
        gd = np.hypot(np.clip(np.abs(L - 164.0) - 44.0, 0, None), H - 70.5)
        col[fore & (gd < 1.6)] *= 0.7
        col[fore & (gd >= 1.6) & (gd < 2.8) & (H < 70.5)] *= 1.15
        bolt_m = mat == MATS.index("bolt")
        col[bolt_m & (x > 4.0) & (n[..., 0] > 0.6)] = (150, 34, 26)                  # the safety's red face (left)
        col[brown & side & (np.abs(H - 84.8) < 0.5) & (L > 106.0) & (L < 337.0)] *= 0.6
        col[brown] *= (0.82 + 0.36 * kit.vnoise(p, 3.0, 9))[brown][..., None]      # mottled bakelite
        # the front plate's sling hole, the hinge block's edge, the rear sight's notch, the tube's vent slot
        d = np.hypot(L - 118.8, H - 66.6)
        col[steel & side & (L < 131.0) & (L > 113.0) & (H < 81.0) & (d < 2.5)] = 10
        col[metal & (np.abs(n[..., 1]) > 0.6) & (L > 354.0) & (L < 374.5) & (np.abs(x) < 1.1) & (H > 128.2)] = 12
        col[steel & (x < 0) & (rr > R_TUBE - 0.5) & (rr < R_TUBE + 0.3) & (L > 385.0) & (L < 396.5) & (np.abs(H - 87.0) < 0.8)] = 14
        col[steel & (L > 419.0) & (L < 422.5) & (rr > R_CAP - 0.5) & (np.abs(H - 101.0) < 5.0) & (x < 0)] *= 1.5
        # the vz. 24's stock: grain along it, the bolt head's slot, the sling bed behind the bar
        wood = mat == MATS.index("wood")
        if wood.any():
            q = p * np.array([1.0, 0.1, 0.6], np.float32)
            grain = kit.vnoise(q, 1.1, 11) * 0.6 + kit.vnoise(q, 0.45, 12) * 0.4
            col[wood] *= (0.72 + 0.56 * grain)[wood][..., None]
            col[wood & (kit.vnoise(q, 0.3, 13) > 0.78)] *= 1.25           # light flecks
            bL, bH, br = WOOD_BOLT
            d = np.hypot(L - bL, H - bH)
            col[metal & side & (d < br) & (np.abs(H - bH) < 0.8)] = 20
            col[metal & side & (d < br)] *= 1.25
            for (b0, b1, h0, h1), shade in ((SLING_BED, 0.5), (SLING_SLOT, 0.22)):
                col[wood & side & (L > b0) & (L < b1) & (H > h0) & (H < h1)] *= shade
            b0, b1, h0, h1 = SLING_BAR
            col[wood & side & (L > b0) & (L < b1) & (H > h0) & (H < h1)] = (70, 72, 74)
    elif kind == "stock":
        st = mat == MATS.index("steel")
        col[st] *= (0.9 + 0.2 * kit.vnoise(p, 8.0, 7))[st][..., None]
    elif kind == "bolt":
        col *= 0.72
    elif kind == "mag":
        ms = mat == MATS.index("mag")
        col[ms & side & (np.abs(np.abs(p[..., 1] - p[..., 2] * math.tan(LEAN)) - 6.0) < 0.9)] *= 0.72   # two pressed ribs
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
        "magazine": {"offset": gp(*MAG_TOP), "rotate": ZERO},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
    }
    # held like a pistol (build_uzi.py): everything turned with the gun, the upright magazine gets TURN, GoM's
    # MP5K / MAC-10 floor pose, and on the back (Rifle On Back) its own points turn it upright again
    pts = {k: kit.turned(v) for k, v in pts.items()}
    pts["magazine"]["rotate"] = list(kit.TURN)
    pts["world"] = {"offset": [round(-0.025 * K / 0.00072, 4), 0.0, 0.0], "rotate": ZERO}   # scaled from GoM's 0.72 SMGs
    for name in ("rifle_back", "rifle_back_bag"):
        pts[name] = {"offset": [0.0, 0.0, 0.0], "rotate": list(kit.TURN)}
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle; held like a pistol, so modelled upside down as GoM's "
                 "MP5K / MAC-10 and our Uzi: +Z the gun's BOTTOM, +X its RIGHT; origin = the rear-top of the grip "
                 "(photo L %.1f, H %.1f)" % (L0, H0),
        "rifle_back": "rifle_back / rifle_back_bag turn the upside-down model upright when it hangs in the back slot",
        "magazine": "%s, origin at the middle of its top, modelled leaning 5 degrees as it sits in the grip" % MAG,
        "stock": "SA26_STOCK_DEPLOYED / _FOLDED are modelled in place in the gun's space (GoM's MAC-10 way): no "
                 "point, drawn at the origin",
        "bolt_fired": "SA26_BOLT (the bolt in the ejection port) back %.0f mm" % BOLT_TRAVEL,
        "sa24": "SA24_BODY (GunsOfTien_SA24.fbx, SA24.png) has the same origin and points; its stock is part of the "
                "body, its bolt and magazine are the vz. 26's",
    }
    pts["_extras"] = {"handgun_hold": True, "photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K,
                      "photo": {"file": "references/sa26/search/samopal_vz_26_top_view/02.jpg", "x0": 2355.0,
                                "y0": 634.5, "px_per_mm": 3.308}}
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
    body, bolt = build_body(), build_bolt()
    deployed, fold = build_stock("SA26_STOCK_DEPLOYED", False), build_stock("SA26_STOCK_FOLDED", True)
    mag = build_magazine()
    body24 = build_body("SA24_BODY", wooden=True)
    gun = [body, bolt, deployed, fold]
    kit.unwrap(gun, 0.004)
    kit.unwrap([body24], 0.004)
    kit.unwrap([mag], 0.01)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(gun, [[body, bolt], [body, bolt], [deployed], [fold]], ["body", "bolt", "stock", "stock"], 512,
            os.path.join(TEX_DIR, "SA26.png"))
    texture([mag], [[mag]], ["mag"], 128, os.path.join(TEX_DIR, MAG + ".png"))
    texture([body24], [[body24, bolt]], ["body"], 512, os.path.join(TEX_DIR, "SA24.png"))
    for o in gun + [body24]:                           # held like a pistol: turned 180 degrees about the bore
        o.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))
    bounds = {o.name: kit.bounds_of(o) for o in gun + [mag, body24]}
    pts = points(bounds)
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export(gun, FBX_GUN)
    kit.export([mag], FBX_MAGS)
    kit.export([body24], FBX_GUN.replace("SA26", "SA24"))
    for name, bd in bounds.items():
        print("%-24s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
