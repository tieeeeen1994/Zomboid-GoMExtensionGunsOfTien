"""M7 rifle and M8 carbine (SIG MCX-SPEAR, 6.8x51mm): models and textures for GoM Extension: Guns of Tien's Post-93
add-on (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_m7.py [-- --samples 8]

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_M7.fbx    M7_BODY, M7_BOLT (the carrier in the port), M7_STOCK (origin
                                                           at its hinge pin: it folds onto the left side),
                                                           M7_CHARGING_HANDLE (the rear T-handle)
    M/models_X/weapons/firearms/GunsOfTienPost93_M8.fbx    M8_BODY (its stock does not fold: part of the body), M8_BOLT,
                                                           M8_CHARGING_HANDLE
    M/models_X/weapons/magazines/GunsOfTienPost93_M7_magazines.fbx   68x51Magazine20_M7, 68x51Magazine25_M7
    M/models_X/weapons/parts/GunsOfTienPost93_M7_parts.fbx  68x51_Muzzle_Mount_Device, SLX68_Suppressor,
                                                           SLX68_Suppressor_Short (origin at `canon`)
    M/textures/weapons/GunsOfTienPost93/M7.png, M8.png (1024), M7_parts.png (512)
    scripts/post93/m7_points.json                          attachment points of both guns (game space)

The US Army's M7 (XM5 / XM7, SIG's MCX-SPEAR; chosen 2022, fielded 2024) and its carbine the M8 (XM8, 2026): user,
2026-12-14, "let's implement the four of them". Coverage of every part by photo: docs/m7_coverage.md.

Measured on M1 = references/m7/m1_army_left.png (the Army's XM5 photo, the LEFT side, muzzle left, SLX suppressor
fitted): 2.0126 px a mm from the top rail's pitch (10.0076 mm, FFT over 50 teeth); the gun is then 918 mm long
against the published 36 in with suppressor, and the can 43 mm across and 175 mm long (SIG's SLX: 7 in). Frame (L, H)
mm: L back from the handguard's front (column 411), H up with the bore at H 100 (row 113.25, the can's axis). The
photo is level (the rail's teeth keep one row). Outline by column and row: `python -I scripts/post93/photo_edges.py
m7 ...`. The right side is R1 = references/m7/r1_sig13_right.jpg (SIG's 13 in MCX-SPEAR, `photo_edges.py m7r`, the
same frame), fine detail S1 = references/m7/s1_left_4px.png (SIG's 16 in gun at 4 px a mm: `spear16`, L + 47.7).

Estimates, named: every width (no straight top view found: handguard 42, upper receiver 39, lower 35, grip 29, stock
38, magazine 29 mm, from the AR-10 class's known sizes and 3/4 photos by eye); the flash hider under the can (M1
hides it: S1's taper-mount hider, its rear at the can's rear shoulder); the bolt's travel; the 25-round magazine's
length (the 20's plus five rounds).
"""

import sys as _sys
_sys.dont_write_bytecode = True
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_mp7 as kit  # noqa: E402
import build_saiga12 as sg  # noqa: E402  (loft, round_rect, cut: they read this module's L0 / H0 through `sg`)
import flip_sights  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
FBX_DIR = os.path.join(MEDIA, "models_X/weapons/firearms")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M7_magazines.fbx")
FBX_PARTS = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_M7_parts.fbx")
POINTS_JSON = os.path.join(HERE, "m7_points.json")
SLOTS = os.path.join(kit.ROOT, "references/m7/m1_slots.npy")      # the handguard's slots off M1, 0.5 mm a cell

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["tan", "fde", "grip", "black", "steel", "mag", "rubber", "dark", "can", "cover", "brass"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 500.0, 50.0                 # the pistol grip's rear-top (GoM's rifle origin rule)
sg.L0, sg.H0 = L0, H0
WH = 21.0                            # half widths (estimates, see the docstring): handguard
WR = 19.5                            # upper receiver
WL = 17.5                            # lower receiver
WS = 19.0                            # stock
WM = 14.5                            # magazine
RAIL_FACE = 141.3                    # the top rail's mounting face (bar tops 146.3, valleys 143.8 on M1)
CANON = -22.0                        # the SLX's rear shoulder on M1: muzzle parts are drawn over the hider from here
HIDER = 51.0                         # S1's taper-mount flash hider
BOLT_TRAVEL = 80.0                   # a guess: the port is 84 mm long
HANDLE_TRAVEL = 75.0                 # the rear charging handle's pull (a guess, an AR-10's is about 3 in)
STOCK_PIVOT = (559.0, 100.0)         # a point on the hinge pin
HINGE_X = 20.5                       # the pin stands at the receiver's left wall: the folded stock lies beside it
MAG_O = (305.0, 62.0)                # the magazines' origin: the front of the lips, inside the well
MAG25 = 26.0                         # the 25's extra length: five rounds of a staggered column (an estimate)


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="tan", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the bore at height H: profile [(L, radius)]."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def disc_x(b, L, H, r, x0, x1, seg=20, mat="black"):
    x0, x1 = sorted((x0, x1))
    b.lathe("x", G(L, H), [(x0, 0.0), (x0, r), (x1, r), (x1, 0.0)], seg=seg, mat=mat)


def circle(L, H, r, n=16):
    return [(L + r * math.cos(2 * math.pi * i / n), H + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def ellipse(L, H, a, c, n=16):
    return [(L + a * math.cos(2 * math.pi * i / n), H + c * math.sin(2 * math.pi * i / n)) for i in range(n)]


def sh(points, d):
    """An outline moved d mm back along the gun."""
    return [(L + d, H) for L, H in points]


# ---------------------------------------------------------------------------------------------- the profiles (M1)
# the M7's handguard: L 0-283, its belly H 77.8 to L 225, the chin under the receiver's front down to H 67.3
# (photo_edges.py m7 by column); top = the rail's base
HG_BELLY, HG_CHIN = 77.8, 67.3
# pass 1: two steps across the gun, as an AR's upper: the body to H 126, the narrower riser under the rail above it
UPPER = [(281.0, 79.0), (281.0, 126.0), (514.0, 126.0), (516.0, 122.0), (516.0, 93.0), (511.0, 84.0), (500.0, 79.0)]
RISER = [(281.0, 122.0), (281.0, RAIL_FACE), (514.0, RAIL_FACE), (515.5, 139.0), (515.5, 122.0)]
# the raised housing of the left charging handle's channel along the upper (M1: its edges at H 96.5 and 111)
CHANNEL = [(300.0, 96.5), (300.0, 111.0), (474.0, 111.0), (486.0, 104.0), (490.0, 96.5)]
# the tan bracket behind the upper with its oval window, and the lower's rear running up to the hinge
BRACKET = [(513.0, 116.5), (513.0, 130.0), (520.0, 130.0), (538.0, 127.5), (546.5, 126.5), (546.5, 116.5)]
LOWER_REAR = [(497.0, 61.4), (515.0, 61.4), (520.0, 63.4), (530.0, 69.8), (540.0, 78.3), (547.0, 84.0), (547.0, 118.5),
              (512.0, 118.5), (505.0, 85.0)]
HINGE = [(544.5, 84.0), (544.5, 127.0), (553.0, 127.0), (556.0, 124.0), (563.0, 124.0), (566.0, 127.0), (572.5, 127.0),
         (572.5, 90.0), (568.5, 86.0), (552.0, 82.5)]
HINGE_KNOB = [(553.0, 77.5), (553.0, 88.0), (568.0, 88.0), (568.0, 77.5)]
# the lower: front lug, magazine well (its mouth slanting from H 31 at the front to H 17.5 at the rear), the flat over
# the trigger, the web down to the grip's beavertail
LOWER = [(281.0, 82.0), (281.0, 70.8), (290.0, 69.8), (300.0, 66.8), (303.5, 66.5), (303.5, 40.0), (301.6, 36.0),
         (302.3, 32.0),
         (304.5, 30.8), (388.0, 17.5),
         (389.0, 38.0), (392.0, 45.5), (440.0, 45.5), (470.0, 46.5), (492.0, 45.0), (497.0, 47.0), (500.0, 49.4),
         (505.0, 60.9), (515.0, 61.4), (516.0, 82.0)]
GUARD_LINE = [(382.0, 21.8), (385.5, 20.8), (388.5, 19.5), (392.0, 17.3), (397.0, 16.4), (402.0, 15.5), (407.0, 14.7), (412.0, 13.9),
              (417.0, 13.5), (422.0, 13.8), (427.0, 14.2), (432.0, 14.8), (437.0, 15.3), (441.0, 15.8), (445.0, 17.0)]
# pass 1 (photo_edges.py --diff): the front edge by column, the toe at its foot, the sole by row
GRIP = [(440.0, 47.0), (440.0, 14.5), (450.0, 13.0), (454.5, 10.0), (456.0, 7.7), (459.0, -3.2), (462.0, -16.6),
        (465.0, -30.1), (466.5, -49.0), (464.6, -51.0), (464.6, -54.5), (467.0, -57.2), (470.5, -57.6), (477.0, -57.0),
        (479.5, -56.0), (495.9, -52.0), (508.8, -48.0), (517.5, -44.6),
        (518.7, -42.0), (517.3, -33.0), (515.0, -22.6), (510.0, -7.2), (505.0, 5.7), (500.0, 16.2), (495.0, 24.1),
        (492.0, 30.0), (491.5, 36.0), (493.0, 41.0), (496.0, 45.5), (500.0, 50.0), (500.0, 56.0), (442.0, 56.0)]
# left side controls (M1): the folding charging handle, bolt catch, magazine release lever, safety
CH_LEFT = [(276.0, 98.0), (276.0, 113.0), (286.0, 117.0), (296.0, 117.0), (299.0, 113.0), (322.0, 113.0),
           (322.0, 97.5), (300.0, 97.0)]
BOLT_CATCH = [(386.0, 64.0), (385.0, 80.0), (387.0, 90.0), (392.0, 93.5), (398.0, 92.0), (400.0, 84.0), (397.0, 72.0),
              (399.0, 64.0)]
MAG_LEVER = [(362.0, 57.5), (362.0, 62.5), (384.0, 64.5), (400.0, 63.0), (400.0, 55.5), (384.0, 55.5)]
SAFETY = [(450.0, 58.5), (450.0, 65.5), (476.0, 64.0), (477.0, 60.5), (476.0, 58.5)]
# right side (R1): port, dust cover (drawn open, hanging under the port), deflector, forward assist, bolt release,
# magazine button
PORT = (312.0, 396.0, 95.0, 114.0)
DEFLECTOR = [(398.0, 104.0), (398.0, 119.0), (403.0, 119.0), (415.0, 106.0), (413.0, 104.0)]
FWD_ASSIST = (458.0, 100.5)
BOLT_RELEASE = [(402.0, 71.0), (402.0, 75.0), (410.0, 77.5), (416.0, 77.0), (416.0, 73.5), (409.0, 71.0)]
MAG_BUTTON = (391.0, 56.5)
# sights and the rear charging handle
FRONT_SIGHT = [(27.0, 143.5), (27.0, 149.0), (29.5, 151.3), (40.0, 151.3), (42.0, 149.0), (42.0, 143.5)]
REAR_SIGHT = [(448.0, 143.5), (448.0, 148.5), (450.0, 150.8), (460.0, 150.8), (462.0, 148.5), (462.0, 143.5)]
# the stock (M1): SIG's folding, telescoping stock where the photo has it
STOCK = [(569.0, 84.0), (569.0, 127.0), (573.0, 129.4), (580.0, 129.4), (660.0, 128.9), (706.0, 128.9), (707.0, 19.8),
         (700.0, 19.1), (690.0, 19.1), (685.0, 20.6), (680.0, 25.6), (675.0, 33.5), (670.0, 43.0), (665.0, 51.9),
         (660.0, 55.4), (640.0, 58.4), (620.0, 61.4), (600.0, 63.4), (585.0, 66.8), (578.0, 68.3), (575.5, 75.0),
         (573.0, 83.0)]
# pass 1: the pad's rear face leans, its foot forward (L 715 at H 60, 717 at 85, 719.3 at 100)
PAD = [(704.0, 129.3), (711.0, 128.5), (716.0, 123.0), (718.2, 112.0), (718.6, 100.0), (717.0, 84.7), (715.0, 58.9),
       (713.0, 38.5), (711.0, 32.5), (708.0, 24.0), (706.0, 20.5), (703.0, 18.8)]
# pass 2 (M1 at 13 px a mm): the length lever, a block at its front and a ribbed tail down to the rear; the stock is a
# frame (top beam, front and rear posts, bottom rail) round a sunk web
LEVER = [(604.5, 92.0), (607.0, 95.0), (620.5, 95.0), (622.0, 92.5), (641.0, 87.5), (650.0, 83.0), (672.0, 76.0),
         (672.0, 72.5), (650.0, 75.5), (641.0, 80.5), (630.0, 79.5), (622.0, 73.0), (618.0, 74.5), (604.0, 84.5)]
RECESS = [(607.0, 90.5), (690.0, 88.0), (697.0, 84.0), (699.0, 60.0), (694.5, 31.0), (690.5, 28.0), (673.0, 52.0),
          (668.0, 58.5), (608.5, 70.5), (606.5, 74.0)]
FRONT_PANEL = [(578.0, 75.0), (578.0, 88.0), (597.0, 88.0), (597.0, 74.0), (592.0, 71.5)]
MAG20 = [(306.0, 66.0), (305.0, 16.7), (304.6, -56.5), (386.5, -56.5), (386.5, 66.0)]
MAG_FOOT = (304.2, 388.4)             # the base plate, front and rear

# pass 2 (S1 at 24 px a mm): the blade on one arc, top at L 424 under the receiver, bowed back to L 426.9, the tip
# forward again at (423.5, 24)
TRIGGER = sg.ribbon(sg.arc3((424.0, 49.0), (426.9, 36.8), (423.5, 24.0)), 3.4, 1.9)


def handguard(b, v):
    """The handguard as a skin over eight-sided sections from its nose back into the receiver."""
    def ring(bottom, top=RAIL_FACE, w=WH):
        return sg.round_rect(w, bottom, top, 9.0, n=2)
    belly, chin = v["belly"], v["chin"]
    stations = [(L, ring(a, z, WH * 0.96 if i == 0 else WH)) for i, (L, a, z) in enumerate(v["nose"])]
    ca, cb = v["chin_at"]
    stations += [(ca, ring(belly - 0.5)), (cb - 5.0, ring(chin + 0.7)), (cb, ring(chin)), (282.0, ring(chin))]
    sg.loft(b, stations, mat="tan")


def build_body(m8=False):
    """m8: the carbine. Its differences are in M8 (see the M8 block below)."""
    v = M8 if m8 else M7
    name = "M8" if m8 else "M7"
    front = v["front"]
    v["sights"] = {}
    b = kit.Builder()
    handguard(b, v)
    # the top rail: its teeth where M1 has them (a tooth at L 498.5-503.3), the base on to the receiver's rear
    kit.picatinny(b, *sorted((P(v["rail"], 0)[0], P(502.3, 0)[0])),
                  lambda u, h, y: Vector((u, y, RAIL_FACE - H0 + h)), base_w=17.2, base_h=2.5, tooth_w=21.2,
                  tooth_h=3.5, mat="tan")
    slab(b, [(500.0, RAIL_FACE - 0.5), (500.0, RAIL_FACE + 2.5), (510.3, RAIL_FACE + 2.5), (510.3, RAIL_FACE - 0.5)],
         half=8.6, bevel=0.5, res=0, mat="tan")
    # barrel, gas block, flash hider (S1's: a ring, the taper, three prongs)
    c = v["canon"]
    lathe_y(b, BORE, [(300.0, 0.0), (300.0, 9.0), (c, 9.0), (c, 0.0)], seg=16, mat="black")
    lathe_y(b, BORE, [(c + 1.0, 0.0), (c + 1.0, 12.5), (c - 6.5, 12.5), (c - 6.5, 11.0), (c - 29.0, 11.0),
                      (c - 30.5, 9.6), (c - HIDER + 1.0, 9.6), (c - HIDER, 8.6), (c - HIDER, 0.0)], seg=18, mat="black")
    v["gas"](b)
    # the receivers
    slab(b, LOWER, half=WL, bevel=2.2, res=2, mat="tan")
    slab(b, RISER, half=14.5, bevel=3.0, res=2, mat="tan")
    slab(b, CHANNEL, half=1.4, bevel=1.0, res=1, mat="tan", x0=WR)
    if not m8:
        slab(b, BRACKET, holes=[ellipse(527.5, 122.6, 8.5, 3.6, 14)], half=12.0, bevel=1.2, res=1, mat="tan")
        slab(b, LOWER_REAR, half=14.0, bevel=2.5, res=2, mat="tan")
        slab(b, HINGE, half=13.0, bevel=1.2, res=1, mat="black")
        slab(b, HINGE_KNOB, half=7.0, bevel=1.5, res=1, mat="black")
        for side in (1, -1):
            disc_x(b, 519.0, 80.0, 8.0, side * 13.0, side * 15.2, seg=20, mat="black")        # the QD sling sockets
    else:
        build_m8_rear(b)
    # grip, guard, trigger
    slab(b, GRIP, half=14.5, bevel=5.5, res=3, mat="grip")
    outer, inner = sg.band(sg.smooth(GUARD_LINE), 4.0)
    b.strip(outer, inner, -7.0, 7.0, mat="tan")
    slab(b, TRIGGER, half=3.0, bevel=0.6, res=1, mat="black")
    # left side controls
    slab(b, CH_LEFT, half=3.2, bevel=1.0, res=1, mat="fde", x0=WR + 2.6)
    slab(b, BOLT_CATCH, half=2.2, bevel=0.6, res=0, mat="black", x0=WL + 1.2)
    slab(b, MAG_LEVER, half=2.0, bevel=0.5, res=0, mat="black", x0=WL + 1.0)
    for side in (1, -1):
        slab(b, SAFETY if side > 0 else [(L - 2.0, H + 1.5) for L, H in SAFETY], half=2.0, bevel=0.6, res=0,
             mat="black", x0=side * (WL + 1.4))
        disc_x(b, 453.0 if side > 0 else 457.0, 62.0 if side > 0 else 63.5, 5.4, side * WL, side * (WL + 3.6), seg=16)
        disc_x(b, 298.5, 74.5, 3.6, side * (WL - 1.0), side * (WL + 1.0), seg=14, mat="cover")   # takedown pins
        disc_x(b, 477.0, 74.5, 3.8, side * (WL - 1.0), side * (WL + 1.0), seg=14, mat="cover")
        disc_x(b, 428.8, 57.8, 2.0, side * (WL - 1.0), side * (WL + 0.5), seg=10, mat="cover")   # trigger pin
        for sL, sH in v["screws"]:                                                            # the handguard's screws
            disc_x(b, sL, sH, 4.2, side * (WH - 1.0), side * (WH + 1.0), seg=14, mat="cover")
    # right side: deflector, forward assist, bolt release, magazine button, the dust cover hanging open
    slab(b, DEFLECTOR, half=3.0, bevel=0.8, res=0, mat="black", x0=-(WR + 1.5))
    b.lathe("x", G(*FWD_ASSIST), [(-(WR + 5.0), 0.0), (-(WR + 5.0), 7.6), (-(WR - 2.0), 7.6), (-(WR - 2.0), 0.0)],
            seg=16, mat="tan")
    b.lathe("x", G(*FWD_ASSIST), [(-(WR + 11.0), 0.0), (-(WR + 11.0), 5.0), (-(WR + 8.0), 5.8), (-(WR + 4.0), 4.6),
                                  (-(WR + 4.0), 0.0)], seg=14, mat="black")
    slab(b, BOLT_RELEASE, half=1.8, bevel=0.5, res=0, mat="black", x0=-(WL + 1.0))
    slab(b, ellipse(MAG_BUTTON[0], MAG_BUTTON[1], 5.0, 9.5, 14), half=1.6, bevel=0.5, res=0, mat="black",
         x0=-(WL + 0.8))
    slab(b, [(PORT[0], 74.0), (PORT[0], 94.0), (PORT[1], 94.0), (PORT[1], 74.0)], half=1.1, bevel=0.4, res=0,
         mat="cover", x0=-(WR + 2.0))
    slab(b, [(PORT[0] + 4.0, 91.0), (PORT[0] + 4.0, 96.5), (PORT[1] - 4.0, 96.5), (PORT[1] - 4.0, 91.0)], half=2.2,
         bevel=0.8, res=0, mat="cover", x0=-(WR + 0.2))                                       # its hinge rod
    # sights, rear charging handle
    # the flip-up sights, built UP (flip_sights.py; M1 shows them folded: a base to H 151.3). The M7's front on the
    # handguard's rail (M1: L 27-42), the M8's on its gas block (gas_m8), the rear on the receiver's rail (L 448-462)
    def sl(outline, **kw):
        return slab(b, outline, **kw)
    top = v["sight_top"]
    v["sights"]["rear"] = flip_sights.build(sl, 447.5, RAIL_FACE, top + 2.0, "rear")
    if not m8:
        v["sights"]["front"] = flip_sights.build(sl, 27.0, RAIL_FACE, top, "front")
    ob = b.to_object(name + "_BODY")
    # the upper receiver on its own, so the ejection port can be cut through its right wall
    u = kit.Builder()
    slab(u, UPPER, half=WR, bevel=3.0, res=2, mat="tan")
    uob = u.to_object("upper")
    c_ = kit.Builder()
    c_.box(-(WR + 6.0), -(WR - 8.5), *sorted((P(PORT[0], 0)[0], P(PORT[1], 0)[0])), PORT[2] - H0, PORT[3] - H0,
           mat="dark")
    sg.cut(uob, [c_.to_object("port")])
    return sg.join(ob, [uob])


def lathe_z(b, L, x, Ha, Hb, r, seg=14, mat="black"):
    b.lathe("z", (x, L0 - L, 0.0), [(Ha - H0, 0.0), (Ha - H0, r), (Hb - H0, r), (Hb - H0, 0.0)], seg=seg, mat=mat)


def build_handle(name):
    """The rear charging handle (GoM's AR reload pulls it): the crossbar behind the receiver (M1: to L 524.5) and
    its latch wings forward along both sides."""
    b = kit.Builder()
    slab(b, [(509.0, 131.0), (509.0, 139.2), (522.0, 139.2), (524.5, 137.0), (524.5, 131.0)], half=WR + 3.6,
         bevel=1.2, res=1, mat="black")
    for side in (1, -1):
        slab(b, [(491.0, 132.0), (491.0, 138.0), (495.0, 139.5), (513.0, 139.5), (513.0, 131.0)], half=2.2, bevel=0.6,
             res=0, mat="fde", x0=side * (WR + 1.4))
    slab(b, [(440.0, 133.0), (440.0, 138.0), (512.0, 138.0), (512.0, 133.0)], half=5.0, bevel=0.8, res=0, mat="black")
    return b.to_object(name + "_CHARGING_HANDLE")


def build_parts():
    """Muzzle parts, each in the gun's orientation with its origin at `canon` on the bore (y forward): the mount
    device (a slim collar round the hider's rear), SIG's SLX suppressor as M1 has it (the dark QD collar 44 mm, the
    tan body to 175 mm, 43 mm across) and the shorter, fatter can of the XM8's photo (collar 27 mm, body to 157 mm,
    53 mm across: X1; the Army's "shorter suppressor with a titanium heat shield")."""
    out = []
    b = kit.Builder()
    b.lathe("y", (0, 0, 0), [(-2.0, 0.0), (-2.0, 13.4), (7.0, 13.4), (7.0, 0.0)], seg=18, mat="black", phase=0.5)
    out.append(b.to_object("68x51_Muzzle_Mount_Device"))
    b = kit.Builder()
    b.lathe("y", (0, 0, 0), [(-5.0, 0.0), (-5.0, 10.0), (0.0, 19.0), (3.0, 20.6), (40.0, 20.6), (44.0, 19.6)],
            seg=20, mat="black", phase=0.5)
    b.lathe("y", (0, 0, 0), [(42.0, 0.0), (42.0, 21.6), (173.5, 21.6), (175.0, 20.2), (175.0, 6.0), (168.0, 6.0),
                             (168.0, 0.0)], seg=20, mat="can", phase=0.5)
    out.append(b.to_object("SLX68_Suppressor"))
    b = kit.Builder()
    b.lathe("y", (0, 0, 0), [(-3.0, 0.0), (-3.0, 12.0), (0.0, 18.0), (4.0, 22.5), (24.0, 22.5), (27.5, 20.5)],
            seg=20, mat="black", phase=0.5)
    b.lathe("y", (0, 0, 0), [(26.0, 0.0), (26.0, 26.4), (155.5, 26.4), (157.0, 25.0), (157.0, 6.0), (150.0, 6.0),
                             (150.0, 0.0)], seg=20, mat="can", phase=0.5)
    out.append(b.to_object("SLX68_Suppressor_Short"))
    return out


def build_bolt(name):
    """The carrier seen in the port."""
    b = kit.Builder()
    lathe_y(b, 104.5, [(PORT[0] - 6.0, 0.0), (PORT[0] - 6.0, 10.6), (PORT[1] + 2.0, 10.6), (PORT[1] + 2.0, 0.0)],
            seg=16, mat="steel", x=-1.5)
    return b.to_object(name + "_BOLT")


def stock_parts(b, d=0.0):
    slab(b, sh(STOCK, d), holes=[sh(RECESS, d), sh(FRONT_PANEL, d)], half=WS, bevel=2.6, res=2, mat="fde")
    slab(b, [(L + d, H) for L, H in STOCK if True], half=WS - 5.0, bevel=1.0, res=0, mat="fde")      # the web
    slab(b, sh(PAD, d), half=WS + 0.6, bevel=3.0, res=2, mat="rubber")
    for side in (1, -1):
        slab(b, sh(LEVER, d), half=1.8, bevel=0.8, res=0, mat="fde", x0=side * (WS - 2.2))
        disc_x(b, 630.0 + d, 81.0, 2.6, side * (WS - 1.0), side * (WS - 0.1), seg=10, mat="black")


def build_stock():
    """Modelled where M1 has it, then moved so its origin is the hinge pin."""
    b = kit.Builder()
    stock_parts(b)
    ob = b.to_object("M7_STOCK")
    oy, oz = P(*STOCK_PIVOT)
    for v in ob.data.vertices:
        v.co.x -= HINGE_X * K
        v.co.y -= oy * K
        v.co.z += oz * K            # mesh data z is game -z
    return ob


def build_m8_rear(b):
    M8["rear"](b)


def build_magazine(name, extra=0.0):
    b = kit.Builder()
    out = [(L, H if H > -50.0 else H - extra) for L, H in MAG20]
    slab(b, out, half=WM, bevel=1.6, res=1, mat="mag")
    # the feed lips' rounds: the top one showing, brass
    lathe_y(b, 63.5, [(308.0, 0.0), (310.0, 5.6), (368.0, 5.6), (376.0, 3.4), (383.0, 0.0)], seg=10, mat="brass")
    slab(b, [(MAG_FOOT[0], -55.0 - extra), (MAG_FOOT[0], -70.8 - extra), (MAG_FOOT[1], -70.8 - extra),
             (MAG_FOOT[1], -55.0 - extra)], half=WM + 1.0, bevel=1.4, res=1, mat="mag")
    ob = b.to_object(name)
    oy, oz = P(*MAG_O)
    for v in ob.data.vertices:
        v.co.y -= oy * K
        v.co.z += oz * K
    return ob


# ---------------------------------------------------------------------------------------------- the two guns
def gas_m7(b):
    slab(b, [(-11.0, 120.5), (-11.0, 128.5), (-6.0, 132.4), (6.0, 132.4), (6.0, 120.5)], half=6.0, bevel=1.2, res=1,
         mat="black")


def gas_m8(b):
    """X1: the gas block stands ahead of the handguard's slanted nose with the front sight on it. X1 has the sight
    folded forward over the barrel (its ring at L 27-41, H 122-137, 25 mm from the hinge): built standing up on the
    block (hinge L 47 / H 131.5), a post between two ears with the ring's hood on top; flip_sights.fold turns it
    forward again for the folded state."""
    slab(b, [(42.5, 106.7), (42.5, 130.3), (45.5, 133.3), (60.0, 133.3), (60.0, 106.7)], half=8.0, bevel=1.5, res=1,
         mat="black")
    slab(b, [(43.0, 126.0), (43.0, 134.5), (51.0, 134.5), (51.0, 126.0)], half=5.0, bevel=0.8, res=0, mat="black")
    hL, hH, top = 47.0, 131.5, M8["sight_top"]
    for side in (1, -1):
        slab(b, [(hL - 2.6, 134.8), (hL - 2.6, top - 7.0), (hL - 1.4, top), (hL + 1.4, top), (hL + 2.6, top - 7.0),
                 (hL + 2.6, 134.8)], half=1.0, bevel=0.3, res=0, mat="black", x0=side * 5.2)
    slab(b, [(hL - 1.0, 134.8), (hL - 1.0, top - 3.0), (hL + 1.0, top - 3.0), (hL + 1.0, 134.8)], half=0.9, bevel=0.2,
         res=0, mat="black")
    slab(b, [(hL - 2.6, 134.8), (hL - 2.6, 139.5), (hL + 2.6, 139.5), (hL + 2.6, 134.8)], half=6.2, bevel=0.5, res=0,
         mat="black")
    M8["sights"]["front"] = {"L": (hL - 3.4, hL + 3.4), "above": 134.7, "kind": "turn", "hinge": (hL, hH)}


def rear_m8(b):
    """X1: no hinge. The bracket and the lower's rear as the M7's, a black block with a QD socket, the stock's
    tube, and the M7's own stock 8 mm further back than M1 has the M7's (it slides, it does not fold)."""
    slab(b, [(513.0, 116.5), (513.0, 133.0), (521.0, 133.5), (538.0, 131.0), (546.5, 131.5), (546.5, 116.5)],
         holes=[ellipse(527.5, 124.0, 8.5, 3.6, 14)], half=12.0, bevel=1.2, res=1, mat="tan")
    slab(b, LOWER_REAR, half=14.0, bevel=2.5, res=2, mat="tan")
    slab(b, [(539.0, 100.0), (539.0, 129.0), (542.0, 131.0), (555.0, 131.0), (557.5, 128.0), (557.5, 100.0)],
         half=13.5, bevel=1.5, res=1, mat="black")
    for side in (1, -1):
        disc_x(b, 516.0, 80.0, 8.0, side * 13.0, side * 15.2, seg=20, mat="black")
        disc_x(b, 549.0, 115.0, 4.6, side * 13.0, side * 14.6, seg=14, mat="steel")
    lathe_y(b, 115.3, [(555.5, 0.0), (555.5, 11.0), (568.0, 14.5), (M8_STOCK + 580.0, 14.5), (M8_STOCK + 580.0, 0.0)],
            seg=18, mat="fde")
    stock_parts(b, M8_STOCK)


M8_STOCK = 8.0
# nose: (L, bottom, top) rings from the front; rail: the top rail's front end; canon: the suppressor's rear shoulder
# sight_top: the front post's guard ears. The M7's on the rail (30 mm over its face, SIG's flip-ups), the M8's
# 25 mm over the gas block's hinge (X1's folded sight), its rear leaf as low
M7 = {"sight_top": 171.5, "front": 0.0, "canon": CANON, "belly": HG_BELLY, "chin": HG_CHIN, "chin_at": (225.0, 245.0), "rail": 2.0, "gas": gas_m7,
      "nose": [(0.0, HG_BELLY + 1.0, 132.0), (2.5, HG_BELLY, RAIL_FACE)], "slots": SLOTS, "slot_l": (3.0, 216.0), "screws": [(148.0, 117.0), (290.0, 123.0)]}
# X1 (photo_edges.py m8): the handguard 45.5 mm shorter at the belly, its nose slanting back to the rail's front at
# L 59; the chin a little shallower (H 70) and shorter; the short can's shoulder at L 43.5
M8 = {"sight_top": 156.5, "front": 45.5, "canon": 43.5, "belly": 78.0, "chin": 70.0, "chin_at": (232.0, 252.0), "rail": 61.0, "gas": gas_m8,
      "rear": rear_m8, "nose": [(45.5, 79.5, 118.0), (48.5, 78.5, 128.0), (59.0, 78.0, RAIL_FACE)],
      "slots": os.path.join(kit.ROOT, "references/m8/x1_slots.npy"), "slot_l": (49.5, 236.0), "screws": [(277.5, 122.5)]}


# ---------------------------------------------------------------------------------------------- painting
BASE = {"tan": (200, 160, 118), "fde": (208, 178, 138), "grip": (190, 130, 82), "black": (58, 58, 60),
        "steel": (150, 151, 154), "mag": (152, 130, 98), "rubber": (50, 48, 46), "dark": (18, 18, 20),
        "can": (196, 150, 108), "cover": (84, 84, 86), "brass": (176, 140, 70)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.92 + 0.16 * mott)[..., None]
    col *= (0.86 + 0.3 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 30.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def slot_mask(L, H, v):
    """The handguard's slots at (L, H) off the gun's photo: the mask's cells are 0.5 mm, L from the handguard's
    front, H 145 down to 60."""
    m = np.load(v["slots"])
    i = np.clip(np.round((145.0 - H) / 0.5).astype(int), 0, m.shape[0] - 1)
    j = np.clip(np.round((L - v["front"]) / 0.5).astype(int), 0, m.shape[1] - 1)
    ok = (L > v["slot_l"][0]) & (L < v["slot_l"][1]) & (H > 80.0) & (H < 139.5)
    return m[i, j] & ok


def paint(maps, kind, v):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x, L, H = p[..., 0], L0 - p[..., 1], p[..., 2] + H0
    if kind == "stock":
        x, L, H = x + HINGE_X, L + (STOCK_PIVOT[0] - L0), H + (STOCK_PIVOT[1] - H0)
    if kind == "mag":
        L, H = L + (MAG_O[0] - L0), H + (MAG_O[1] - H0)
    side = np.abs(n[..., 0]) > 0.6
    left = side & (n[..., 0] > 0)
    right = side & (n[..., 0] < 0)
    tan = mat == MATS.index("tan")
    if kind == "body":
        front = v["front"]
        hg = tan & side & (np.abs(x) > WH - 2.5) & (L < 236.0)
        col[hg & slot_mask(L, H, v)] = 14
        # the M-LOK slot under M1's sling mount, the slanted cuts behind it (M1 has an accessory over them)
        col[hg & kit.rounded_rect(L, H, 216.0, 262.0, 96.5, 103.5, 3.0)] = 14
        for a in (232.0, 246.0, 260.0):
            col[tan & side & (np.abs(x) > WH - 2.5) & (np.abs((L - a) - (H - 78.0) * -0.55) < 4.0) & (H > 72.0)
                & (H < 92.0)] = 14
        # the bottom's M-LOK slots, the handguard's open front
        bottom = tan & (n[..., 2] < -0.6) & (H < HG_BELLY + 3.0)
        col[bottom & (np.abs(x) < 3.6) & (L > front + 8.0) & (L < 214.0) & (np.mod(L - 8.0, 41.0) < 32.0)] = 14
        col[tan & (n[..., 1] > 0.5) & (L < v["nose"][-1][0] + 1.0) & (np.hypot(x, H - BORE) < 17.0)] = 10
        # the seam between the receivers, the upper's panel and slots on the left, the deflector strip
        rc = tan & side & (L > 300.0) & (L < 512.0)
        col[rc & (np.abs(H - 80.0) < 0.45) & (L < 498.0)] *= 0.55
        col[tan & left & kit.rounded_rect(L, H, 311.0, 385.0, 113.0, 121.0, 3.5)] = (62, 58, 52)
        col[tan & left & kit.rounded_rect(L, H, 322.0, 380.0, 101.0, 107.0, 2.5)] = (40, 38, 36)
        col[tan & left & (L > 380.0) & (L < 447.0) & (H > 100.6) & (H < 106.4)] = (150, 116, 52)
        col[tan & left & (np.abs(L - 316.0) < 1.6) & (np.abs(H - 117.0) < 1.6)] = 30
        col[tan & left & (np.abs(L - 380.0) < 1.6) & (np.abs(H - 117.0) < 1.6)] = 30
        # the laser-marked panel on the magazine well's left (a data matrix and three lines), the maker's line
        mk = tan & left
        col[mk & (L > 318.0) & (L < 327.0) & (H > 56.0) & (H < 65.0) & (kit.vnoise(p, 0.9, 9) > 0.45)] = (214, 206, 190)
        for hh in (62.6, 59.8, 57.0):
            col[mk & (L > 331.0) & (L < 354.0) & (np.abs(H - hh) < 0.7) & (kit.vnoise(p, 0.8, 11) > 0.35)] = (214, 206, 190)
        # the raised line round the upper's rear on both sides (the arc from the receiver's rear to the lower)
        arc = np.hypot(L - 470.0, H - 112.0)
        col[rc & (np.abs(arc - 46.0) < 0.5) & (L > 480.0) & (H < 112.0) & (H > 80.0)] *= 0.6
        # the right side's recessed panel over the port, the port's rim
        col[tan & right & (np.abs(H - 121.5) < 0.45) & (L > 318.0) & (L < 470.0)] *= 0.6
        # grip: stippled panels, its seam under the lower
        grip = (mat == MATS.index("grip")) & side & (H < 30.0) & (H > -50.0)
        col[grip & (kit.vnoise(p, 0.7, 4) > 0.55)] *= 0.86
        # the bore, the hider's prongs
        blk = mat == MATS.index("black")
        col[blk & (n[..., 1] > 0.6) & (L < v["canon"] - HIDER + 2.0) & (np.hypot(x, H - BORE) < 5.2)] = 6
        ang = np.mod(np.arctan2(H - BORE, x) + math.pi / 6.0, 2.0 * math.pi / 3.0)
        col[blk & (L < v["canon"] - 31.0) & (L > v["canon"] - HIDER - 0.5) & (ang < 0.5)
            & (np.hypot(x, H - BORE) > 7.5)] = 10
        ap = v["sights"]["rear"]["aperture"]
        col[blk & (np.abs(n[..., 1]) > 0.6) & (np.abs(L - ap[0]) < 3.0) & (np.hypot(x, H - ap[1]) < 2.3)] = 150
        col[blk & (np.abs(n[..., 1]) > 0.6) & (np.abs(L - ap[0]) < 3.0) & (np.hypot(x, H - ap[1]) < 1.5)] = 6
        col = v["paint"](col, p, n, x, L, H, side, mat) if v.get("paint") else col
    if kind == "stock" or (kind == "body" and v is M8):
        if kind == "body":
            L = L - M8_STOCK
        fde = mat == MATS.index("fde")
        # the moulded recess under the cheek line, the sling slot's bright insert, the pad's ribs
        col[fde & side & kit.rounded_rect(L, H, 602.0, 606.0, 77.0, 85.0, 1.5)] = 40
        for i in range(9):
            col[fde & side & (np.abs(L - (652.0 + 2.1 * i)) < 0.5) & (np.abs(H - (80.6 - 0.7 * i)) < 2.2)] *= 0.7
        col[fde & side & kit.rounded_rect(L, H, 686.5, 690.5, 46.0, 76.0, 1.5)] = (196, 178, 150)
        col[fde & side & kit.rounded_rect(L, H, 583.0, 586.0, 96.0, 108.0, 1.2)] = 40
        rub = mat == MATS.index("rubber")
        col[rub & (n[..., 1] < -0.5) & (np.mod(H, 6.0) < 1.6)] *= 0.7
    if kind == "part":
        cn = mat == MATS.index("can")
        y = p[..., 1]
        col[cn & (n[..., 1] > 0.6) & (np.hypot(p[..., 0], p[..., 2]) < 6.5)] = 8
        col[cn & (np.abs(np.mod(y, 400.0) - 60.0) < 0.5)] *= 0.85
        bl = mat == MATS.index("black")
        col[bl & (np.abs(n[..., 1]) < 0.4) & (np.mod(np.arctan2(p[..., 2], p[..., 0]) * 6.0 / math.pi, 1.0) < 0.3)] *= 0.8
    if kind == "mag":
        mg = mat == MATS.index("mag")
        # the moulded panels and ribs of the polymer body
        col[mg & side & kit.rounded_rect(L, H, 310.0, 382.0, -50.0, 8.0, 4.0)] *= 0.93
        col[mg & side & (np.abs(L - 330.0) < 0.6) & (H < 12.0) & (H > -54.0)] *= 0.72
        col[mg & side & (np.abs(H + 21.0) < 0.6) & (L > 308.0) & (L < 384.0)] *= 0.78
    col = common(maps, col)
    return np.clip(col, 0, 255)


def texture(objects, kinds, size, path, v=None):
    bake = max(size * (2 if size >= 1024 else 4), kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, kind in zip(objects, kinds):
        maps = kit.bake_maps(ob, [ob], bake)
        c = paint(maps, kind, v)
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


def gun_points(v, m8):
    front, c = v["front"], v["canon"]
    out = {
        "muzzle": {"offset": gp(c - HIDER, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(c, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_O), "rotate": ZERO},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        "charging_handle_open": {"offset": [0.0, round(-HANDLE_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        # GoM's optics on the top rail over the receiver: 4.5 mm over the mounting face (the Mk 14's rule)
        "rail_up": {"offset": gp(395.0, RAIL_FACE + 4.5), "rotate": ZERO},
        "scope": {"offset": gp(390.0, RAIL_FACE + 4.5), "rotate": ZERO},
        # GoM's foregrips and bipods under the handguard's M-LOK belly, lights (left, +X) and lasers (right) on its
        # sides at the long slot row (H 100), through hidden rails as the HK417's
        # fit_audit.py: the foregrips touch at the belly itself, the bipods 1 mm above their first place
        "foregrip": {"offset": gp(front + 150.0, v["belly"]), "rotate": ZERO},
        "bipod": {"offset": gp(front + 40.0, v["belly"] - 4.0), "rotate": ZERO},
        "light_left": {"offset": [round((WH + 5.0) * K + 0.0007, 4), gp(front + 60.0, 0)[1], gp(0, 100.0)[2]],
                       "rotate": ZERO},
        "laser_right": {"offset": [round(-(WH + 5.0) * K - 0.0004, 4), gp(front + 60.0, 0)[1],
                                   round(gp(0, 100.0)[2] - 0.0008, 4)], "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }
    if not m8:
        pivot = gp(STOCK_PIVOT[0], STOCK_PIVOT[1], HINGE_X)
        out["stock"] = {"offset": pivot, "rotate": ZERO}
        out["stock_folded"] = {"offset": pivot, "rotate": [0.0, 0.0, 180.0]}
    return out


def points(bounds):
    out = {"M7": gun_points(M7, False), "M8": gun_points(M8, True)}
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "our 68x51Magazine20_M7 / 68x51Magazine25_M7, origin at the front of the lips",
        "canon": "the suppressor's rear shoulder on the bore: muzzle parts are drawn over the flash hider from here",
        "stock": "M7_STOCK, origin at its hinge pin; stock_folded turns it a half turn onto the left side. The M8's "
                 "stock does not fold: it is part of M8_BODY",
        "bolt_fired": "<GUN>_BOLT (the carrier in the port) back %.0f mm" % BOLT_TRAVEL,
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K, "stock_pivot_mm": list(STOCK_PIVOT),
                      "hinge_x_mm": HINGE_X, "mag_origin_mm": list(MAG_O), "m8": {k_: M8[k_] for k_ in ("front", "canon")},
                      "photo": {"file": "references/m7/m1_army_left.png", "x0": 411.0, "y0": 113.25, "s": 2.0126,
                                "size": [1867, 467]}}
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
    only = kit.arg("--only", "")
    os.makedirs(TEX_DIR, exist_ok=True)
    bounds = {}
    if only in ("", "m7"):
        parts = [build_body(False), build_bolt("M7"), build_stock(), build_handle("M7")]
        weighted_normals(parts)
        kit.unwrap(parts, 0.003)
        texture(parts, ["body", "bolt", "stock", "handle"], 1024, os.path.join(TEX_DIR, "M7.png"), M7)
        bounds.update({o.name: kit.bounds_of(o) for o in parts})
        parts += flip_sights.states(parts[0], M7["sights"], K, L0, H0)[1:]
        kit.export(parts, os.path.join(FBX_DIR, "GunsOfTienPost93_M7.fbx"))
    if only in ("", "m8"):
        parts = [build_body(True), build_bolt("M8"), build_handle("M8")]
        weighted_normals(parts)
        kit.unwrap(parts, 0.003)
        texture(parts, ["body", "bolt", "handle"], 1024, os.path.join(TEX_DIR, "M8.png"), M8)
        bounds.update({o.name: kit.bounds_of(o) for o in parts})
        parts += flip_sights.states(parts[0], M8["sights"], K, L0, H0)[1:]
        kit.export(parts, os.path.join(FBX_DIR, "GunsOfTienPost93_M8.fbx"))
    prop2 = None
    if only in ("", "mags"):
        mags = [build_magazine("68x51Magazine20_M7"), build_magazine("68x51Magazine25_M7", MAG25)]
        mparts = build_parts()
        weighted_normals(mags + mparts)
        kit.unwrap(mags + mparts, 0.006)
        texture(mags + mparts, ["mag", "mag", "part", "part", "part"], 512, os.path.join(TEX_DIR, "M7_parts.png"))
        bounds.update({o.name: kit.bounds_of(o) for o in mags + mparts})
        kit.export(mags, FBX_MAGS)
        kit.export(mparts, FBX_PARTS)
        # the off hand's point on each magazine for GoM's AR reload: GoM's STANAG's own, its offset moved by the two
        # meshes' centres (build_saiga12.py's way)
        gom_mag = kit.import_mesh(os.path.join(kit.GOM, "models_X/weapons/magazines/assault_rifles.fbx"),
                                  "556x45Magazine30_STANAG")
        prop2 = {m.name: kit.bip01_prop2(m, gom_mag, ([0.0200, 0.0538, -0.0146], [-94.96, 23.43, -89.82]))
                 for m in mags}
    old, was = {}, {}
    if os.path.exists(POINTS_JSON):
        was = json.load(open(POINTS_JSON))
        old = was.get("_bounds", {}) if only else {}
    old.update(bounds)
    out = points(old)
    out["_mag_prop2"] = prop2 or was.get("_mag_prop2", {})
    with open(POINTS_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")
    for name, bd in bounds.items():
        print("%-28s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
