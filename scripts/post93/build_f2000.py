"""FN F2000, F2000 Tactical and F2000 with the LG1 launcher for GoM Extension: Guns of Tien - Post-93 (Blender 5.2,
headless).

    blender -b --factory-startup -P scripts/post93/build_f2000.py -- [--size 1024]

Writes (P = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    P/models_X/weapons/firearms/GunsOfTienPost93_F2000.fbx     F2000_BODY, F2000_BOLT, F2000_HANDLE
    P/models_X/weapons/firearms/GunsOfTienPost93_F2000TAC.fbx  F2000TAC_BODY, _BODY_RD, _BODY_FD, _BOLT, _HANDLE, _RAIL_LEFT, _RAIL_RIGHT
    P/models_X/weapons/firearms/GunsOfTienPost93_F2000GL.fbx   F2000GL_BODY, _BODY_LG (the LG1's leaf raised), _BOLT, _HANDLE
    P/textures/weapons/GunsOfTienPost93/F2000.png, F2000TAC.png, F2000GL.png   256 atlases
    scripts/post93/f2000_points.json, f2000tac_points.json, f2000gl_points.json

User, 2026-12-19: "Let's do FN2000, M17 and M18"; both tops and the launcher on one body; "F2000 can have a bayonet
attached"; "pls do end to end. script it if you must. ii will review later." First pass, then remodel passes 2-3 (the
shell as lofted sections, the sight tunnel, the handguard, the LG1 from its photo); not reviewed by the user yet
(docs/f2000_coverage.md has the photos; TODO.md the open review).

Frame (real mm): L back from the F2000's muzzle tip (the flash hider's front), H up from the butt's toe. Body read on
5 mm grids (scripts/photo_grid.py, tmp/f2000/g_*.png) over O1 = references/f2000/search/
fn_fs2000_photo_from_above_overhead_top/01.jpg (a civilian FS2000 lying flat on a wooden table, right side, 4030 px,
level): 5.24 px a mm, X0 3670, Y0 690 (--bore 143, --flip). The scale is NOT from that photo (its muzzle is cut off):
it is the body's length butt to handguard nose, 604 mm, taken from S1 = references/f2000/raw/c_FN_F2000S_noBG.png
(Commons, a Slovenian F2000 S, left side, 2609 px over FN's 688 mm = 3.79 px a mm; nose 83.6 mm behind the muzzle,
flash hider 41 mm, the bayonet lug's block L 45-72 hanging to 17 mm under the bore). O1's 20-round magazine then
measures 67 mm across, S1's 66: the two agree. The FS2000's longer barrel and muzzle device are not used; the F2000's
barrel ahead of the nose is S1's and R4's (references/f2000/raw/nb_06.jpg).

GUESSES (no photo settles them; named for the review):
- every half width (no top view: FN gives 81 mm over all, taken here as the cocking handle's reach): stock 25, upper
  21, grip frame 15, handguard 24, sight cover 17;
- the Tactical's rail height (floor H 188, crossbars H 197) and the flip-up sights' make (flip_sights.py's generic
  pair, the front one on the rail's front end as in T2);
- the LG1's widths, breech and leaf sight (its side outline is read on the 750 px photo G1: see GL_AXIS);
- F2000_BOLT: the real gun shows no bolt (forward ejection through the chute at the front right); the node is that
  chute's spring door, pushed out on each shot.

GoM's rifle conventions: upright, +Y muzzle, +Z top, +X the gun's left, origin at the rear-top of the pistol grip
(the thumbhole's top front corner), 0.603 of real size. GoM's STANAG magazines hang from `magazine`.
"""

import sys as _sys
_sys.dont_write_bytecode = True
import json
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_mp7 as kit  # noqa: E402
import flip_sights  # noqa: E402

MEDIA = kit.MEDIA
TEX_DIR = kit.TEX_DIR
FIRE_DIR = os.path.join(MEDIA, "models_X/weapons/firearms")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["polymer", "grip", "metal", "barrel", "dark", "lens", "steel", "rubber", "cover", "trigger"]
kit.MATS[:] = MATS
BASE = {"polymer": (50, 52, 55), "grip": (46, 48, 51), "metal": (40, 41, 43), "barrel": (52, 52, 50),
        "dark": (24, 24, 25), "lens": (30, 44, 58), "steel": (150, 150, 144), "rubber": (34, 34, 35),
        "cover": (47, 49, 52), "trigger": (98, 96, 93)}
ZERO = [0.0, 0.0, 0.0]

L0, H0 = 352.0, 100.0              # origin: the thumbhole's top front corner (the grip's rear-top)
BORE = 145.0
W_STOCK, W_UPPER, W_LOWER, W_HG, W_COVER = 25.0, 21.0, 15.0, 24.0, 17.0     # half widths: GUESSES

# ---- profiles (L, H mm), read off O1's grids ----
UPPER = [(84.0, 133.0), (84.0, 160.0), (97.0, 161.0), (99.0, 164.0), (100.0, 178.0),
         (104.0, 183.0), (392.0, 183.0), (426.0, 198.0), (432.0, 193.0), (450.0, 190.0), (465.0, 187.0),
         (480.0, 180.0), (494.0, 173.0), (520.0, 172.0), (520.0, 113.0), (245.0, 113.0), (245.0, 133.0)]
STOCK = [(440.0, 172.0), (600.0, 172.0), (640.0, 175.0), (676.0, 175.0), (676.0, 4.0), (660.0, 1.0), (650.0, 2.0),
         (600.0, 11.0), (520.0, 25.0), (512.0, 28.0), (512.0, 37.0), (437.0, 37.0), (437.0, 113.0), (440.0, 113.0)]
BUTT = [(672.0, 175.5), (677.0, 176.0), (684.0, 170.0), (687.5, 150.0), (686.5, 120.0), (682.5, 108.0),
        (680.5, 60.0), (681.5, 20.0), (676.0, 5.0), (672.0, 2.5)]
LOWER = [(234.0, 113.0), (440.0, 113.0), (440.0, 37.0), (437.0, 37.0), (436.0, 22.0), (425.0, 13.0), (400.0, 11.0),
         (385.0, 14.0), (360.0, 25.0), (345.0, 38.0), (330.0, 47.0), (320.0, 50.0), (319.0, 62.0), (238.0, 62.0),
         (234.0, 66.0)]
THUMB = [(352.0, 96.0), (358.0, 102.0), (420.0, 102.0), (428.0, 95.0), (431.0, 80.0), (428.0, 66.0), (418.0, 57.0),
         (400.0, 53.0), (380.0, 55.0), (365.0, 62.0), (355.0, 75.0), (350.0, 88.0)]
# the guard's opening and the trigger (remodel pass 2, read on a 2 mm grid over O1: tmp/f2000/g_tg.png): the opening
# runs L 237.5-307 between H 76.5 and 103, round at the front; the trigger is FN's broad grey block filling its rear
# (flat face at L 284, rounded back), the ribbed selector bar under it
# pass 4 (user, 2026-12-19: "the trigger on these F2000 could use some work"): the broad grey block of pass 2 is the
# civilian FS2000's trigger (O1). The military F2000's, read on `fn_f2000_trigger_guard_grip_close_up/14.png` (a
# Slovenian rifle, 2201 px, left side; scaled by the opening's height, 14.7 px a mm): a curved black blade hanging
# at the rear of the opening with a lightening slot, its face concave, its tip forward at H 79; the opening's rear is
# round; the selector is a ribbed lever along the opening's floor at its rear.
# pass 5 (user, 2026-12-19, with a crop of T2: "use this trigger. It's nearly identical to how p90 triggers are"):
# back to the broad grey sliding block, on every F2000 here, read again on O1 at 15.7 px a mm
# (tmp/f2000/cmp/o1_trig.png): face concave at L 284, leaning forward to L 280 under the body, back round at L 307,
# floor H 77; nearly as wide as the guard, its edges rounded. The opening's top is two lobes (H 100 ahead of L 258,
# H 104 behind it). Under the trigger the selector is a flat disc turning in a slot of the guard's floor
# (H 70.5-76, showing L 269-300, knurled at L 277-286), standing out of both sides.
GUARD = [(237.5, 90.0), (239.0, 96.0), (243.0, 99.2), (249.0, 100.0), (256.0, 99.8), (259.5, 99.0), (262.0, 102.5),
         (266.0, 104.0), (280.0, 104.0), (294.0, 103.0), (300.0, 101.5), (304.5, 97.5), (306.8, 91.0), (306.8, 86.0),
         (304.5, 80.0), (300.0, 77.0), (294.0, 76.5), (250.0, 76.5), (242.0, 79.0), (238.5, 84.0)]
TRIGGER = [(279.5, 106.0), (281.3, 100.0), (283.4, 95.0), (284.3, 90.0), (284.3, 85.0), (283.6, 80.0), (283.0, 77.3),
           (291.0, 76.0), (302.0, 75.0), (307.5, 78.0), (309.5, 85.0), (309.8, 91.0), (308.5, 98.0), (304.0, 103.5),
           (299.0, 106.0)]            # floor and back run 1-3 mm into the opening's wall: no slit round the block
TRIGGER_W = 10.0                # half width: GUESS (T2: most of the guard's)
SELECTOR = (284.5, 70.5, 76.0, 19.0)        # the disc: centre L, H from, to, radius (GUESS: 4 mm out of each side)
HANDGUARD = [(86.0, 136.0), (88.0, 130.0), (95.0, 118.0), (100.0, 110.0), (110.0, 95.0),
             (120.0, 80.0), (140.0, 72.0), (160.0, 68.0), (200.0, 64.0), (236.0, 62.0), (234.0, 90.0),
             (238.0, 113.0), (246.0, 136.0)]
COVER = [(142.0, 188.0), (150.0, 198.0), (165.0, 210.0), (180.0, 222.0), (200.0, 235.0), (215.0, 247.0),
         (235.0, 248.0), (236.0, 240.0), (380.0, 240.0), (382.0, 249.0), (405.0, 249.0), (412.0, 243.0),
         (420.0, 228.0), (427.0, 208.0), (425.0, 196.0), (392.0, 181.0), (142.0, 181.0)]
LOOP = [(97.0, 188.0), (97.0, 200.0), (143.0, 200.0), (143.0, 188.0), (128.0, 188.0), (128.0, 181.0),
        (115.0, 181.0), (115.0, 188.0)]
LOOP_HOLE = [(102.0, 191.5), (138.0, 191.5), (138.0, 197.0), (102.0, 197.0)]
SLOTS = [(177.0, 246.0), (259.0, 327.0)]         # the upper's two long slots (right), H 157-164
SLOT_H = (157.0, 164.5)
DOOR = (102.0, 153.0, 157.0, 179.0)              # the forward ejection chute's door, right side
BUTTON = (385.0, 398.0, 117.0, 128.0)            # the takedown button (both sides), light grey
MAG_WELL = (437.0, 512.0, 37.0)
MAG_LIPS = (470.0, 99.0)                         # GoM's STANAG: lips 62 mm up the well (an AR well's depth)
# the barrel ahead of the nose (S1, R4): barrel, the flash hider's three rings and cage
BARREL = [(110.0, 0.0), (110.0, 7.5), (41.0, 7.5), (41.0, 0.0)]
HIDER = [(41.0, 0.0), (41.0, 8.5), (38.0, 8.5), (38.0, 11.0), (35.0, 11.0), (35.0, 9.0), (32.0, 9.0), (32.0, 11.0),
         (29.0, 11.0), (29.0, 9.5), (26.0, 9.5), (24.0, 11.0), (3.0, 11.0), (0.0, 9.5), (0.0, 0.0)]
LUG = (45.0, 72.0, 127.0, 139.0)                 # the clamp-on bayonet lug's block under the barrel
# the cocking handle (left side, S1): forward; it does not reciprocate
HANDLE_KNOB = [(138.0, 152.0), (138.0, 173.0), (146.0, 175.0), (160.0, 170.0), (162.0, 160.0), (158.0, 152.0)]
HANDLE_SHAFT = (158.0, 206.0, 157.5, 166.5)
HANDLE_SLOT = (160.0, 335.0, 157.0, 165.0)
BAYONET_L = 136.0                                # GoM's knives' origin (the pommel): see points()
CH_TRAVEL = 110.0
DOOR_OUT = 3.0                                   # the chute door's swing, mm out of the right side
# the Tactical's top
RAIL = (106.0, 392.0)
RAIL_FLOOR, RAIL_TOP = 188.0, 197.0              # GUESS
OPTIC_L = 290.0
# GoM's optional Picatinny_Rail_Left / _Right on the Tactical (user, 2026-12-19: "the tactical then takes picatinny
# rails as a part"), its lights and lasers on them: a short bolt-on section on each side of the handguard, as the
# Slovenian F2000 S carries one on its forend's left front (S1), centred at TAC_SIDE_L half way up the handguard; the
# MDRx's sections (build_mdr.py: 48.8 mm, five crossbars, two screws). Its base is sunk 2 mm into the curved side
# and is as thick as the side's bulge over its footprint, so it meets the polymer all round (side_rail_fit).
TAC_SIDE_L, SIDE_RAIL_LEN, SIDE_TEETH = 165.0, 48.8, 3.0
SIGHT_TOP = RAIL_TOP + 38.0
# the LG1 (GUESS: proportions of G1 / G2)
# The LG1 (remodel pass 3): read on a pixel grid over G1 (Small Arms Review, 750 px, the only level side photo of a
# real one; tmp/f2000/g1_right.png), scaled by the rifle in it (butt to flash hider 684 px = 688 mm: 0.994 px a mm,
# hider tip x 695, bore row 128). The first guess (axis H 104, radius 24, muzzle behind the rifle's) was wrong: the
# tube is 53 mm across on an axis 59 mm under the bore and runs 43 mm past the flash hider; a ribbed grip shroud
# under its rear, a bracket clamping the rifle's barrel ahead of the nose with a short rail on its side, and a big
# trigger loop hanging 65 mm under the rifle's guard. Still guesses at this size: every width, the breech, the
# leaf sight (not modelled).
GL_AXIS = 86.0
GL_MUZZLE = -43.0
GL_BARREL = [(226.0, 0.0), (226.0, 26.5), (-4.0, 26.5), (-6.0, 24.8), (GL_MUZZLE + 1.0, 24.8), (GL_MUZZLE, 23.5),
             (GL_MUZZLE, 20.3), (0.0, 20.3), (0.0, 0.0)]
GL_SHROUD = [(226.0, 62.0), (226.0, 92.0), (60.0, 92.0), (52.0, 64.0), (54.0, 54.0), (62.0, 47.0), (140.0, 44.0),
             (200.0, 50.0), (226.0, 58.0)]
GL_BRACKET = [(222.0, 128.0), (222.0, 150.0), (179.0, 153.0), (150.0, 152.0), (60.0, 150.0), (52.0, 143.0),
              (52.0, 112.0), (60.0, 109.0), (222.0, 109.0)]
GL_SIDE_RAIL = (75.0, 156.0, 117.5)          # the bracket's short side rail: its ends and centre line
# The LG1's flip-up ladder sight (Wikipedia: "a basic flip-up ladder sight"; user, 2026-12-19: model it, raised while
# the launcher is in use). Raised, read on a 5 mm grid over FN's own picture of the gun with the launcher
# (references/f2000/search/fn_f2000_fcs_fire_control_system_grenade_launcher/13.jpg, 1.214 px a mm from the gun's
# 688 mm; tmp grid ladder_grid.png): a plain dark blade on the gun's left, its root hidden behind the barrel at the
# bracket's top about 64 mm behind the muzzle, leaning 14 degrees forward, its top 236 mm up (H), 8 mm wide at the root (6 read it too thin beside the photo).
# GUESSES: its thickness and side offset, and the folded state: no photo shows it folded, and there is no room to
# lie it along the bracket (the rifle's shell behind the pin, open air ahead), so the rifle's body shows none (folded
# flush into the bracket) and only F2000GL_BODY_LG, the launcher weapon's model, carries it raised.
GL_LEAF = [(60.0, 148.0), (68.0, 148.0), (46.0, 236.0), (39.5, 236.0)]     # 8 mm at the root, 6.5 at the top
GL_LEAF_X, GL_LEAF_PIN = (12.0, 14.0), (64.0, 151.0)
GL_FRAME = [(197.0, 53.0), (197.0, 112.0), (238.0, 112.0), (238.0, 104.0), (250.0, 76.0), (250.0, 53.0)]
# the loop: a thick front part under the frame (L 197-237), the opening behind it (G1: x 990-1150)
GL_GUARD = [(197.0, 55.0), (200.0, 38.0), (212.0, 16.0), (232.0, 2.0), (260.0, -2.0), (288.0, -1.0), (301.0, 10.0),
            (308.0, 35.0), (307.0, 66.0), (205.0, 66.0)]
GL_GUARD_HOLE = [(237.0, 58.0), (238.0, 40.0), (244.0, 22.0), (256.0, 10.0), (272.0, 8.0), (288.0, 10.0), (297.0, 20.0),
                 (299.0, 38.0), (298.0, 58.0)]
GL_TRIGGER = [(236.0, 62.0), (238.0, 45.0), (242.0, 35.0), (247.0, 30.0), (250.0, 33.0), (247.0, 45.0), (246.0, 62.0)]
GL_NOSE = [(86.0, 136.0), (90.0, 128.0), (226.0, 128.0), (226.0, 136.0)]

GUNS = ("F2000", "F2000TAC", "F2000GL")


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="polymer", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def box(b, La, Lb, Ha, Hb, xa, xb, mat="polymer", bevel=0.0):
    ya, yb = sorted((L0 - La, L0 - Lb))
    return b.box(min(xa, xb), max(xa, xb), ya, yb, Ha - H0, Hb - H0, mat=mat, bevel=bevel)


def lathe(b, profile, axis_h, seg=16, mat="barrel", phase=0.5):
    b.lathe("y", (0, 0, axis_h - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=phase)


def gp(L, H, x=0.0):
    yy, zz = P(L, H)
    return [round(x * K, 4) + 0.0, round(yy * K, 4) + 0.0, round(zz * K, 4) + 0.0]


# ---- the shell (remodel pass 1, 2026-12-19: user, "those look horrible"; the first pass extruded flat slabs).
# One lofted skin from the nose to the butt: at each station L a closed section between BOT(L) and TOP(L), a
# superellipse of half width WIDTH(L) and exponent POWER(L) (2 = an ellipse, 4.5 = a box with round corners), its
# upper part drawn in to ROOF_W above ROOF_H ahead of the cheek hump (the upper's flat-sided roof under the sight
# cover). A doubled L is a step (the magazine well, the handguard's rear). Half widths are still GUESSES.
TOP = [(84.0, 160.0), (97.0, 161.0), (99.0, 164.0), (100.0, 178.0), (104.0, 183.0), (392.0, 183.0), (426.0, 198.0),
       (434.0, 193.2), (446.0, 192.8), (458.0, 191.3), (470.0, 188.4), (482.0, 183.8), (494.0, 174.1),
       (506.0, 172.4), (600.0, 172.0),
       (640.0, 175.0), (676.0, 175.0)]
BOT = [(84.0, 140.0), (86.0, 136.0), (88.0, 130.0), (95.0, 118.0), (100.0, 110.0), (110.0, 95.0), (120.0, 80.0),
       (140.0, 72.0), (160.0, 68.0), (200.0, 64.0), (230.0, 62.0), (236.0, 68.0), (238.0, 104.0), (437.0, 106.0),
       (437.01, 37.0), (512.0, 37.0), (512.01, 28.0), (520.0, 25.0), (600.0, 11.0), (650.0, 2.0), (676.0, 3.0)]
BOT_GL = [(84.0, 140.0), (86.0, 136.0), (90.0, 128.0), (222.0, 128.0), (238.0, 104.0)] + BOT[13:]
# remodel pass 3: the handguard is a part of its own (a single loft through its rear step left a pale band down the
# receiver), so the receiver's underside runs on above it and the handguard is lofted separately, its top edge the
# swoosh line read off O1 (H 134 at L 130 falling to 121 at its rear face, L 240), a little wider than the receiver
BOT_UP = [(84.0, 140.0), (86.0, 136.0), (92.0, 126.0), (100.0, 118.0), (120.0, 112.0), (238.0, 106.0)] + BOT[13:]
HG_BOT = [(86.0, 136.5), (88.0, 130.0), (95.0, 118.0), (100.0, 110.0), (110.0, 95.0), (120.0, 80.0), (140.0, 72.0),
          (160.0, 68.0), (200.0, 64.0), (230.0, 62.0), (240.0, 63.0)]
HG_TOP = [(86.0, 137.0), (100.0, 135.5)] + [(L, 134.0 - 0.03 * max(0.0, L - 130.0) ** 1.3)
                                             for L in (130.0, 150.0, 170.0, 190.0, 210.0, 225.0, 240.0)]
HG_W = [(86.0, 13.0), (100.0, 21.5), (130.0, 26.5), (170.0, 27.8), (236.0, 27.2), (240.0, 26.6)]
WIDTH = [(84.0, 14.0), (100.0, 20.0), (130.0, 25.0), (170.0, 27.0), (236.0, 26.5), (262.0, 25.5), (430.0, 25.5),
         (450.0, 26.0), (676.0, 26.0)]
WIDTH_GL = [(84.0, 14.0), (100.0, 19.0), (222.0, 21.0), (262.0, 25.5)] + WIDTH[6:]
POWER = [(84.0, 2.2), (236.0, 2.6), (262.0, 3.2), (430.0, 3.2), (450.0, 4.5), (676.0, 4.5)]
ROOF_H, ROOF_W, ROOF_END = 150.0, 17.0, 430.0
# (remodel pass 1: the front slope, the horn and the rear face from f2000_edges.py's photo tops)
COVER_TOP = [(142.0, 186.0), (146.0, 189.8), (158.0, 198.3), (170.0, 212.3), (182.0, 222.6), (194.0, 232.9),
             (206.0, 242.0), (216.0, 246.8), (235.0, 247.0), (236.0, 238.2), (380.0, 238.4), (382.0, 247.4),
             (405.0, 247.4), (410.0, 239.0), (418.0, 215.0), (422.0, 202.4), (427.0, 198.0)]
COVER_BASE = 181.0
COVER_W = [(142.0, 12.0), (165.0, 16.0), (215.0, 17.0), (405.0, 17.0), (427.0, 13.0)]
RING = 28                                    # points round a section


def at(pts, L):
    """A profile [(L, value)] at L (piecewise linear; a doubled L is a step, read from its far side)."""
    if L <= pts[0][0]:
        return pts[0][1]
    for (l0, v0), (l1, v1) in zip(pts, pts[1:]):
        if l0 <= L <= l1:
            return v1 if l1 - l0 < 0.02 else v0 + (v1 - v0) * (L - l0) / (l1 - l0)
    return pts[-1][1]


def profiles(gun):
    gl = gun == "F2000GL"
    return TOP, (BOT_GL if gl else BOT_UP), (WIDTH_GL if gl else WIDTH)


def half_width(gun, L, H):
    """The shell's half width at (L, H): where a part on its side has to sit."""
    top, bot, width = profiles(gun)
    t, b_, w, pw = at(top, L), at(bot, L), at(width, L), at(POWER, L)
    u = min(1.0, abs((H - (t + b_) / 2.0) / max((t - b_) / 2.0, 0.1)))
    x = w * max(0.0, 1.0 - u ** pw) ** (1.0 / pw)
    if L < ROOF_END and H > ROOF_H:
        x = min(x, ROOF_W + (w - ROOF_W) * max(0.0, (at(top, L) - H) / (at(top, L) - ROOF_H)))
    return x


def hg_half_width(L, H):
    """The handguard's half width at (L, H) (build_handguard's superellipse, exponent 2.5)."""
    t, b_, w = at(HG_TOP, L), at(HG_BOT, L), at(HG_W, L)
    u = min(1.0, abs((H - (t + b_) / 2.0) / max((t - b_) / 2.0, 0.3)))
    return w * max(0.0, 1.0 - u ** 2.5) ** 0.4


def side_rail_fit():
    """(centre H, the base's inner face x (sunk 2 mm), base thickness) of the Tactical's side rail sections."""
    hc = (at(HG_TOP, TAC_SIDE_L) + at(HG_BOT, TAC_SIDE_L)) / 2.0
    half = SIDE_RAIL_LEN / 2.0
    xs = [hg_half_width(TAC_SIDE_L + dl, hc + du) for dl in np.linspace(-half, half, 13)
          for du in np.linspace(-7.8, 7.8, 7)]                     # kit.picatinny's base: 15.6 across
    return hc, min(xs) - 2.0, max(xs) - min(xs) + 2.5


def cap(bm, ring, nxt):
    """An end cap of a loft, wound to face away from its neighbouring ring, as its sides are (remodel pass 3: the
    caps were wound against the sides and culled away: the F2000's nose and the pistols' slide fronts showed open)."""
    face = bm.faces.new(ring)
    face.normal_update()
    a = sum((v.co for v in ring), ring[0].co * 0.0) / len(ring)
    b = sum((v.co for v in nxt), nxt[0].co * 0.0) / len(nxt)
    if face.normal.dot(b - a) > 0:
        face.normal_flip()
    return face


def loft(b, stations, section, mat):
    """Rings section(L) -> [(x, H)] joined into a closed skin with flat ends."""
    bm, rings = b.bm, []
    for L in stations:
        rings.append([bm.verts.new((x, L0 - L, H - H0)) for x, H in section(L)])
    faces = [cap(bm, rings[0], rings[1]), cap(bm, rings[-1], rings[-2])]
    n = len(rings[0])
    for ra, rb in zip(rings, rings[1:]):
        for k in range(n):
            k1 = (k + 1) % n
            faces.append(bm.faces.new((ra[k], ra[k1], rb[k1], rb[k])))
    b._finish([v for r in rings for v in r], faces, mat, 0.0, None)


def stations_of(profs, a, c, step=14.0):
    out = {a, c}
    for pts in profs:
        out |= {L for L, _ in pts if a <= L <= c}
    L = a
    while L < c:
        out.add(round(L, 2))
        L += step
    return sorted(out)


def build_shell(b, gun):
    import math
    top, bot, width = profiles(gun)

    def section(L):
        t, b_, w, pw = at(top, L), at(bot, L), at(width, L), at(POWER, L)
        mid, half = (t + b_) / 2.0, (t - b_) / 2.0
        ring = []
        for k in range(RING):
            a = 2.0 * math.pi * (k + 0.5) / RING
            c, s_ = math.cos(a), math.sin(a)
            x = w * math.copysign(abs(c) ** (2.0 / pw), c)
            H = mid + half * math.copysign(abs(s_) ** (2.0 / pw), s_)
            if L < ROOF_END and H > ROOF_H:
                lim = ROOF_W + (w - ROOF_W) * max(0.0, (t - H) / (t - ROOF_H))
                x = max(-lim, min(lim, x))
            ring.append((x, H))
        return ring

    loft(b, stations_of((top, bot, width, POWER), 84.0, 676.0), section, "polymer")


# The long moulded rib down each side of the upper (remodel pass 2: paint read as nothing): a low ridge at H 141.5
# from the nose to L 425, ending in a teardrop at L 425-446 (O1's grids, S1); it stands 1.8 mm off the shell.
RIB = (104.0, 425.0, 141.5)
RIB_TIP = 446.0


def build_rib(b, gun):
    import math
    a, c, h = RIB

    def ring(L, s, out, half):
        hw = half_width(gun, L, h) - 0.6
        return [(s * (hw + o), h + dh) for o, dh in ((0.0, -half - 0.6), (out, -half), (out, half), (0.0, half + 0.6))]

    for s in (1, -1):
        def section(L, s=s):
            if L <= c:
                pts = ring(L, s, 1.8, 1.0)
            else:                                 # the teardrop: swells to 4.2 high, then closes to a point
                u = (L - c) / (RIB_TIP - c)
                half = max(0.15, 2.1 * math.sin(math.pi * min(1.0, u * 1.25)) ** 0.7 + (1.0 - u) * 0.0)
                pts = ring(L, s, 1.8 + 0.8 * math.sin(math.pi * u), half)
            return pts if s > 0 else pts[::-1]
        stations = stations_of([[(a, 0.0), (c, 0.0)]], a, c, step=16.0) + [c + (RIB_TIP - c) * k / 6.0 for k in range(1, 7)]
        loft(b, stations, section, "polymer")


def build_handguard(b):
    import math

    def section(L):
        t, b_, w = at(HG_TOP, L), at(HG_BOT, L), at(HG_W, L)
        mid, half, ring = (t + b_) / 2.0, max((t - b_) / 2.0, 0.3), []
        for k in range(RING):
            a = 2.0 * math.pi * (k + 0.5) / RING
            c, s_ = math.cos(a), math.sin(a)
            ring.append((w * math.copysign(abs(c) ** (2.0 / 2.5), c), mid + half * math.copysign(abs(s_) ** (2.0 / 2.5), s_)))
        return ring

    loft(b, stations_of((HG_TOP, HG_BOT, HG_W), 86.0, 240.0, step=10.0), section, "polymer")


def build_cover(b):
    import math

    def section(L):
        t, w = at(COVER_TOP, L), at(COVER_W, L)
        ring = [(-w, COVER_BASE - 2.0), (w, COVER_BASE - 2.0)]
        m = 9
        for k in range(m + 1):
            a = math.pi * k / m
            c, s_ = math.cos(a), math.sin(a)
            ring.append((w * math.copysign(abs(c) ** (2.0 / 2.8), c), COVER_BASE + (t - COVER_BASE) * s_ ** (2.0 / 2.8)))
        return ring

    loft(b, stations_of((COVER_TOP, COVER_W), 142.0, 427.0, step=30.0), section, "cover")


# The 1.6x sight's tunnel through the cover (remodel pass 2; user: "vanilla F2000 needs the hole inside the scope"):
# Commons "FN F2000 MGP.jpg" (a Peruvian marine aiming at the camera, 3000 px) shows a round hole high on the cover's
# front slope, Commons-sweep `fn_f2000_rear_view_butt_plate/07.jpg` (3840 px) the oval eyepiece low on its rear face.
# A see-through cone from the front hole (L 200, H 229, radius 6.5 across, 8 high) to the eyepiece (L 416, H 221, 9
# across, 11.5 high), cut with an exact boolean; its wall is the dark interior. Sizes by eye from those photos: GUESSES.
TUNNEL = ((200.0, 230.0, 8.0), (416.0, 222.0, 10.5))
TUNNEL_TALL = 1.0                  # round (user, pass 4: "sight holes should be round")


def boolean_into(b, solid, cutter, keep_mat):
    """Cut `cutter` (a Builder) out of `solid` (a Builder) and append the result to `b`, all in builder mm."""
    import bmesh
    objs = []
    for bld, name in ((solid, "solid"), (cutter, "cut")):
        me = bpy.data.meshes.new(name)
        bld.bm.to_mesh(me)
        bld.bm.free()
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        objs.append(ob)
    mod = objs[0].modifiers.new("cut", 'BOOLEAN')
    mod.operation, mod.object, mod.solver = 'DIFFERENCE', objs[1], 'EXACT'
    me = bpy.data.meshes.new_from_object(objs[0].evaluated_get(bpy.context.evaluated_depsgraph_get()))
    for ob in objs:
        data = ob.data
        bpy.data.objects.remove(ob)
        bpy.data.meshes.remove(data)
    old_f = set(b.bm.faces)
    b.bm.from_mesh(me)
    bpy.data.meshes.remove(me)
    for f in b.bm.faces:
        if f not in old_f and f.material_index != MATS.index("dark"):
            f.material_index = MATS.index(keep_mat)


def tunnel_cutter():
    """The sight's cone, extended 40 mm past both openings so it cuts clean through."""
    (La, Ha, ra), (Lb, Hb, rb) = TUNNEL
    c = kit.Builder()
    d = Vector((0.0, (L0 - Lb) - (L0 - La), Hb - Ha))
    n = d.length
    ext = 40.0
    k = (rb - ra) / n
    xf = (Matrix.Translation(Vector((0.0, L0 - La, Ha - H0))) @
          Vector((0, 1, 0)).rotation_difference(d.normalized()).to_matrix().to_4x4() @
          Matrix.Diagonal((1.0, 1.0, TUNNEL_TALL, 1.0)))
    c.lathe("y", (0, 0, 0), [(-ext, 0.0), (-ext, ra - k * ext), (n + ext, rb + k * ext), (n + ext, 0.0)], seg=24,
            mat="dark", xf=xf)
    return c


def build_sights(b, sl):
    """The Tactical's own folding sights (pass 4; user: "iron sights on F2000 tactical is bad"; the generic
    flip_sights.py pair read as two thin pins). FN's, as on FS2000 Tactical photos (T2 `fn_f2000_with_bayonet_fixed/
    08.jpg` both up, `fn_f2000_trigger_guard_grip_close_up/24.jpg` the front close up): chunky blocks clamped on the
    rail; the front a wide hood of two ears round a post with a side screw at the rail's front end, the rear a thick
    plate with a square peep and a windage knob on its right, near the rail's rear end. Sizes by eye from those
    photos (GUESSES); flip_sights.fold folds them (the spec it reads)."""
    f0, r0 = RAIL[0] + 2.0, RAIL[1] - 24.0
    base = lambda La, Lb: [(La, RAIL_TOP - 1.0), (La, RAIL_TOP + 6.0), (La + 2.0, RAIL_TOP + 8.5),  # noqa: E731
                           (Lb - 2.0, RAIL_TOP + 8.5), (Lb, RAIL_TOP + 6.0), (Lb, RAIL_TOP - 1.0)]
    bt = RAIL_TOP + 8.5
    # front: base, the ears' bridge, two ears, the post
    sl(base(f0, f0 + 20.0), half=9.0, bevel=1.0, res=1, mat="dark")
    sl([(f0 + 4.0, bt - 0.5), (f0 + 4.0, bt + 6.0), (f0 + 16.0, bt + 6.0), (f0 + 16.0, bt - 0.5)], half=8.0, bevel=0.8,
       res=0, mat="dark")
    for sd in (1, -1):
        sl([(f0 + 4.0, bt - 0.5), (f0 + 4.0, bt + 19.0), (f0 + 6.0, bt + 23.0), (f0 + 14.0, bt + 23.0), (f0 + 16.0, bt + 19.0),
            (f0 + 16.0, bt - 0.5)], half=2.5, bevel=0.8, res=0, mat="dark", x0=sd * 5.5)
    sl([(f0 + 8.5, bt - 0.5), (f0 + 8.5, bt + 13.5), (f0 + 11.5, bt + 13.5), (f0 + 11.5, bt - 0.5)], half=1.2, bevel=0.3,
       res=0, mat="dark")
    b.lathe("x", (0, L0 - (f0 + 10.0), RAIL_TOP + 3.5 - H0), [(9.0, 0.0), (9.0, 2.6), (11.0, 2.6), (11.0, 0.0)], seg=10,
            mat="steel")
    # rear: base, the plate's two sides, its top bar and its sill (a 4 x 4 mm peep between), the windage knob
    sl(base(r0, r0 + 22.0), half=9.0, bevel=1.0, res=1, mat="dark")
    pa, pb = r0 + 8.0, r0 + 14.0
    for sd in (1, -1):
        sl([(pa, bt - 0.5), (pa, bt + 15.5), (pa + 1.5, bt + 17.5), (pb - 1.5, bt + 17.5), (pb, bt + 15.5), (pb, bt - 0.5)],
           half=3.0, bevel=0.6, res=0, mat="dark", x0=sd * 5.0)
    sl([(pa, bt + 13.5), (pa, bt + 17.5), (pb, bt + 17.5), (pb, bt + 13.5)], half=2.5, bevel=0.4, res=0, mat="dark")
    sl([(pa, bt - 0.5), (pa, bt + 9.5), (pb, bt + 9.5), (pb, bt - 0.5)], half=2.5, bevel=0.4, res=0, mat="dark")
    b.lathe("x", (0, L0 - (r0 + 11.0), RAIL_TOP + 3.5 - H0), [(-9.0, 0.0), (-9.0, 4.0), (-13.5, 4.0), (-13.5, 0.0)],
            seg=14, mat="dark")
    spec = lambda La, Lb, ap: {"L": (La - 0.6, Lb + 0.6), "above": bt + 0.15, "to": bt, "kind": "collapse",  # noqa: E731
                               "aperture": ap}
    return {"front": spec(f0 + 4.0, f0 + 16.0, (f0 + 10.0, bt + 13.5)), "rear": spec(pa, pb, ((pa + pb) / 2.0, bt + 11.5))}


def build_body(gun):
    b = kit.Builder()
    sights = {}
    build_shell(b, gun)
    if gun != "F2000GL":
        build_handguard(b)
    build_rib(b, gun)
    slab(b, BUTT, half=W_STOCK + 1.5, bevel=6.0, res=2, mat="rubber")
    slab(b, LOWER, [THUMB, GUARD], half=W_LOWER, bevel=4.5, res=2, mat="grip")
    slab(b, TRIGGER, half=TRIGGER_W, bevel=3.0, res=2, mat="trigger")
    sL, sa, sb, sr = SELECTOR
    b.lathe("z", (0, L0 - sL, 0), [(sa - H0, sr - 0.8), (sa - H0 + 0.8, sr), (sb - H0 - 0.8, sr), (sb - H0, sr - 0.8)],
            seg=28, mat="dark")
    La, Lb, Ha, Hb = BUTTON
    hw = half_width(gun, (La + Lb) / 2.0, (Ha + Hb) / 2.0)
    box(b, La, Lb, Ha, Hb, -(hw + 1.2), hw + 1.2, mat="steel", bevel=0.8)
    # the barrel, flash hider
    lathe(b, BARREL, BORE, seg=14)
    lathe(b, HIDER, BORE, seg=16)
    if gun == "F2000GL":
        lathe(b, GL_BARREL, GL_AXIS, seg=24, mat="metal")
        slab(b, GL_SHROUD, half=24.0, bevel=6.0, res=2, mat="metal")
        slab(b, GL_BRACKET, half=17.0, bevel=2.5, res=1, mat="metal")
        La, Lb, Hc = GL_SIDE_RAIL
        ya, yb = sorted((L0 - Lb, L0 - La))
        for sd in (1, -1):
            kit.picatinny(b, ya, yb, lambda u, h, yy, sd=sd: Vector((sd * (17.0 + h - 0.5), yy, Hc - H0 + u)),
                          base_h=1.5, tooth_h=3.0, mat="dark")
        slab(b, GL_FRAME, half=18.0, bevel=3.0, res=1, mat="metal")
        slab(b, GL_GUARD, [GL_GUARD_HOLE], half=5.0, bevel=1.5, res=1, mat="metal")
        slab(b, GL_TRIGGER, half=3.0, bevel=0.6, mat="dark")
    else:
        # the clamp-on bayonet lug: two steel bands round the barrel and the block under it
        La, Lb, Ha, Hb = LUG
        for a, c in ((La, La + 6.0), (Lb - 6.0, Lb)):
            lathe(b, [(c, 0.0), (c, 10.0), (a, 10.0), (a, 0.0)], BORE, seg=12, mat="steel")
        box(b, La, Lb, Ha, Hb, -6.0, 6.0, mat="steel", bevel=1.0)
        box(b, La - 2.0, Lb + 2.0, Ha - 3.0, Ha + 1.0, -3.5, 3.5, mat="steel", bevel=0.6)
    if gun == "F2000TAC":
        for La, Lb in ((150.0, 172.0), (340.0, 362.0)):                     # the rail's two feet on the deck
            box(b, La, Lb, 181.0, RAIL_FLOOR + 0.5, -9.0, 9.0, mat="metal", bevel=0.8)
        ya, yb = sorted((L0 - RAIL[1], L0 - RAIL[0]))
        kit.picatinny(b, ya, yb, lambda u, h, yy: Vector((u, yy, RAIL_FLOOR - H0 + h)), base_h=6.5,
                      tooth_h=RAIL_TOP - RAIL_FLOOR - 5.5, mat="dark")
        sl = lambda outline, **kw: slab(b, outline, **kw)       # noqa: E731
        sights.update(build_sights(b, sl))
    else:
        cover = kit.Builder()
        build_cover(cover)
        # the eyepiece: a thick round tube standing 14 mm out of the cover's rear face (pass 5, the real photo
        # `fn_f2000_rear_view_butt_plate/07.jpg`: about as wide as the cover there, its wall a third of its radius)
        # (cut on its own: a solid overlapping the cover in one mesh empties the exact boolean)
        boolean_into(b, cover, tunnel_cutter(), "cover")
        (_, _, _), (Lb, Hb, _) = TUNNEL
        tube = kit.Builder()
        tube.lathe("y", (0, L0 - (Lb + 1.0), Hb - H0), [(-13.0, 0.0), (-13.0, 13.3), (-11.8, 14.5), (11.0, 14.5),
                                                         (11.0, 0.0)], seg=24, mat="cover")
        boolean_into(b, tube, tunnel_cutter(), "cover")
        slab(b, LOOP, [LOOP_HOLE], half=4.0, bevel=1.0, mat="dark")
    return b.to_object(gun + "_BODY"), sights


def build_side_rail(gun, s):
    """The Tactical's short Picatinny section for GoM's Picatinny_Rail_Left (s = +1) / _Right (-1): origin on its
    base's inner face at the rail's centre, crossbars standing out along s * X, two screws in the outer gaps."""
    _, _, base = side_rail_fit()
    b = kit.Builder()
    half = SIDE_RAIL_LEN / 2.0
    kit.picatinny(b, -half, half, lambda u, h, yy: Vector((s * h, yy, u)), base_h=base, tooth_h=SIDE_TEETH,
                  mat="dark")
    for yy in (-15.0, 15.0):
        b.lathe("x", (0, yy, 0), [(s * base, 0), (s * base, 2.2), (s * (base + 1.3), 2.2), (s * (base + 1.7), 1.6),
                                  (s * (base + 1.7), 0)], seg=8, mat="metal")
    return b.to_object("%s_RAIL_%s" % (gun, "LEFT" if s > 0 else "RIGHT"))


def build_leaf():
    """The LG1's ladder sight leaf, raised, with its pin boss on the bracket's top left."""
    b = kit.Builder()
    xa, xb = GL_LEAF_X
    slab(b, GL_LEAF, half=(xb - xa) / 2.0, bevel=0.3, mat="dark", x0=(xa + xb) / 2.0)
    pl, ph = GL_LEAF_PIN
    b.lathe("x", (0, L0 - pl, ph - H0), [(xa - 1.5, 0.0), (xa - 1.5, 3.2), (xb + 1.5, 3.2), (xb + 1.5, 0.0)], seg=12,
            mat="metal")
    return b.to_object("F2000GL_LEAF")


def joined(name, parts):
    """One mesh object from copies of `parts` (their UVs kept), as build_a91m_proto.py's."""
    copies = []
    for o in parts:
        c = o.copy()
        c.data = o.data.copy()
        bpy.context.scene.collection.objects.link(c)
        copies.append(c)
    bpy.ops.object.select_all(action='DESELECT')
    for c in copies:
        c.select_set(True)
    bpy.context.view_layer.objects.active = copies[0]
    bpy.ops.object.join()
    copies[0].name = copies[0].data.name = name
    return copies[0]


def build_bolt(gun):
    """The forward ejection chute's door on the right (-X), on the shell's side; `bolt_fired` pushes it out."""
    b = kit.Builder()
    La, Lb, Ha, Hb = DOOR
    hw = half_width(gun, (La + Lb) / 2.0, Ha + 2.0)
    box(b, La + 0.5, Lb - 0.5, Ha + 0.5, Hb - 0.5, -(hw + 0.5), -(hw - 4.0), mat="grip", bevel=0.4)
    return b.to_object(gun + "_BOLT")


def build_handle(gun):
    b = kit.Builder()
    hw = half_width(gun, 150.0, 163.0)
    slab(b, HANDLE_KNOB, half=6.0, bevel=1.5, res=1, mat="dark", x0=hw + 6.0)
    La, Lb, Ha, Hb = HANDLE_SHAFT
    box(b, La, Lb, Ha, Hb, hw - 3.0, hw + 3.0, mat="dark", bevel=0.8)
    return b.to_object(gun + "_HANDLE")


# ==================================================================================================
# Painting
# ==================================================================================================

def pin(col, L, H, sel, cL, cH, r=2.4):
    d = np.hypot(L - cL, H - cH)
    col[sel & (d < r) & (d > r - 0.8)] *= 0.4
    col[sel & (d <= r - 0.8)] = (120, 120, 118)


def common(maps, col, mat):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    is_metal = np.isin(mat, [MATS.index(m) for m in ("metal", "barrel", "steel")])
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.92 + 0.16 * mott)[..., None]
    streak = kit.vnoise(p * np.array([1.0, 0.08, 1.0]), 0.8, 3)
    col[is_metal] *= (0.92 + 0.16 * streak[is_metal])[..., None]
    col *= (0.97 + 0.08 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    convex = e * np.clip((ao_s - 0.55) / 0.4, 0, 1)
    wear = 40.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5))
    col += (convex * wear)[..., None] * np.array([1.0, 1.0, 1.03])
    col *= (1.0 - 0.3 * e * (1 - np.clip((ao_s - 0.4) / 0.4, 0, 1)))[..., None]
    return col


def paint_body(maps, col, gun):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    x, yy, zz = p[..., 0], p[..., 1], p[..., 2]
    L, H = L0 - yy, zz + H0
    left, right = n[..., 0] > 0.3, n[..., 0] < -0.3
    side = left | right
    shell = (mat == MATS.index("polymer")) & side
    stock = shell & (L > 437.0)
    grip = (mat == MATS.index("grip")) & side
    rr = kit.rounded_rect
    # the upper's long slots (right) and the cocking handle's slot (left)
    for La, Lb in SLOTS:
        col[shell & right & rr(L, H, La, Lb, SLOT_H[0], SLOT_H[1], 3.5)] = 8
    La, Lb, Ha, Hb = HANDLE_SLOT
    col[shell & left & rr(L, H, La, Lb, Ha, Hb, 3.5)] = 8
    # the ejection chute's door frame, the seam along the upper, the moulded rib with its arrowhead under it, the
    # diagonal seam behind the cover
    La, Lb, Ha, Hb = DOOR
    col[shell & right & rr(L, H, La - 1.5, Lb + 1.5, Ha - 1.5, Hb + 1.5, 2.0) & ~rr(L, H, La, Lb, Ha, Hb, 1.5)] *= 0.45
    col[shell & (np.abs(H - 147.0) < 0.7) & (L > 97.0) & (L < 345.0)] *= 0.5
    col[shell & (np.abs((H - 147.0) - (L - 335.0) * 0.62) < 0.8) & (L > 335.0) & (L < 425.0)] *= 0.5
    # the handguard's swoosh (its upper edge) and the shadow under the upper's overhang
    col[grip & (H > 103.0) & (H < 113.0)] *= 0.55
    # stock: the butt pad's seam, the two sling slots, the FN roundel, screws, the magazine housing's seam
    col[stock & (np.abs(L - 670.0) < 0.7)] *= 0.5
    for cH in (104.0, 93.0):
        col[stock & rr(L, H, 630.0, 665.0, cH - 1.6, cH + 1.6, 1.5)] = (150, 150, 146)
    col[stock & rr(L, H, 622.0, 668.0, 96.5, 100.5, 2.0)] *= 1.2
    d = np.hypot((L - 484.0) / 1.25, H - 71.0)
    col[stock & (d < 14.0) & (d > 12.4)] *= 0.5
    col[stock & kit.text_mask(L, H, "FN", 492.0, 67.0, 8.0)] *= 0.55
    col[stock & (np.abs((L - 500.0) + (H - 100.0) * 0.28) < 0.8) & (H > 28.0) & (H < 105.0)] *= 0.55
    col[stock & (np.abs(H - 107.0) < 0.7) & (L > 437.0) & (L < 672.0)] *= 0.6
    for cL, cH in ((528.0, 29.0), (518.0, 97.0), (498.0, 98.0), (477.0, 98.0), (463.0, 98.0), (446.0, 98.0)):
        pin(col, L, H, stock, cL, cH, 2.2)
    for cL, cH in ((423.0, 124.0), (252.0, 122.0), (333.0, 99.0), (390.0, 31.0), (277.0, 66.0), (156.0, 79.0)):
        pin(col, L, H, shell | grip, cL, cH, 2.2)
    # the selector bar's ribs (O1: across its rear half)
    sel = (mat == MATS.index("dark")) & (L > 264.0) & (L < 305.0) & (H > 70.0) & (H < 76.5)
    col[sel & (L > 276.5) & (L < 292.5) & (np.mod(L, 1.6) < 0.6)] *= 0.45
    # the takedown button's ribs
    st = (mat == MATS.index("steel")) & side & (L > 380.0)
    col[st & (np.mod(L, 2.4) < 0.8)] *= 0.7
    # flash hider: the cage's slots, the bore
    bar = mat == MATS.index("barrel")
    rb = np.hypot(x, zz - (BORE - H0))
    ang = np.mod(np.arctan2(x, zz - (BORE - H0)) / (2 * np.pi) * 4.0, 1.0)
    col[bar & (L > 5.0) & (L < 23.0) & (rb > 9.0) & (np.abs(ang - 0.5) < 0.16)] = 8
    col[bar & (rb < 3.6) & (L < 1.0)] = 6
    if gun == "F2000GL":
        met = mat == MATS.index("metal")
        rg = np.hypot(x, zz - (GL_AXIS - H0))
        tube = met & (L < 226.0) & (rg > 21.0)
        col[tube & (L > 60.0) & (L < 200.0) & (np.mod(L + (zz - (GL_AXIS - H0)) * 0.6, 24.0) < 6.0)
            & (np.abs(n[..., 0]) > 0.5)] *= 0.62
        col[met & (rg < 20.5) & (L < 92.0)] = 6
    # the sight cover: its moulded grooves, the front window under the horn and the rear lens
    cov = mat == MATS.index("cover")
    cs = cov & side
    for h0, k in ((200.0, 0.045), (205.0, 0.07)):
        col[cs & (np.abs(H - (h0 + (L - 395.0) * -k)) < 0.8) & (L > 160.0) & (L < 395.0) & (H < 236.0)] *= 0.5
    col[cs & (np.abs(H - 185.0) < 0.7)] *= 0.55
    # the tunnel's wall: a thin lens ring at each end, a little way in
    dk = mat == MATS.index("dark")
    (La, Ha, _), (Lb, Hb, _) = TUNNEL
    tun = dk & (L > La - 30.0) & (L < Lb + 30.0) & (H > 195.0)
    col[tun] = 10
    col[tun & ((np.abs(L - (La + 14.0)) < 1.2) | (np.abs(L - (Lb - 10.0)) < 1.2))] = (40, 62, 80)


def paint(maps, kind, gun):
    mat = maps["mat"]
    col = np.zeros(maps["pos"].shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    if kind == "body":
        paint_body(maps, col, gun)
    return np.clip(common(maps, col, mat), 0, 255)


def texture(objects, contexts, kinds, size, path, gun):
    bake = max(size * 4, kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, ctx, kind in zip(objects, contexts, kinds):
        maps = kit.bake_maps(ob, ctx, bake)
        c = paint(maps, kind, gun)
        m = maps["cover"]
        col[m] = c[m]
        cover |= m
    col = kit.dilate(col, cover, 4 * (bake // size))
    kit.save_png(col, size, path)


# ==================================================================================================
# Attachment points
# ==================================================================================================

def points(gun, bounds):
    muzzle = gp(0.0, BORE)
    pts = {
        "muzzle": {"offset": muzzle, "rotate": [-90.0, 0.0, -180.0]},
        # GoM's AR mount device and its muzzle parts, 0.0187 behind the muzzle (its M4A1, our AUG A3)
        "canon": {"offset": [0.0, round(muzzle[1] - 0.0187, 4), muzzle[2]], "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_LIPS), "rotate": ZERO},
        "bolt_fired": {"offset": [round(-DOOR_OUT * K, 4), 0.0, 0.0], "rotate": ZERO},
        "handle_back": {"offset": [0.0, round(-CH_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }
    notes = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of "
                 "the pistol grip (L %.0f, H %.0f)" % (L0, H0),
        "magazine": "GoM's STANAG magazines (the main mod's _GoT models), their feed lips, 62 mm up the well",
        "canon": "GoM's AR mount device and its muzzle parts, 0.0187 behind the muzzle",
        "bolt_fired": "%s_BOLT (the forward ejection chute's door) out %.0f mm real on each shot" % (gun, DOOR_OUT),
        "handle_back": "%s_HANDLE back %.0f mm real, only while racked" % (gun, CH_TRAVEL),
    }
    if gun == "F2000TAC":
        rail_top = (RAIL_TOP - H0) * K
        oy = gp(OPTIC_L, 0)[1]
        pts["rail_up"] = {"offset": [0.0, oy, round(rail_top - 0.0055, 4)], "rotate": ZERO}
        pts["scope"] = {"offset": [0.0, oy, round(rail_top - 0.0032 - 0.001, 4)], "rotate": ZERO}
        notes["scope"] = "GoM's optics on the rail at L %.0f (the SCARs' relation, 1 lower: fit_audit's finding)" % OPTIC_L
        # the side sections; GoM's lights 0.0007 out from the crossbar faces, its lasers 0.0018 out and 0.0008 lower
        # (the MDRx's / Vectors' relations to a rail of this height)
        hc, x0, base = side_rail_fit()
        _, sy, sz = gp(TAC_SIDE_L, hc)
        face, bars = x0 * K, (x0 + base + SIDE_TEETH - 1.0) * K
        pts["rail_left"] = {"offset": [round(face, 4), sy, sz], "rotate": ZERO}
        pts["light_left"] = {"offset": [round(bars + 0.0007, 4), sy, sz], "rotate": ZERO}
        pts["rail_right"] = {"offset": [round(-face, 4), sy, sz], "rotate": ZERO}
        pts["laser_right"] = {"offset": [round(-(bars + 0.0018), 4), sy, round(sz - 0.0008, 4)], "rotate": ZERO}
        notes["rail_left"] = ("GoM's optional side rails drawn as F2000TAC_RAIL_LEFT / _RIGHT on the handguard at "
                              "L %.0f, H %.1f; lights left, lasers right" % (TAC_SIDE_L, hc))
    if gun == "F2000GL":
        pts["muzzle_gl"] = {"offset": gp(GL_MUZZLE, GL_AXIS), "rotate": [-90.0, 0.0, -180.0]}
        notes["muzzle_gl"] = "the LG1's muzzle (the launcher weapon's model takes it as its muzzle)"
    else:
        # GoM's bayonet knives (stand-ins: the F2000's own knife is not modelled) have their origin at the pommel:
        # on GoM's M4A1 it is 167 mm behind the muzzle and 31 mm under the bore, the ring on the flash hider. The
        # F2000's lug is only 45-72 mm behind its muzzle, so with the ring on the hider the knife's grip ends at the
        # handguard's nose, as in FN's brochure photo (B1); pass 3: 6 mm forward, the M9's pommel just touching.
        pts["bayonet"] = {"offset": gp(BAYONET_L, BORE - 31.5), "rotate": ZERO}
        notes["bayonet"] = ("GoM's bayonet knives, ring on the flash hider; the real lug is the block at "
                            "L %.0f-%.0f" % LUG[:2])
    pts["_notes"] = notes
    pts["_extras"] = {"handgun_hold": False, "photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K,
                      "length_mm": 688.0}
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
    for gun in GUNS:
        body, sights = build_body(gun)
        bolt, handle = build_bolt(gun), build_handle(gun)
        rails = [build_side_rail(gun, 1), build_side_rail(gun, -1)] if gun == "F2000TAC" else []
        leaf = [build_leaf()] if gun == "F2000GL" else []
        kit.unwrap([body, bolt, handle] + rails + leaf, 0.005)
        texture([body, bolt, handle] + rails + leaf,
                [[body, handle], [body, bolt], [body, handle]] + [[r] for r in rails] + [[x, body] for x in leaf],
                ["body", "bolt", "handle"] + ["rail"] * len(rails) + ["leaf"] * len(leaf), 256,
                os.path.join(TEX_DIR, gun + ".png"), gun)
        objs = [body, bolt, handle] + rails
        if leaf:                     # the launcher weapon's body: the same body with the leaf raised
            objs.append(joined("F2000GL_BODY_LG", [body, leaf[0]]))
            bpy.data.objects.remove(leaf[0])
        if sights:
            objs += flip_sights.states(body, sights, K, L0, H0)[1:]
        bounds = {o.name: kit.bounds_of(o) for o in objs}
        with open(os.path.join(HERE, gun.lower() + "_points.json"), "w") as fh:
            json.dump(points(gun, bounds), fh, indent=2)
            fh.write("\n")
        kit.export(objs, os.path.join(FIRE_DIR, "GunsOfTienPost93_%s.fbx" % gun))
        for name, bd in bounds.items():
            print("%s %-18s tris %5d  min %s  max %s" % (gun, name, bd["tris"], bd["min"], bd["max"]))
        for o in objs:
            bpy.data.objects.remove(o)


if __name__ == "__main__":
    main()
