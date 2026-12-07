"""APS Stechkin automatic pistol model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_aps.py -- [--samples 48]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_APS.fbx            APS_BODY, APS_SLIDE
    M/models_X/weapons/magazines/GunsOfTien_APS_magazines.fbx 9x18Magazine20_APS
    M/textures/weapons/GunsOfTien/APS.png                      512 atlas
    M/textures/weapons/GunsOfTien/9x18Magazine20_APS.png       128
    M/models_X/weapons/parts/GunsOfTien_APS_Stock.fbx         APS_STOCK (the bakelite holster-stock, upright, its
                                                              origin at the gun's `stock` point)
    M/textures/weapons/GunsOfTien/APS_Stock.png                256
    scripts/aps_points.json                                  attachment points (game space)

Igor Stechkin's 9x18mm automatic pistol (1951; user, 2026-12-07: "let's add more tokarev and makarov chambered
guns"), main mod: a large blowback pistol, single shots or bursts by the selector on the slide's left (safe / single
/ automatic), a 20-round double-stack magazine with a heel catch, chequered red-brown bakelite grips, a slot down
the back strap for its holster-stock (brown bakelite: user, 2026-12-08), a part of its own: APS_STOCK.

The holster-stock: measured on references/aps/search/stechkin_aps_holster_stock_attached/09.jpg (one bakelite
holster, its outer side, flat on yellow, 2560 px), turned 14.1 degrees to references/aps/grids/hb09_level.jpg so its
lower edge is level, in its own (s, t) mm: s from its iron-shod narrow end along that edge, t up from it
(grids/hb09_grid.png). Its scale is not measured but set: 318.5 mm long (0.98 of the grid's 325), so that the gun
with the stock on comes to the published 540 mm. On the gun its long lower edge runs almost along the barrel,
rising 3 degrees to the rear: the user's photo of a gun with its stock on a table (references/aps/user/
stock_on_table.png, 2026-12-08: "the angle of the stock is wrong") has the edge 2.4 degrees off the slide, the museum
photo raw/commons_009.jpg 3.1 (stock 10.6, the pistol itself 7.5: the first build took the 10.6 for the angle,
measured against the picture's level instead of the barrel, and hung the stock 11.2 degrees up). Its front face
stands over the slot, from about H 26 to 66 on the back strap (the user's photo: its lower corner some 15 mm above
the heel); the steel iron fills the wedge between that upright face and the leaning strap. Guesses, named: its
thickness (36 mm, the lid 39), the iron's shape.

Built as build_makarov.py builds the Makarov (this file was written from it): body + slide nodes, the slide drawn
through MarzGuns.Slide_Lock / Slide_Fired, the magazine in the gun's own space, modelled and baked upright and
turned upside down at export, origin 11 mm behind the deepest point of the back strap under the tang at its height.

Measured on references/aps/search/stechkin_aps_field_stripped/20.jpg (Dockery Armory's studio photo, left side,
1536 px; a real gun: the three "ПК818 1954" pictures first listed as measuring photos are a game's 3D model and are
not references), levelled by 0.45 degrees to references/aps/grids/l3_level.jpg: the muzzle at x 36, the magazine's
base at y 994, 6.289 px a mm from the published 225 mm (the height then reads 153.6 against a published 150).
Profiles in (L, H) mm, L back from the muzzle, H up from the magazine's base, read off 5 mm grids
(scripts/photo_grid.py ... 36 994 6.289 ... --bore 0; references/aps/grids/a_front, b_rear, c_guard, d_grip.png).
Widths: 34 mm over the grips (published); the slide 23 from the muzzle-on photo raw/commons_007.jpg (the front face
105 px wide to 130 tall, the face 27.9 mm tall). Guesses, named: the frame's width (21), the magazine's (21), the
slide's travel (45 mm), the ejection port's place on the right (no large right-side photo), the magazine's body
inside the grip (only its base plate shows).
"""

import sys as _sys
_sys.dont_write_bytecode = True  # no __pycache__ next to the scripts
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_APS.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_APS_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "aps_points.json")
MAG_NAME = "9x18Magazine20_APS"

K = 0.000603
K_OLD = 0.00072
kit.K = K
MATS = ["metal", "grip", "barrel", "dark", "magsteel", "brass", "copper", "lever", "bakelite"]
kit.MATS[:] = MATS

# Origin: 11 mm behind the deepest point of the back strap under the tang (L 203, H 90), at its height
L0, H0 = 214.0, 90.0
BORE_H, R_BARREL = 134.8, 7.35     # the barrel's collar stands 3.5 mm out of the slide's face (H 127.5 to 142.2)
SLIDE_TOP, SLIDE_BOTTOM, NOSE_BOTTOM, NOSE_END = 147.8, 120.3, 124.4, 38.6   # ahead of L 38.6 the slide rides higher
SLIDE_TRAVEL = 45.0
W_SLIDE, W_FRAME, W_GRIP, W_GUARD = 11.5, 10.5, 17.0, 5.0
W_MAG, W_BASE = 10.5, 11.5
ROUND_TOP, TOP_FLAT = 7.0, 4.0
RAKE = 0.2                         # the magazine's lean: mm forward per mm up


def P(L, H):
    return L0 - L, H - H0


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="metal", x0=0.0):
    return kit.slab(b, [P(L, H) for L, H in outline], [[P(L, H) for L, H in h] for h in holes], half, bevel, res,
                    mat, x0)


SLIDE_PROFILE = [(2.0, 140.0), (2.4, 145.0), (3.5, 147.2), (5.5, 147.8), (175.0, 147.8), (178.0, 148.3),
                 (181.0, 149.3), (185.0, 150.2), (188.0, 151.3), (190.5, 152.6), (193.0, 153.4), (203.0, 153.3), (204.5, 152.0),
                 (206.0, 148.0), (207.5, 144.0), (209.0, 140.5), (213.5, 136.3), (219.3, 130.0), (221.8, 126.5),
                 (222.5, 121.5)]


def slide_top(L):
    return float(np.interp(L, [p[0] for p in SLIDE_PROFILE], [p[1] for p in SLIDE_PROFILE]))


def slide_half(L):
    return float(np.interp(L, [2.0, 3.1, 5.0, 215.0, 222.5], [W_SLIDE - 1.8, W_SLIDE - 0.6, W_SLIDE, W_SLIDE,
                                                             W_SLIDE - 1.4]))


SLIDE_STATIONS = [2.0, 2.4, 3.5, 5.5, 20.0, NOSE_END - 0.1, NOSE_END + 0.1, 60.0, 100.0, 150.0, 175.0, 178.0, 181.0,
                  185.0, 188.0, 190.5, 193.0, 203.0, 204.5, 206.0, 207.5, 209.0, 213.5, 219.3, 221.8, 222.5]
ARC = 7


def slide_section(L):
    hb = NOSE_BOTTOM if L < NOSE_END else SLIDE_BOTTOM
    ht, w = slide_top(L), slide_half(L)
    h = max(ht - hb, 0.3)
    rr = min(ROUND_TOP, h * 0.8)
    tf = TOP_FLAT * min(1.0, w / W_SLIDE)
    c = min(0.5, h * 0.15)
    e = 2.0 / 2.2
    right = [(w, hb + c), (w, ht - rr)]
    for k in range(1, ARC):
        t = math.pi / 2 * k / ARC
        right.append((tf + (w - tf) * math.cos(t) ** e, ht - rr + rr * math.sin(t) ** e))
    right.append((tf, ht))
    left = [(-x, H) for x, H in reversed(right)]
    return [(w - c, hb)] + right + left + [(-w + c, hb)]


FRONT_SIGHT = [(8.0, 146.5), (8.6, 150.5), (10.0, 151.7), (13.0, 151.7), (17.5, 147.9), (17.5, 146.5)]
# The frame: its nose under the slide's front, along the slide to the tang, the back strap, the butt, the front
# strap, the guard opening's rear wall and roof, the underside forward to the nose. Its top lies 1 mm inside the
# slide (no daylight between them: the modelling rule), the slide being the wider.
FRAME = [(5.5, 125.4), (NOSE_END, 125.4), (NOSE_END, 121.3), (222.5, 121.3), (224.0, 118.0), (225.0, 113.0),
         (224.8, 108.5), (224.0, 106.3), (221.0, 104.6), (215.0, 104.0), (209.5, 102.5), (206.8, 100.0),
         (203.9, 95.0), (203.0, 90.0), (203.6, 85.0), (204.9, 80.0), (206.2, 75.0), (207.7, 70.0), (210.0, 65.0),
         (211.9, 60.0), (214.4, 50.0), (216.7, 40.0), (218.6, 30.0), (219.8, 20.0), (220.5, 15.5), (220.0, 13.0),
         (217.5, 9.5), (213.0, 7.3), (207.0, 5.5), (200.4, 4.9), (164.4, 4.9), (161.5, 5.0), (161.2, 6.5),
         (163.0, 8.0), (164.3, 10.0), (164.4, 14.0), (163.8, 20.0), (161.8, 30.0), (159.9, 40.0), (158.1, 50.0),
         (157.2, 55.0), (155.0, 62.0), (153.5, 65.0), (151.5, 68.0), (150.2, 80.0), (152.0, 85.0), (152.2, 90.0),
         (150.7, 95.0), (148.0, 98.5), (144.0, 100.4), (101.0, 100.4), (98.5, 100.6), (96.5, 102.5), (94.0, 105.5),
         (91.0, 107.3), (88.0, 108.3), (84.0, 109.3), (78.0, 109.6), (72.0, 110.2), (55.0, 110.5), (50.0, 110.6),
         (47.0, 111.3), (44.0, 113.0), (41.0, 115.5), (38.0, 117.5), (35.0, 119.0), (31.0, 119.9), (10.0, 119.9),
         (6.0, 120.5), (5.0, 121.5)]
# the trigger guard: a strap from its root in the frame round to the front strap; both ends run 2 mm into the frame
GUARD_OUT = [(99.0, 102.5), (99.6, 95.0), (100.2, 88.0), (100.5, 84.0), (101.5, 80.0), (103.5, 76.0), (106.5, 73.0),
             (110.0, 71.0), (115.0, 70.0), (140.0, 70.3), (145.0, 71.0), (148.5, 71.6), (153.5, 70.0)]
GUARD_IN = [(101.7, 102.5), (101.9, 95.0), (101.8, 88.0), (102.0, 84.0), (103.5, 80.0), (105.5, 77.0), (108.5, 74.3),
            (112.0, 72.5), (116.0, 71.6), (138.0, 71.5), (143.0, 72.6), (147.0, 75.5), (152.5, 80.0)]
GUARD_FILLET = [(101.5, 101.5), (101.8, 92.5), (103.4, 97.0), (106.0, 99.7), (109.0, 100.6), (109.0, 101.5)]
GUARD_PIN = (154.0, 73.2, 1.9)
TRIGGER = [(131.3, 102.0), (132.0, 95.0), (131.8, 90.0), (130.5, 86.0), (128.0, 82.5), (125.0, 80.0), (122.0, 78.3),
           (119.7, 77.4), (119.9, 76.5), (120.5, 76.4), (123.0, 77.2), (126.0, 78.5), (129.5, 80.7), (132.5, 84.0),
           (134.5, 88.0), (135.5, 92.0), (136.3, 97.0), (139.0, 97.2), (139.0, 102.0)]
# the grip panel (bakelite): above H 68 it reaches the back strap's edge, below it leaves a steel strip
GRIP = [(157.6, 100.8), (160.0, 104.5), (166.0, 110.6), (173.5, 114.0), (186.0, 114.3), (194.5, 111.7),
        (201.0, 107.8), (204.7, 102.7), (205.6, 100.0), (204.2, 95.0), (203.3, 90.0), (203.9, 85.0), (205.2, 80.0),
        (206.5, 75.0), (207.2, 70.0), (209.0, 60.0), (211.1, 50.0), (213.2, 40.0), (215.0, 30.0), (216.7, 20.0),
        (216.5, 13.5), (215.0, 11.9), (174.3, 10.3), (173.0, 11.6), (171.8, 20.0), (170.5, 30.0), (168.9, 40.0),
        (166.7, 50.0), (164.8, 60.0), (162.6, 70.0), (161.0, 80.0), (159.4, 90.0)]
# the chequered field inside it, under the smooth thumb rest (its upper edge an arc)
CHEQUER = [(160.9, 97.5), (165.0, 93.5), (172.0, 90.5), (180.0, 89.3), (188.0, 90.6), (193.0, 93.0), (196.6, 96.0),
           (196.0, 80.0), (200.0, 70.0), (204.2, 60.0), (208.0, 50.0), (210.6, 40.0), (212.5, 30.0), (213.0, 17.3),
           (212.0, 14.5), (176.5, 14.5), (174.6, 17.0), (173.6, 20.0), (172.2, 30.0), (170.6, 40.0), (168.4, 50.0),
           (166.5, 60.0), (164.3, 70.0), (162.7, 80.0), (161.2, 90.0)]
GRIP_SCREW = (197.6, 31.2, 3.0)
HAMMER = [(207.5, 131.0), (207.5, 141.5), (210.0, 144.0), (213.5, 145.5), (216.0, 146.5), (219.0, 146.0),
          (221.0, 144.0), (222.0, 141.0), (221.8, 137.5), (220.5, 134.5), (220.0, 130.0), (218.0, 126.0),
          (215.0, 118.0), (207.5, 118.0)]       # its foot runs into the slide's rear and the frame
# the selector on the slide's left: a round head on a chequered paddle
SELECTOR = [(180.5, 136.0), (181.5, 139.5), (184.0, 141.3), (187.0, 141.6), (190.5, 140.3), (192.6, 137.5),
            (192.8, 134.0), (191.0, 131.0), (188.5, 129.5), (187.0, 126.0), (185.5, 122.5), (182.5, 121.8),
            (179.5, 123.5), (179.0, 127.0), (180.5, 131.5)]
SELECTOR_PLATE = (185.0, 131.0, 14.5)           # painted: the lever's round seat
SLIDE_STOP = [(155.0, 111.5), (167.5, 112.5), (168.0, 119.5), (155.5, 119.5)]
FRAME_PIN = (149.5, 105.0, 3.2)
SERRATIONS = ((153.5, 168.0), (201.0, 214.5), 121.5, 138.0, 2.1)     # two groups: L, L; H, H; pitch
SLOT = (27.0, 57.0)                # the holster-stock's slot down the back strap: H from, to

MAG_DEPTH, MAG_TOP, MAG_FOOT = 27.5, 110.0, 3.0


def mag_front(H):
    return 170.0 - RAKE * (H - 5.0)


MAG_BODY = [(mag_front(MAG_FOOT), MAG_FOOT), (mag_front(MAG_FOOT) + MAG_DEPTH, MAG_FOOT),
            (mag_front(MAG_TOP) + MAG_DEPTH, MAG_TOP), (mag_front(MAG_TOP), MAG_TOP)]
# the base plate, its lip forward of the frame's toe; its top runs up into the frame's underside (H 4.9)
MAG_BASE = [(159.4, 3.2), (159.6, 1.4), (161.0, 0.3), (197.0, 0.1), (198.8, 1.2), (198.8, 5.8), (196.0, 6.0),
            (164.0, 6.0), (161.0, 5.4)]
ROUND_TIP = mag_front(MAG_TOP) + 0.8


# The holster-stock in its own (s, t) mm (see the header). STOCK_AT = the part's origin and the gun's `stock` point:
# the back strap at H 46; the holster's front face's middle (s -3, t 26) stands 3.5 mm behind it
STOCK_AT, STOCK_RISE, STOCK_K = (215.3, 46.0), math.radians(3.0), 0.98
STOCK_FACE, FACE_AT = (-3.0, 26.0), (218.8, 46.0)
HOLSTER = [(-3, 6), (0, 4.5), (150, 4), (299.5, 2), (299.5, 95), (252, 95.5), (246, 97.5), (240, 101), (232, 101.5),
           (215, 99.5), (200, 96.5), (192, 94), (187, 88), (183, 80), (178, 71), (172, 65), (165, 61.5), (150, 59),
           (100, 55), (50, 51), (-2, 46.5), (-3, 45)]
LID = [(298.5, 1.5), (320, 1), (323, 1), (324.5, 6), (321.5, 15), (318.5, 30), (320, 50), (322.5, 70), (324.5, 92),
       (323, 99), (318, 102), (302, 102), (298.5, 100)]
# the steel iron, in the gun's (L, H): from 2.5 mm inside the back strap to inside the holster's front face
IRON_STRAP = [(216.6, 26.0), (215.0, 36.0), (212.8, 46.0), (210.4, 56.0), (207.2, 66.0)]
LOCK = (279.0, 35.0, 12.0)                                      # the lid's round catch on the outer side
STOCK_HALF, LID_HALF = 18.0, 19.5


def G(s, t):
    """Holster (s, t) mm -> the gun's (L, H) mm."""
    c, sn = math.cos(STOCK_RISE), math.sin(STOCK_RISE)
    ds, dt = (s - STOCK_FACE[0]) * STOCK_K, (t - STOCK_FACE[1]) * STOCK_K
    return FACE_AT[0] + ds * c - dt * sn, FACE_AT[1] + ds * sn + dt * c


def S(s, t):
    """Holster (s, t) mm -> game (y, z) mm in the stock's own space: its origin = STOCK_AT, upright."""
    L, H = G(s, t)
    return -(L - STOCK_AT[0]), H - STOCK_AT[1]


def build_stock():
    b = kit.Builder()
    sl = lambda pts, half, bevel, res, mat, x0=0.0: kit.slab(b, [S(*q) for q in pts], (), half, bevel, res, mat, x0)
    sl(HOLSTER, STOCK_HALF, 6.0, 2, "bakelite")
    sl(LID, LID_HALF, 6.0, 2, "bakelite")
    iron = IRON_STRAP + [G(-1.0, 45.0), G(-1.0, 7.0)]
    kit.slab(b, [(-(L - STOCK_AT[0]), H - STOCK_AT[1]) for L, H in iron], (), 7.0, 0.8, 0, "metal", 0.0)
    cy, cz = S(LOCK[0], LOCK[1])
    b.lathe("x", (0.0, cy, cz), [(STOCK_HALF - 1.0, 0.0), (STOCK_HALF - 1.0, LOCK[2]), (STOCK_HALF + 1.2, LOCK[2]),
                                 (STOCK_HALF + 1.2, LOCK[2] - 3.0), (STOCK_HALF + 0.2, LOCK[2] - 4.0),
                                 (STOCK_HALF + 0.2, 0.0)], seg=18, mat="metal")
    return b.to_object("APS_STOCK")


def loft(b, stations, mat):
    """Closed tube through cross-sections [(L, [(x, H), ...])] of equal length, capped at both ends."""
    bm = b.bm
    rings = [[bm.verts.new((x, L0 - L, H - H0)) for x, H in sec] for L, sec in stations]
    n = len(rings[0])
    faces = []
    for ra, rb in zip(rings, rings[1:]):
        for k in range(n):
            k1 = (k + 1) % n
            faces.append(bm.faces.new((ra[k], ra[k1], rb[k1], rb[k])))
    faces.append(bm.faces.new(rings[0][::-1]))
    faces.append(bm.faces.new(rings[-1]))
    return b._finish([v for r in rings for v in r], faces, mat, 0.0, None)


def build_body():
    b = kit.Builder()
    slab(b, FRAME, half=W_FRAME, bevel=1.0, res=1)
    b.strip([P(L, H) for L, H in GUARD_OUT], [P(L, H) for L, H in GUARD_IN], -W_GUARD, W_GUARD, mat="metal",
            bevel=0.6)
    slab(b, GUARD_FILLET, half=W_GUARD, bevel=0.6, res=0)
    for (pL, pH, pr), out in ((GUARD_PIN, 0.5), (FRAME_PIN, 0.6)):
        b.lathe("x", (0.0, L0 - pL, pH - H0), [(-W_FRAME - out, 0.0), (-W_FRAME - out, pr - 0.4), (-W_FRAME, pr),
                                               (W_FRAME, pr), (W_FRAME + out, pr - 0.4), (W_FRAME + out, 0.0)],
                seg=12, mat="metal")
    slab(b, GRIP, half=W_GRIP, bevel=3.4, res=2, mat="grip")
    slab(b, TRIGGER, half=3.3, bevel=0.9, res=1)
    slab(b, HAMMER, half=3.5, bevel=0.5, res=1)
    slab(b, SLIDE_STOP, half=0.9, bevel=0.35, res=1, x0=W_FRAME + 0.7)
    t = lambda L: L0 - L
    b.lathe("y", (0, 0, BORE_H - H0), [(t(SLIDE_TRAVEL + 25.0), 0), (t(SLIDE_TRAVEL + 25.0), R_BARREL - 1.2),
                                       (t(2.5), R_BARREL - 1.2), (t(2.5), R_BARREL), (t(0.8), R_BARREL),
                                       (t(0.0), R_BARREL - 0.8), (t(0.0), 4.6), (t(1.6), 4.2), (t(1.6), 0)], seg=18,
            mat="barrel", phase=0.5)
    return b.to_object("APS_BODY")


def build_slide():
    b = kit.Builder()
    loft(b, [(L, slide_section(L)) for L in SLIDE_STATIONS], "metal")
    slab(b, FRONT_SIGHT, half=1.1, bevel=0.3, res=1)
    slab(b, SELECTOR, half=1.1, bevel=0.5, res=1, mat="lever", x0=W_SLIDE + 0.6)
    return b.to_object("APS_SLIDE")


def build_magazine():
    b = kit.Builder()
    slab(b, MAG_BODY, half=W_MAG, bevel=1.2, res=1, mat="magsteel")
    slab(b, MAG_BASE, half=W_BASE, bevel=0.8, res=1, mat="magsteel")
    rL = ROUND_TIP
    t = lambda L: L0 - L
    for x in (-4.6, 4.6):                   # two columns: the top rounds
        b.lathe("y", (x, 0, MAG_TOP + 2.2 - H0), [(t(rL + 25.0), 0), (t(rL + 25.0), 4.95), (t(rL + 7.0), 4.75),
                                                  (t(rL + 7.0), 4.6), (t(rL + 3.6), 4.0), (t(rL + 1.4), 2.6),
                                                  (t(rL), 0)], seg=10, mat="brass", phase=0.5)
    return b.to_object(MAG_NAME)


BASE = {"metal": (40, 43, 50), "grip": (98, 44, 34), "barrel": (58, 58, 62), "dark": (18, 18, 20),
        "magsteel": (62, 64, 70), "brass": (156, 122, 64), "copper": (150, 100, 70), "lever": (92, 50, 44),
        "bakelite": (58, 30, 24)}


def in_poly(L, H, pts):
    inside = np.zeros(L.shape, bool)
    for i in range(len(pts)):
        (la, ha), (lb, hb) = pts[i], pts[(i + 1) % len(pts)]
        if ha == hb:
            continue
        inside ^= ((ha > H) != (hb > H)) & (L < la + (H - ha) * (lb - la) / (hb - ha))
    return inside


def common(maps, col, mat):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    is_metal = np.isin(mat, [MATS.index(m) for m in ("metal", "barrel", "magsteel", "brass", "copper")])
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.9 + 0.2 * mott)[..., None]
    streak = kit.vnoise(p * np.array([1.0, 0.08, 1.0]), 0.8, 3)
    col[is_metal] *= (0.9 + 0.2 * streak[is_metal])[..., None]
    up = np.clip(n[..., 2], -1, 1)
    col *= (0.98 + 0.12 * up)[..., None]
    col[is_metal] += (np.clip(up[is_metal], 0, 1) * 9.0)[..., None] * np.array([1.15, 1.0, 0.85])
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    convex = e * np.clip((ao_s - 0.55) / 0.4, 0, 1)
    wear = np.where(is_metal, 60.0, 26.0) * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5))     # holster wear on blued edges
    col += (convex * wear)[..., None] * np.array([0.95, 0.97, 1.0])
    col *= (1.0 - 0.35 * e * (1 - np.clip((ao_s - 0.4) / 0.4, 0, 1)))[..., None]
    return col


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    left, right = n[..., 0] > 0.6, n[..., 0] < -0.6      # upright game space: +X the gun's left
    metal = mat == MATS.index("metal")
    if kind == "gun":
        grip = mat == MATS.index("grip")
        gs = grip & side & (np.abs(x) > W_GRIP - 1.8)
        field = gs & in_poly(L, H, CHEQUER)
        dk = (np.mod(L + H, 1.9) < 0.5) | (np.mod(L - H, 1.9) < 0.5)
        col[field & dk] *= 0.5
        col[field & ~dk] += 12
        sL, sH, sr = GRIP_SCREW
        d = np.hypot(L - sL, H - sH)
        col[gs & (d < sr + 2.0)] = np.array(BASE["grip"]) * 0.8
        col[gs & (d < sr)] = (120, 120, 122)
        col[gs & (d < sr) & (np.abs((H - sH) - (L - sL) * 0.7) < 0.5)] = 20
        stop = metal & left & (x > W_FRAME + 0.3)
        col[stop] += 16
        col[stop & (np.mod(H + 0.08 * L, 1.4) < 0.5)] *= 0.5
        ham = metal & ~side & (L > 219.0) & (H > 136.0) & (np.abs(x) < 3.6)
        col[ham & (np.mod(H, 1.5) < 0.6)] *= 0.45                                   # the spur's serrated back
        back = metal & (n[..., 1] < -0.3) & (np.abs(x) < 2.2) & (H > SLOT[0]) & (H < SLOT[1])
        col[back] = (12, 12, 14)                                                    # the holster-stock's slot
        r = np.hypot(x, p[..., 2] - (BORE_H - H0))
        col[(mat == MATS.index("barrel")) & (r < 4.4) & (L < 2.0)] = 8              # the bore
    elif kind == "slide":
        sl = metal & side & (np.abs(x) > W_SLIDE - 1.0)
        (a0, a1), (b0, b1), h0, h1, pitch = SERRATIONS
        ser = sl & (H > h0) & (H < h1) & (((L > a0) & (L < a1)) | ((L > b0) & (L < b1)))
        col[ser & (np.mod(L, pitch) < 0.9)] *= 0.3
        col[ser & (np.mod(L, pitch) > 1.5)] += 34
        flat = sl & (L > NOSE_END) & (H < 139.0)
        col[flat] *= 0.93                                                           # the milled side flat
        col[sl & (L > NOSE_END) & (L < 152.0) & (np.abs(H - 139.0) < 0.35)] *= 0.55
        col[sl & (np.abs(L - NOSE_END) < 0.4) & (H < 139.0)] *= 0.55
        col[sl & (np.abs(H - SLIDE_BOTTOM - 0.5) < 0.3) & (L > NOSE_END)] *= 0.6
        cL, cH, cr = SELECTOR_PLATE
        d = np.hypot(L - cL, H - cH)
        plate = sl & left & (d < cr) & (H > SLIDE_BOTTOM + 1.0) & (H < 140.5)
        col[plate] *= 0.82
        col[plate & (np.abs(d - cr + 0.5) < 0.4)] *= 0.5
        for dL, dH in ((173.5, 136.5), (200.2, 131.0)):                             # the red marks
            col[sl & left & (np.hypot(L - dL, H - dH) < 0.9)] = (170, 40, 30)
        lever = (mat == MATS.index("lever")) & left
        pad = lever & (H < 131.0)
        col[pad & ((np.mod(L + H, 1.3) < 0.45) | (np.mod(L - H, 1.3) < 0.45))] *= 0.45
        port = metal & (n[..., 0] < -0.2) & (L > 150.0) & (L < 172.0) & (H > 136.0)
        col[port] = (26, 26, 28)                                                    # the ejection port (right; a guess)
        col[metal & (L > 199.5) & (L < 203.5) & (H > 151.8) & (np.abs(x) < 0.9)] = 8  # the rear notch
    elif kind == "stock":
        bk = mat == MATS.index("bakelite")
        col[bk] *= (0.88 + 0.24 * kit.vnoise(p, 14.0, 9))[bk][..., None]                 # the bakelite's mottle
        col[bk & (kit.vnoise(p, 5.0, 11) > 0.78)] += np.array([12.0, 3.0, 1.0])
        y, z = p[..., 1], p[..., 2]
        sy, sz = S(299.0, 50.0)
        c, sn = math.cos(STOCK_RISE), math.sin(STOCK_RISE)
        along = (-(y - sy) * c + (z - sz) * sn) / STOCK_K                               # s - 299 along the holster
        col[bk & (np.abs(along) < 0.5)] *= 0.4                                          # the lid's seam
    elif kind == "mag":
        ms = mat == MATS.index("magsteel")
        msd = ms & side & (H > 8.0)
        for k in range(5):                                     # witness holes
            hh = MAG_TOP - 22.0 - k * 17.0
            ll = mag_front(hh) + MAG_DEPTH * 0.5
            dd = np.hypot(L - ll, H - hh)
            col[msd & (dd < 1.6)] = 10
            col[msd & (dd < 2.1) & (dd >= 1.6)] += 16
        br = mat == MATS.index("brass")
        col[br & (L < ROUND_TIP + 7.0)] = BASE["copper"]
    col = common(maps, col, mat)
    return np.clip(col, 0, 255)


def texture(objects, contexts, kinds, size, path):
    bake = max(size * 4, kit.BAKE // (256 // size) if size < 256 else kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, ctx, kind in zip(objects, contexts, kinds):
        maps = kit.bake_maps(ob, ctx, bake)
        if kit.DEBUG:
            kit.dump_maps(maps, os.path.join(kit.DEBUG, ob.name))
        c = paint(maps, kind)
        m = maps["cover"]
        col[m] = c[m]
        cover |= m
    col = kit.dilate(col, cover, 4 * (bake // size))
    kit.save_png(col, size, path)


# ==================================================================================================

def g(L, H, x=0.0):
    y, z = P(L, H)
    return [round(x * K, 4), round(y * K, 4), round(z * K, 4)]


ZERO = [0.0, 0.0, 0.0]


def points(bounds):
    pts = {
        "muzzle": {"offset": g(0.0, BORE_H), "rotate": [-90.0, 0.0, -180.0]},
        "slide_fired": {"offset": [0.0, round(-SLIDE_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        # the holster-stock's iron goes on here: the top of the slot down the back strap
        "stock": {"offset": g(*STOCK_AT)},          # an upright part: turned() gives it TURN
    }
    pts = {k: kit.turned(v) for k, v in pts.items()}
    pts["world"] = {"offset": [round(-0.009 * K / K_OLD, 4), round(0.062 * K / K_OLD, 4), 0.0], "rotate": ZERO}
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle; modelled upside down as GoM's pistols are: +Z the "
                 "gun's BOTTOM, +X its RIGHT; origin = the web of the grip under the tang (photo L %.1f, H %.0f)"
                 % (L0, H0),
        "magazine": "no magazine point: %s is modelled in the gun's space and drawn at its origin" % MAG_NAME,
        "slide_fired": "APS_SLIDE back %.0f mm real (a guess)" % SLIDE_TRAVEL,
        "stock": "APS_STOCK (GunsOfTien_APS_Stock.fbx, upright) with its origin here: the back strap at the slot's "
                 "middle (photo L %.1f, H %.0f); the holster's long edge rises 3 degrees to the rear" % STOCK_AT,
    }
    pts["_extras"] = {"handgun_hold": True, "photo_origin_mm": [L0, H0], "k": K,
                      "photo": {"file": "references/aps/grids/l3_level.jpg", "x0": 36.0, "y0": 994.0,
                                "px_per_mm": 6.289, "size": [1536, 1024]}}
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

    body, slide = build_body(), build_slide()
    mag = build_magazine()
    stock = build_stock()
    kit.unwrap([stock], 0.008)
    kit.unwrap([body, slide], 0.006)
    kit.unwrap([mag], 0.012)

    os.makedirs(TEX_DIR, exist_ok=True)
    texture([body, slide], [[body, slide], [body, slide]], ["gun", "slide"], 512, os.path.join(TEX_DIR, "APS.png"))
    texture([mag], [[mag]], ["mag"], 128, os.path.join(TEX_DIR, MAG_NAME + ".png"))

    texture([stock], [[stock]], ["stock"], 256, os.path.join(TEX_DIR, "APS_Stock.png"))
    kit.export([stock], os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTien_APS_Stock.fbx"))
    for o in (body, slide, mag):                           # upside down, as GoM's pistols
        o.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))
    bounds = {o.name: kit.bounds_of(o) for o in (body, slide, mag, stock)}
    pts = points(bounds)

    kit.export([body, slide], FBX_GUN)
    kit.export([mag], FBX_MAGS)
    # the hand's point for the loose magazine, from GoM's on its Glock 17 magazine (as the Glock 21's); the built
    # objects give up their names first, or the imported copy is renamed ".001" and not found
    for o in (body, slide, mag):
        o.name = "built_" + o.name
    ours = kit.import_mesh(FBX_MAGS, MAG_NAME)
    gom = kit.gom_glock17_magazine() if kit.GOM else None
    if ours is not None and gom is not None:
        pts["_extras"]["mag_prop2"] = kit.bip01_prop2(ours, gom)
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    for name, b in bounds.items():
        print("%-24s tris %5d  min %s  max %s" % (name, b["tris"], b["min"], b["max"]))
    print("mag_prop2", pts["_extras"].get("mag_prop2"))


if __name__ == "__main__":
    main()
