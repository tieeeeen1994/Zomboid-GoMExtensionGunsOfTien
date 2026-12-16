"""VKS / VSSK "Vykhlop" (12.7x55mm STs-130, TsKIB SOO): model, magazine and texture for GoM Extension: Guns of
Tien's Post-93 add-on (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_vks.py [-- --samples 8]
    scripts/post93/vks_run.sh PASS_NAME [render_vks.py flags]      (build + review renders)

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_VKS.fbx   VKS_BODY (no can: it comes off, iron sights UP),
                                                           VKS_BODY_FD (both sights folded: every optic),
                                                           VKS_BOLT (the charging handle on the right side's top edge),
                                                           VKS_BIPOD_FOLDED (in the forend's channel),
                                                           VKS_BIPOD_DEPLOYED (column down, legs spread),
                                                           VKS_SUPPRESSOR (the can, about `canon`)
    M/models_X/weapons/magazines/GunsOfTienPost93_VKS_magazines.fbx   127x55Magazine5_VKS (5 rounds)
    M/textures/weapons/GunsOfTienPost93/VKS.png (1024)
    scripts/post93/vks_points.json                         attachment points (game space)

User, 2026-12-15: "Let's make rsh-12 and VKS or Vykhlop". One rifle (VKS = VSSK "Vykhlop", GRAU 6S8; TsKIB SOO,
2002; ru.wikipedia). Coverage of every part by photo: docs/vks_coverage.md.

Measured on M1 = references/vks/m1_assembled.png: the Kalashnikov magazine's field strip photo (F1 =
references/vks/f1_fieldstrip.jpg, Vyhlop-127-vintovka_8.jpg, flat on white and square to the camera: the can reads
the same 119 px across its whole length) with its parts put back together by scripts/post93/vks_composite.py; outlines
by `python -I scripts/post93/vks_trace.py PART` and `vks_parts.py`; photo over render by `vks_compare.py`. The RIGHT
side, muzzle right (a photo of a gun's left side has its muzzle on the left). Frame (L, H) mm: L back from the
handguard's front face (F1 column 985), H up with the bore at H 100 (F1 row 268.5: the can's axis on the levelled side
photo S1 sits at 0.49 of the handguard's height from its top). Scale 1.569 px a mm: the assembled gun (butt pad's toe
to the can's front) then reads 1125 mm, the published length with the suppressor (ru.wikipedia, Modern Firearms).
Cross-checks: the body without the can reads 650 mm against the published 622 (4.5 % long), the magazine 106 mm
front to back round a 97 mm STs-130 round, the can 75.8 mm across. The upper sits on the lower by the top cover's
rear meeting the butt pad's front (S1, W1, R1: a mechanical fit) and the cover's visible height on S1
(references/vks/s1_cloth_left.jpg, Vykhlop_rifle.jpg, levelled 1.5 degrees: s1_level.png), the magazine by S1.

Estimates, named: every width (no straight top view: the published 45 mm for the receiver, cover, handguard and
lower; grip 30, magazine 36, butt pad 40 to 26 at the toe, from the 3/4 and rear photos by eye); the grip's foot
(under F1's watermark: its edges carried down to S1's level of the magazine's floor); the bolt handle's travel; the
bipod's deployed lengths and spread; the standing front sight (no photo shows it up from the side: W1 from 3/4).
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
import build_saiga12 as sg  # noqa: E402
import flip_sights  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_VKS.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_VKS_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "vks_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["black", "dark", "steel", "grip", "can", "rubber", "mag", "brass", "cover"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 288.0, 70.0                 # the pistol grip's rear-top (GoM's rifle origin rule)
sg.L0, sg.H0 = L0, H0
WR = 22.5                            # half widths (estimates, see the docstring): receiver, cover, handguard
WL = 23.0                            # lower (stock)
WG = 15.0                            # grip
WM = 18.0                            # magazine
CAN_R = 37.9                         # the can: 75.8 mm across (F1 119 px)
CAN_L = 474.8                        # its body, from the handguard's face to its front (F1 745 px)
RAIL_FACE = 134.7                    # the top rail's slot floors (F1: crossbars to H 137.3, 13.6 mm apart)
BOLT_TRAVEL = 120.0                  # a guess: an STs-130 round is 97 mm long
MAG_O = (360.0, 104.0)               # the magazine's origin: its top front, inside the well
BIPOD_PIVOT = (13.0, 66.0)           # the bipod's column on the clamp under the handguard's front (B1, D1)


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="black", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def lathe_y(b, H, profile, seg=24, mat="steel", x=0.0):
    """Revolved about a line along the bore at height H: profile [(L, radius)]."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def disc_x(b, L, H, r, x0, x1, seg=18, mat="black"):
    x0, x1 = sorted((x0, x1))
    b.lathe("x", G(L, H), [(x0, 0.0), (x0, r), (x1, r), (x1, 0.0)], seg=seg, mat=mat)


def ellipse(L, H, a, c, n=16):
    return [(L + a * math.cos(2 * math.pi * i / n), H + c * math.sin(2 * math.pi * i / n)) for i in range(n)]


# ---------------------------------------------------------------------------------------------- the profiles (M1)
# the receiver over the lower: its front (the lug under it), the rail's base, the cover back to the butt pad; its
# lower edge runs inside the lower (whose top is H 105-115)
# pass 1: the top runs at the rail's base (H 134.7) to L 403, the cover from L 407 (H 137.9; vks_trace.py upper 330
# 420 125 170; F1's 2 mm dip at L 403 dropped in pass 6: it read as a slit)
RECEIVER = [(158.0, 64.0), (158.0, 130.3), (161.2, 134.7), (403.0, 134.7), (407.3, 137.3), (600.4, 138.6),
            (602.3, 136.0), (602.9, 130.3), (603.6, 104.8), (600.0, 100.0), (207.8, 100.0), (207.1, 64.6),
            (203.3, 62.7), (193.1, 62.7), (184.2, 56.3), (177.8, 56.3), (176.5, 54.4), (165.0, 54.0)]
# a lug under the receiver's front (F1: L 163-177 down to H 45; over the lower's front lever)
LUG = [(158.5, 66.0), (158.5, 52.0), (164.5, 46.5), (169.0, 45.2), (177.5, 45.2), (178.5, 50.0), (178.5, 66.0)]
# the lower (stock): the trace from its front lug back over the top to the pad, the butt's foot, the cut behind the
# magazine, the well's lips; the grip and the pad are their own slabs, the guard a band
LOWER = [(183.6, 88.2), (182.3, 113.7), (183.6, 115.0), (408.5, 115.0), (409.8, 109.2), (415.6, 105.4),
         (468.5, 105.4), (469.1, 110.5), (471.6, 110.5), (478.0, 109.9), (483.1, 105.4), (599.1, 106.1),
         (601.0, 108.6), (602.9, 136.0), (602.9, 9.2),                          # the pad's own slab from here
         (558.3, 11.1), (554.5, 13.0), (551.9, 16.2), (548.1, 27.0), (537.9, 41.7), (529.0, 49.3), (522.0, 53.8),
         (507.3, 58.9), (492.0, 59.5), (488.2, 58.3), (481.8, 54.4), (474.8, 46.8), (473.6, 42.3), (470.4, 41.0),
         (356.3, 57.6), (353.1, 59.5), (353.7, 74.2), (350.5, 78.0), (346.7, 79.3), (297.0, 79.3),
         # pass 2: the underside over the trigger guard (F1 at 8x: H 80.5 from the grip's front to the lug at L 187;
         # pass 0 had the guard's opening filled, vks_trace.py fills holes)
         (229.0, 80.5), (187.0, 80.5), (184.0, 83.0)]
# the grip: F1 down to its watermark (H 5.4), then carried down to S1's level of the magazine's floor (H -14)
GRIP = [(231.0, 80.5), (231.0, 47.0), (236.5, 44.2), (239.6, 41.0), (241.6, 35.9), (246.7, 5.4), (250.0, -10.0),
        (253.0, -13.5), (258.0, -14.5), (308.0, -14.5), (312.0, -11.0), (305.3, 5.4), (283.0, 59.5), (284.3, 67.2),
        (286.8, 72.3), (291.9, 76.7), (297.0, 80.5)]
# the butt pad (F1 L 593-652): the rubber plate's face and toe
PAD = [(593.0, 141.5), (596.0, 143.7), (609.3, 142.4), (620.1, 141.0), (641.8, 139.2), (647.5, 137.9),
       (647.5, 132.8), (643.1, 122.0), (638.6, 113.7), (636.1, 108.0), (634.4, 100.0), (633.2, 90.0),
       (632.6, 78.0), (632.6, 66.0), (633.4, 55.0), (635.2, 45.0), (638.0, 37.0), (643.1, 28.3), (651.4, 8.5),
       (651.4, 3.4), (649.5, 2.2), (638.6, 2.8), (613.8, 8.8), (596.0, 8.8)]
# pass 6: its rear edge smoothed (the trace's 1 px steps left slits between the ribs)
# pass 2 (F1 at 8 px a px: references/vks/grid_f1_trigger.png): the guard's front post from the lower's underside
# at L 186 straight down to H 56, round into the floor (H 46.6, 2.8 mm thick) back to the grip; a block under the
# floor (L 195-210); the trigger right in front of the grip (a bullpup's), its blade on one arc from its root at L
# 220.5 (6.5 mm wide) bowed back to L 221.6 and its tip forward at (217.2, 50); ahead of the guard a slanting lever
# on the lower's front (L 172-186, H 56-85; what it works is not known: built as F1 shows it)
GUARD_LINE = [(186.0, 82.0), (185.6, 70.0), (185.8, 61.0), (186.5, 54.0), (188.5, 50.0), (192.0, 47.8),
              (198.0, 46.9), (234.5, 46.9)]             # pass 5: its front turns into the floor 2 mm sooner (F1)
GUARD_FOOT = [(195.4, 41.0), (195.4, 46.5), (209.8, 46.5), (209.8, 41.0)]
TRIGGER = sg.ribbon(sg.arc3((220.5, 86.0), (221.6, 64.0), (217.2, 50.0)), 8.0, 1.6)    # pass 6: root into the lower
LEVER = [(171.5, 83.5), (175.5, 85.8), (188.5, 59.5), (187.8, 55.0), (182.5, 56.5)]
# the magazine (vks_trace.py mag): its top inside the well (H 104.8), floor H -13
MAG = [(459.5, 104.8), (406.0, 104.8), (365.8, 99.7), (364.6, 91.4), (360.1, 89.5), (358.8, 87.6), (356.9, 52.5),
       (355.0, -11.2), (357.0, -13.1), (459.5, -13.1), (461.4, -9.0), (468.8, 40.4), (463.4, 62.1), (463.4, 69.1),
       (460.8, 78.0),
       (464.0, 81.2), (464.6, 90.8), (464.0, 103.5)]
# pass 1 (vks_trace.py upper 330 420 125 170, F1 has it standing): the rear sight's base L 341-389 to H 144, the hood
# ahead of the leaf to H 156, the aperture leaf L 365.5-375.5 to H 161.5, the elevation drum behind it (L 376-387)
REAR_BASE = [(341.0, 133.0), (341.0, 142.4), (343.0, 144.3), (387.5, 144.3), (389.4, 143.0), (389.4, 133.0)]
REAR_HOOD = [(341.6, 143.0), (341.6, 155.8), (366.0, 156.4), (366.0, 143.0)]
REAR_LEAF = [(365.0, 143.0), (365.8, 159.0), (368.4, 159.0), (369.0, 160.9), (374.8, 161.5), (375.6, 160.9),
             (376.0, 143.0)]
REAR_DRUM = (381.0, 148.0, 5.6)
APERTURE = (370.5, 157.0)
# the front sight (F1 has it folded back: a block L 10-62 to H 141.7 on the handguard's front). Built UP: its base on
# the handguard's top, the leaf from a hinge at its front, leaning back 15 degrees (W1, from 3/4), 40 mm long to
# its ears (a guess from W1: about 45 mm over the handguard's top); folding lays it back along the top as F1
FRONT_HINGE = (14.0, 132.5)
FRONT_LEAF = 40.0
FRONT_LEAN = 15.0
# pass 3: the handguard as arched sections (its front face slanting into the top, F1; the top rising to the rear),
# its slots cut through (F1 shows the background through them)
HG_TOPS = [(0.0, 98.0), (1.9, 104.8), (4.5, 119.4), (6.5, 123.5), (10.5, 126.6), (162.0, 129.0)]
HG_SLOTS = [(16.0, 55.0), (69.0, 107.0), (120.0, 159.0)]
# pass 4: the ejection port on the right side is shut by a cover on the assembled gun (S1: a raised plate there;
# F1's upper, taken off, shows it open with the bolt inside)
PORT = (398.0, 470.0, 107.0, 129.0)


def stadium(La, Lb, Ha, Hb, n=6):
    r = (Hb - Ha) / 2.0
    c = (Ha + Hb) / 2.0
    pts = [(Lb - r + r * math.cos(-math.pi / 2 + math.pi * i / n), c + r * math.sin(-math.pi / 2 + math.pi * i / n))
           for i in range(n + 1)]
    pts += [(La + r + r * math.cos(math.pi / 2 + math.pi * i / n), c + r * math.sin(math.pi / 2 + math.pi * i / n))
            for i in range(n + 1)]
    return pts


def build_handguard():
    """pass 3: a skin over arched sections (the Kalashnikov magazine's end-on photo of the handguard's front: a
    rounded top, straight sides), its front face slanting into the top as F1; the three slots a side cut through;
    the raised panel a side (F1: L 25-157, H 82-110)."""
    b = kit.Builder()
    sg.loft(b, [(L, sg.arch(WR, 64.0, t, min(13.0, t - 66.0), n=5)) for L, t in HG_TOPS], mat="black")
    ob = b.to_object("handguard")
    cutters = []
    for La, Lb in HG_SLOTS:
        c = kit.Builder()
        slab(c, stadium(La, Lb, 112.5, 123.5), half=WR + 6.0, bevel=0.0, res=0, mat="dark")
        cutters.append(c.to_object("slot"))
    sg.cut(ob, cutters)
    p = kit.Builder()
    for side in (1, -1):
        slab(p, [(25.0, 85.0), (25.0, 107.0), (28.0, 110.0), (154.0, 110.0), (157.0, 107.0), (157.0, 85.0),
                 (154.0, 82.0), (28.0, 82.0)], half=1.0, bevel=0.6, res=0, mat="black", x0=side * (WR - 0.2))
    return sg.join(ob, [p.to_object("panels")])


def rrect(La, Lb, Ha, Hb, r, n=3):
    """A rectangle with rounded corners (n steps a corner)."""
    pts = []
    for cL, cH, a0 in ((Lb - r, Hb - r, 0.0), (La + r, Hb - r, 90.0), (La + r, Ha + r, 180.0), (Lb - r, Ha + r, 270.0)):
        for i in range(n + 1):
            a = math.radians(a0 + 90.0 * i / n)
            pts.append((cL + r * math.cos(a), cH + r * math.sin(a)))
    return pts


# pass 7 (weak spots: "flat slabs with painted panels"): the top cover as its own plate a side, 1 mm proud of the
# lower (Lazarev's side photo and the expo's left: the cover's lower edge a real step at H 103.5 from the port back to
# the pad; on the right only a strip over the port, whose plate now sits as proud), a raised band along the lower's
# top over the grip and the well (the photo's step at H 99.5, F1's line), the charging handle's slot cut 3.5 mm deep
# (was paint), screw heads (M1: two on the receiver's side over the grip and the well; expo: the cover's front and rear)
COVER_R = [(407.5, 131.0), (407.5, 135.6), (409.5, 137.4), (600.0, 138.4), (601.8, 136.4), (601.8, 105.5),
           (599.8, 103.5), (474.0, 103.5), (472.0, 105.5), (472.0, 131.0)]
COVER_L = [(407.5, 105.5), (407.5, 135.6), (409.5, 137.4), (600.0, 138.4), (601.8, 136.4), (601.8, 105.5),
           (599.8, 103.5), (409.5, 103.5)]
BAND = [(300.0, 99.5), (300.0, 113.0), (302.0, 115.0), (407.0, 115.0), (407.0, 104.5), (598.0, 104.5),
        (600.0, 102.5), (600.0, 101.5), (598.0, 99.5)]
SCREWS = [(272.0, 95.5, 0), (352.0, 96.0, 0), (420.0, 113.0, 1), (585.0, 121.0, 0)]   # (L, H, left side only)


def build_receiver():
    b = kit.Builder()
    slab(b, RECEIVER, half=WR - 0.5, bevel=2.5, res=2, mat="black")
    slab(b, [(PORT[0], PORT[2] + 2.0), (PORT[0], PORT[3] - 2.0), (PORT[0] + 2.0, PORT[3]), (PORT[1] - 2.0, PORT[3]),
             (PORT[1], PORT[3] - 2.0), (PORT[1], PORT[2] + 2.0), (PORT[1] - 2.0, PORT[2]), (PORT[0] + 2.0, PORT[2])],
         half=1.0, bevel=0.5, res=0, mat="black", x0=-WL)
    ob = b.to_object("receiver")
    c = kit.Builder()
    slab(c, [(198.0, 128.0), (198.0, 132.0), (345.0, 132.0), (345.0, 128.0)], half=4.0, bevel=0.0, res=0, mat="dark",
         x0=-WR)
    sg.cut(ob, [c.to_object("slot")])
    p = kit.Builder()
    for side, outline in ((-1, COVER_R), (1, COVER_L)):
        slab(p, outline, half=1.2, bevel=0.8, res=1, mat="black", x0=side * (WL - 0.2))
        slab(p, BAND, half=0.6, bevel=0.4, res=0, mat="black", x0=side * (WL - 0.1))
        for L, H, left in SCREWS:
            if left and side < 0:
                continue
            face = WL + (1.0 if L > 400.0 else 0.0)
            disc_x(p, L, H, 3.0, side * (face - 1.0), side * (face + 0.8), seg=14, mat="cover")
    return sg.join(ob, [p.to_object("plates")])


def build_body():
    b = kit.Builder()
    sights = {}
    # the barrel inside the handguard (seen through its slots), its crown at the floor of the can's socket; the
    # takedown pin's heads on the handguard's rear
    lathe_y(b, BORE, [(7.5, 0.0), (7.5, 11.0), (190.0, 11.0), (190.0, 0.0)], seg=18, mat="dark")
    # the handguard's front wall (pass 6 closed the slit under its rounded front with the can's neck): since the can
    # comes off (user, 2026-12-16), a plate 0.6 mm proud with the socket the can's 26 mm neck goes into (F1: the neck
    # 62 mm long, 26 across), 8 mm deep down to the crown. The face is a guess: no photo shows the gun without its can
    lathe_y(b, BORE, [(12.0, 0.0), (12.0, 23.0), (-0.6, 23.0), (-0.6, 14.0), (8.0, 14.0), (8.0, 0.0)], seg=24,
            mat="black")
    for side in (1, -1):
        disc_x(b, 150.0, 95.0, 7.5, side * (WR - 1.0), side * (WR + 1.8), seg=20, mat="black")
        disc_x(b, 150.0, 95.0, 4.0, side * (WR + 1.0), side * (WR + 2.4), seg=14, mat="cover")
    slab(b, LOWER, half=WL, bevel=2.5, res=2, mat="black")
    slab(b, GRIP, half=WG, bevel=4.0, res=2, mat="grip")
    # the pad narrows to its toe (the rear photo, armiya_2018/07: a teardrop, about 40 mm at the top, 26 at the toe)
    def pad_w(H):
        return 0.65 + 0.35 * min(max(H / 110.0, 0.0), 1.0)

    for v in slab(b, PAD, half=20.0, bevel=4.0, res=2, mat="rubber"):
        v.co.x *= pad_w(v.co.z + H0)
    # pass 7: the ribs across the pad's rear face as ridges (the expo's left and Lazarev: horizontal ribs from the
    # heel down to the toe; were paint), 1.8 mm proud, rooted 1.2 mm into the pad
    rear = [q for q in PAD if q[0] >= 632.0 and 20.0 <= q[1] <= 137.9]
    rear.sort(key=lambda q: q[1])
    for H in np.arange(30.0, 131.0, 5.0):
        Lr = float(np.interp(H, [q[1] for q in rear], [q[0] for q in rear]))
        slab(b, [(Lr - 1.2, H - 1.4), (Lr + 1.6, H - 1.0), (Lr + 1.8, H), (Lr + 1.6, H + 1.0), (Lr - 1.2, H + 1.4)],
             half=20.0 * pad_w(H) - 3.5, bevel=0.5, res=0, mat="rubber")
    outer, inner = sg.band(sg.smooth(GUARD_LINE), 2.8)
    b.strip(outer, inner, -6.5, 6.5, mat="black")
    slab(b, GUARD_FOOT, half=6.0, bevel=1.0, res=0, mat="black")
    slab(b, TRIGGER, half=3.0, bevel=0.6, res=1, mat="steel")
    slab(b, LEVER, half=3.2, bevel=0.8, res=0, mat="black", x0=-1.0)
    # pass 4, the stock's sides (F1 right, R1 left): the takedown boss near the pad (L 590, H 88) both sides, the
    # left side's safety lever over the cut behind the magazine (R1, with its red dot), screw heads (F1)
    for side in (1, -1):
        disc_x(b, 590.0, 88.5, 5.2, side * (WL - 1.0), side * (WL + 1.6), seg=18, mat="black")
        disc_x(b, 590.0, 88.5, 2.6, side * (WL + 1.0), side * (WL + 2.2), seg=12, mat="cover")
        for sL, sH in ((543.0, 85.0), (517.0, 76.5)):
            disc_x(b, sL, sH, 2.2, side * (WL - 1.0), side * (WL + 0.8), seg=12, mat="cover")
    slab(b, [(518.0, 63.0), (520.0, 67.5), (536.0, 72.0), (538.0, 68.5), (533.0, 64.5)], half=1.4, bevel=0.5,
         res=0, mat="black", x0=WL + 0.8)
    disc_x(b, 522.0, 65.0, 3.0, WL, WL + 2.4, seg=12, mat="black")
    # pass 5: the sling loops either side of the butt's foot, ahead of the pad (the rear photo, armiya_2018/07)
    for side in (1, -1):
        slab(b, [(575.0, 14.0), (575.0, 30.0), (578.0, 33.0), (590.0, 33.0), (593.0, 30.0), (593.0, 14.0)],
             holes=[[(578.5, 17.5), (578.5, 28.5), (589.5, 28.5), (589.5, 17.5)]], half=1.4, bevel=0.5, res=0,
             mat="steel", x0=side * (WL + 1.2))
    # the top rail: crossbars 13.6 mm apart on a base, from the receiver's front to the rear sight
    kit.picatinny(b, *sorted((P(343.0, 0)[0], P(163.0, 0)[0])),
                  lambda u, h, y: Vector((u, y, RAIL_FACE - H0 + h)), base_w=19.0, base_h=1.0, tooth_w=21.0,
                  tooth_h=1.8, pitch=13.6, tooth_len=8.6, mat="black")
    slab(b, LUG, half=11.0, bevel=1.5, res=1, mat="black")
    # the rear sight, standing (F1)
    slab(b, REAR_BASE, half=8.0, bevel=0.8, res=0, mat="black")
    slab(b, REAR_HOOD, half=6.5, bevel=0.6, res=0, mat="black")
    slab(b, REAR_LEAF, half=5.0, bevel=0.6, res=0, mat="black")
    disc_x(b, REAR_DRUM[0], REAR_DRUM[1], REAR_DRUM[2], -9.5, 9.5, seg=24, mat="black")
    slab(b, [(376.0, 143.0), (376.0, 147.5), (387.0, 147.5), (387.0, 143.0)], half=7.0, bevel=0.5, res=0,
         mat="black")                                                   # the drum's boss on the base (F1)
    sights["rear"] = {"L": (341.0, 389.5), "above": 144.6, "to": 144.3, "kind": "collapse", "aperture": APERTURE}
    # the front sight: base, and the leaf (two ears round a post) standing from its hinge
    slab(b, [(6.0, 121.0), (6.0, 131.0), (9.0, 135.5), (24.0, 135.5), (26.0, 131.0), (26.0, 121.0)], half=8.0,
         bevel=1.0, res=0, mat="black")
    hL, hH = FRONT_HINGE
    t = math.radians(FRONT_LEAN)

    def lean(L, H):          # a point of the leaf drawn upright from the hinge, leant back
        u, v = L - hL, H - hH
        return (hL + u * math.cos(t) + v * math.sin(t), hH - u * math.sin(t) + v * math.cos(t))

    top = hH + FRONT_LEAF
    for side in (1, -1):
        slab(b, [lean(*q) for q in ((hL - 4.0, hH - 3.0), (hL - 4.0, top - 6.0), (hL - 2.0, top), (hL + 2.0, top),
                                    (hL + 4.0, top - 6.0), (hL + 4.0, hH - 3.0))], half=1.2, bevel=0.3, res=0,
             mat="black", x0=side * 5.4)
    slab(b, [lean(*q) for q in ((hL - 3.6, hH - 1.0), (hL - 3.6, top - 10.0), (hL + 3.6, top - 10.0),
                                (hL + 3.6, hH - 1.0))], half=6.6, bevel=0.6, res=0, mat="black")       # the leaf
    slab(b, [lean(*q) for q in ((hL - 1.0, top - 11.0), (hL - 1.0, top - 4.0), (hL + 1.0, top - 4.0),
                                (hL + 1.0, top - 11.0))], half=1.0, bevel=0.2, res=0, mat="black")     # the post
    disc_x(b, *lean(hL, hH + 18.0), 4.0, -9.0, 9.0, seg=14, mat="black")                               # its knob
    sights["front"] = {"hinge": FRONT_HINGE, "L": (hL - 6.0, hL + 18.0), "above": 134.8}
    ob = b.to_object("VKS_BODY")
    return sg.join(ob, [build_handguard(), build_receiver()]), sights


def build_can():
    """VKS_SUPPRESSOR (user, 2026-12-16: the can comes off, "Detachable, may spawn without"): the approved can as it
    was in VKS_BODY, its body from 2 mm inside the handguard's face to its front ring and recessed end cap, plus its
    real neck (F1: 62 mm long, 26 mm across, a step at its middle) that goes into the handguard's socket, hidden when
    fitted. Drawn about the gun's `canon` (the handguard's face on the bore), +Y forward."""
    b = kit.Builder()
    lathe_y(b, BORE, [(62.0, 0.0), (62.0, 12.4), (61.0, 13.4), (32.0, 13.4), (31.0, 12.9), (2.0, 12.9), (2.0, CAN_R - 1.0),
                      (0.0, CAN_R), (-CAN_L + 9.0, CAN_R), (-CAN_L + 8.0, CAN_R - 1.4), (-CAN_L + 1.5, CAN_R - 1.4),
                      (-CAN_L, CAN_R - 3.0), (-CAN_L, 0.0)], seg=40, mat="can")
    ob = b.to_object("VKS_SUPPRESSOR")
    oy, oz = P(0.0, BORE)
    for v in ob.data.vertices:
        v.co.y -= oy * K
        v.co.z += oz * K            # mesh data z is game -z (the magazine's shift)
    return ob


def fold_states(body, sights):
    """VKS_BODY (sights up) -> VKS_BODY_FD: the rear sight's hood, leaf and drum collapsed onto its base
    (flip_sights.fold), the front leaf turned back about its hinge to lie along the handguard's top (F1)."""
    fd = flip_sights.copy(body, "VKS_BODY_FD")
    flip_sights.fold(fd, sights["rear"], K, L0, H0, half=10.0)
    hL, hH = sights["front"]["hinge"]
    La, Lb = sights["front"]["L"]
    a = math.radians(90.0 - FRONT_LEAN)
    for v in fd.data.vertices:
        L, H, x = L0 - v.co.y / K, H0 - v.co.z / K, v.co.x / K
        if not (La <= L <= Lb and H > sights["front"]["above"] and abs(x) <= 10.0):
            continue
        u, w = L - hL, H - hH          # turn about the hinge, the top towards the butt (+L), down onto the top
        L2, H2 = hL + u * math.cos(a) + w * math.sin(a), hH - u * math.sin(a) + w * math.cos(a) - 3.8
        v.co.y, v.co.z = (L0 - L2) * K, -(H2 - H0) * K
    fd.data.update()
    return fd


def build_bolt():
    """The charging handle on the right side's top edge, at the front of its slot (F1 L 200; the Kalashnikov
    magazine's photo of it from the right and above: a block with a ribbed face, standing out and up)."""
    b = kit.Builder()
    slab(b, [(198.0, 124.0), (198.0, 133.5), (201.0, 136.0), (224.0, 136.0), (226.0, 133.5), (226.0, 124.0)],
         half=4.5, bevel=1.0, res=1, mat="steel", x0=-(WR + 3.0))
    # pass 5: its grip, a rearward-facing ribbed lip standing out from the block (Kalashnikov magazine, from the
    # right and above), and the stem into the slot
    for i in range(4):
        slab(b, [(222.0 + i * 0.0, 125.0 + i * 3.0), (222.0, 126.6 + i * 3.0), (227.5, 126.6 + i * 3.0),
                 (227.5, 125.0 + i * 3.0)], half=1.0, bevel=0.3, res=0, mat="steel", x0=-(WR + 7.0))
    slab(b, [(201.0, 127.0), (201.0, 132.0), (223.0, 132.0), (223.0, 127.0)], half=3.0, bevel=0.6, res=0,
         mat="steel", x0=-(WR - 1.0))
    return b.to_object("VKS_BOLT")


def turn(verts, pivot, axis, deg):
    """Turn builder verts (game mm: x, y = L0 - L, z = H - H0) about `pivot` (x, L, H) round axis 'X' or 'Y'."""
    px, pL, pH = pivot
    p = Vector((px, L0 - pL, pH - H0))
    r = Matrix.Rotation(math.radians(deg), 3, axis)
    for v in verts:
        v.co = r @ (v.co - p) + p


# The bipod, measured (2026-12-15 rework, the user: "VKS has some weird bipod going on"):
# B1 = references/vks/b1_bipod_front.jpg (= search/вкс_выхлоп_выставка/30.jpg, the Kalashnikov magazine's photo of
# the bipod alone, seen from the muzzle; 2.155 px a mm from the clamp's collar = the handguard's 45 mm): the collar
# round the handguard's front with side wings down to 57 mm under the bore (H 43) and a knob on the gun's left
# (+X, the viewer's right from the muzzle); the column of two flat bars 18 mm across; the hinge pin (axis along the
# gun) at its foot; two legs 154 mm long, 13 mm wide, 37 degrees off vertical each side, bent-out flat feet. D1 =
# Lazarev's side photo (vks_snayperskaya_12_7/05, 1.08 px a mm from the can): the column 44 mm from the handguard's
# floor to the pin (H 8), the feet 212 mm under the bore (H -112), the legs 14 mm deep along the gun with a row of
# round holes (also R2, /09: eight). R1 / R2: the whole bipod leans back towards the shooter a little (6 degrees,
# a guess). Folded (F1): the column telescoped in, the closed legs turned back under the handguard, their holed
# faces outward: two bars side by side from L 16 to 160, H 53-66.
LEG_L = 152.0                        # B1 154, D1 150 (the legs' run from the pin to the foot)
LEG_W = 13.0                         # across (B1)
LEG_D = 14.0                         # along the gun (D1)
LEG_SPLAY = 31.0                     # off vertical: B1's pin-to-foot line reads 37, its feet's span (193 mm) 31
PIN_H = 8.0                          # the hinge pin (D1)
LEAN_BACK = 6.0                      # the whole bipod towards the butt (R1, R2: a guess at the angle)


def bipod_clamp(b):
    """The collar's wings either side of the handguard's front, the block under it and the left side's knob (B1);
    in both nodes, so the clamp shows whichever is drawn."""
    for side in (1, -1):
        slab(b, [(2.0, 92.0), (24.0, 92.0), (24.0, 52.0), (21.0, 45.5), (13.0, 43.0), (5.0, 45.5), (2.0, 52.0)],
             half=3.0, bevel=1.0, res=1, mat="black", x0=side * (WR + 2.8))
    slab(b, [(-1.0, 66.0), (23.0, 66.0), (23.0, 47.0), (-1.0, 47.0)], half=WR + 1.0, bevel=1.2, res=1, mat="black")
    disc_x(b, 13.0, 96.0, 6.0, WR + 4.5, WR + 10.0, seg=16, mat="black")
    disc_x(b, 13.0, 96.0, 3.5, WR + 9.5, WR + 12.0, seg=12, mat="steel")


def holed_leg(b, L, top, bottom, x0, n=8):
    """A leg (flat bar LEG_D along the gun, LEG_W across) from H `top` down to `bottom`, its row of round holes
    through it across the gun."""
    pitch = (top - bottom - 16.0) / (n - 1)
    holes = [ellipse(L, top - 8.0 - i * pitch, 4.2, 4.2, 14) for i in range(n)]
    return slab(b, [(L - LEG_D / 2, top), (L + LEG_D / 2, top), (L + LEG_D / 2, bottom), (L - LEG_D / 2, bottom)],
                holes=holes, half=LEG_W / 2, bevel=0.6, res=0, mat="black", x0=x0)


def build_bipod(deployed):
    b = kit.Builder()
    hL = BIPOD_PIVOT[0]
    if not deployed:
        # F1: the two closed legs turned back under the handguard, holes showing, ahead of the guard
        # their holes half hidden by the handguard's floor (H 64) and dark (F1's scallops): the retracted column
        # lies between them
        for side in (1, -1):
            holes = [ellipse(26.0 + i * 18.4, 63.0, 4.2, 4.2, 14) for i in range(8)]
            slab(b, [(16.0, 53.0), (16.0, 66.0), (160.0, 66.0), (160.0, 53.0)], holes=holes, half=LEG_W / 2 - 0.3,
                 bevel=0.6, res=0, mat="black", x0=side * (LEG_W / 2 + 0.3))
        slab(b, [(16.5, 53.0), (16.5, 65.5), (159.5, 65.5), (159.5, 53.0)], half=1.2, bevel=0.3, res=0, mat="dark")
        bipod_clamp(b)
        return b.to_object("VKS_BIPOD_FOLDED")
    # the column: two flat bars side by side (B1 18 mm across, D1 thin along the gun) from the clamp to the pin
    for side in (1, -1):
        slab(b, [(hL - 3.5, 53.0), (hL + 3.5, 53.0), (hL + 3.5, PIN_H - 6.0), (hL - 3.5, PIN_H - 6.0)], half=4.2,
             bevel=0.6, res=0, mat="black", x0=side * 4.7)
    # the hub on the pin (B1: about 24 mm across) and the pin's head
    lathe_y(b, PIN_H, [(hL - 9.0, 0.0), (hL - 9.0, 11.0), (hL + 9.0, 11.0), (hL + 9.0, 0.0)], seg=20, mat="black")
    lathe_y(b, PIN_H, [(hL - 11.0, 0.0), (hL - 11.0, 3.5), (hL + 11.0, 3.5), (hL + 11.0, 0.0)], seg=12, mat="steel")
    # the legs, hinged on the pin, splayed; each with its foot bent out flat
    t = math.radians(LEG_SPLAY)
    for side in (1, -1):
        x0 = side * (LEG_W / 2 + 0.5)
        lv = holed_leg(b, hL, PIN_H + 6.0, PIN_H - LEG_L, x0)
        turn(lv, (x0, hL, PIN_H), 'Y', -side * LEG_SPLAY)
        ex, eH = x0 + side * LEG_L * math.sin(t), PIN_H - LEG_L * math.cos(t)
        y0_, y1_ = sorted((L0 - (hL - LEG_D / 2 - 1.0), L0 - (hL + LEG_D / 2 + 1.0)))
        xa, xb = sorted((ex - side * 6.0, ex + side * 10.0))   # B1: the feet bent out about 10 mm
        b.box(xa, xb, y0_, y1_, eH - 3.0 - H0, eH + 0.5 - H0, mat="black", bevel=0.6)
    turn(list(b.bm.verts), (0.0, hL, 66.0), 'X', -LEAN_BACK)
    bipod_clamp(b)
    return b.to_object("VKS_BIPOD_DEPLOYED")


MAG_PANELS = ((49.0, 79.0), (-3.5, 45.0))


def build_magazine():
    m = kit.Builder()
    slab(m, MAG, half=WM, bevel=2.0, res=1, mat="mag")
    ob = m.to_object("127x55Magazine5_VKS")
    # pass 7: the two side panels sunk 0.8 mm (F1, Lazarev: a raised rim round each; were paint); cut in the body
    # alone (a cut of the joined parts merged the floor plate's overlap and failed the volume check), the lower one
    # stopping above the floor plate (H -6)
    cutters = []
    for side in (1, -1):
        for a_, c_ in MAG_PANELS:
            c = kit.Builder()
            slab(c, rrect(362.0, 456.0, a_, c_, 3.0), half=1.0, bevel=0.0, res=0, mat="mag", x0=side * (WM + 0.2))
            cutters.append(c.to_object("panel"))
    sg.cut(ob, cutters)
    b = kit.Builder()
    slab(b, [(354.0, -6.0), (354.0, -13.1), (461.0, -13.1), (461.0, -6.0)], half=WM + 0.8, bevel=1.5, res=1,
         mat="mag")                                                      # the floor plate
    lathe_y(b, 94.0, [(367.0, 0.0), (369.0, 7.0), (395.0, 10.3), (458.0, 10.6), (458.0, 0.0)], seg=12, mat="brass")
    ob = sg.join(ob, [b.to_object("mag_rest")])
    oy, oz = P(*MAG_O)
    for v in ob.data.vertices:
        v.co.y -= oy * K
        v.co.z += oz * K
    return ob


# ---------------------------------------------------------------------------------------------- painting
BASE = {"black": (56, 57, 60), "dark": (16, 16, 18), "steel": (92, 93, 96), "grip": (48, 48, 50),
        "can": (60, 61, 63), "rubber": (40, 40, 41), "mag": (84, 84, 87), "brass": (176, 140, 70),
        "cover": (80, 80, 82)}


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x, L, H = p[..., 0], L0 - p[..., 1], p[..., 2] + H0
    if kind == "mag":
        L, H = L + (MAG_O[0] - L0), H + (MAG_O[1] - H0)
    if kind == "can":                    # drawn about `canon` (build_can)
        L, H = L - L0, H + (BORE - H0)
    side = np.abs(n[..., 0]) > 0.6
    right = side & (n[..., 0] < 0)
    left = side & (n[..., 0] > 0)
    blk = mat == MATS.index("black")
    if kind == "body":
        col[blk & right & (L > 205.0) & (L < 345.0) & (H > 128.2) & (H < 132.8)] = 14     # the handle's slot
        col[blk & right & (L > 205.0) & (L < 245.0) & (H > 97.0) & (H < 110.0)] = 22      # the guide's window (F1)
        col[blk & right & (L > 590.0) & (L < 595.5) & (H > 62.0) & (H < 77.0)] = 16       # the sling slot
        col[blk & left & (np.hypot(L - 529.0, H - 74.5) < 1.6)] = (170, 30, 30)              # the safety's red dot
        col[blk & left & (np.hypot(L - 529.0, H - 58.5) < 1.2)] = (205, 205, 205)          # and its white one
        # pass 7: the screw heads' slots (the heads are geometry now)
        cv = mat == MATS.index("cover")
        for sL, sH, _ in SCREWS:
            col[cv & side & (np.abs(L - sL) < 2.4) & (np.abs(H - sH) < 0.45)] = 20
        # the socket and the crown's bore (the can off)
        # (the handguard's own front wall closes it 1.2 mm in: painted as the socket's dark depth, the crown's bore)
        sock = (n[..., 1] > 0.6) & (L > 0.0) & (L < 9.0)
        col[sock & (np.hypot(x, H - BORE) < 14.0)] = 14
        col[sock & (np.abs(np.hypot(x, H - BORE) - 11.0) < 0.8)] = 30
        col[sock & (np.hypot(x, H - BORE) < 6.5)] = 4
    if kind == "can":
        # the bore of the can, its skin
        cn = mat == MATS.index("can")
        col[cn & (n[..., 1] > 0.6) & (np.hypot(x, H - BORE) < 8.0)] = 8
        sk = cn & (np.abs(n[..., 1]) < 0.4)
        col[sk] *= (0.94 + 0.08 * kit.vnoise(p, 3.0, 7))[sk][:, None]
    if kind == "body":
        ap = APERTURE
        col[blk & (np.abs(n[..., 1]) > 0.6) & (np.abs(L - ap[0]) < 6.0) & (np.hypot(x, H - ap[1]) < 2.0)] = 150
        col[blk & (np.abs(n[..., 1]) > 0.6) & (np.abs(L - ap[0]) < 6.0) & (np.hypot(x, H - ap[1]) < 1.3)] = 6
        rub = mat == MATS.index("rubber")
        # the pad: a plate in front (L 600-618), the ribbed rubber behind (F1: ridges down its rear face)
        col[rub & side & (L < 618.0)] *= 1.25
    if kind == "mag":
        mg = mat == MATS.index("mag")
        # F1: two shallow panels a side split by a ledge at H 47, a lighter floor plate
        # pass 7: the panels are sunk now; their floors a shade darker and matte, the rims worn lighter
        for a_, c_ in MAG_PANELS:
            pan = kit.rounded_rect(L, H, 362.5, 455.5, a_ + 0.5, c_ - 0.5, 2.6)
            col[mg & side & pan] *= 0.85
            col[mg & side & ~pan & kit.rounded_rect(L, H, 359.0, 459.0, a_ - 3.0, c_ + 3.0, 4.0)] *= 1.12
        col[mg & (H < -9.0)] *= 1.3
    return np.clip(common(maps, col), 0, 255)


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.92 + 0.16 * mott)[..., None]
    col *= (0.86 + 0.3 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 34.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def texture(objects, kinds, size, path):
    bake = max(size * (2 if size >= 1024 else 4), kit.BAKE)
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
    out = {"VKS": {
        "muzzle": {"offset": gp(-0.6, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(0.0, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_O), "rotate": ZERO},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        # GoM's optics on the top rail over the receiver: 4.5 mm over the slot floors (the Mk 14's rule)
        "rail_up": {"offset": gp(250.0, RAIL_FACE + 4.5), "rotate": ZERO},
        "scope": {"offset": gp(245.0, RAIL_FACE + 4.5), "rotate": ZERO},
        "bipod_folded": {"offset": ZERO, "rotate": ZERO},
        "bipod_deployed": {"offset": ZERO, "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }}
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "127x55Magazine5_VKS, origin at the top of its front edge, inside the well",
        "muzzle": "the handguard's front plate (the can off)",
        "canon": "the handguard's face on the bore: VKS_SUPPRESSOR is drawn about it (its front %.1f mm ahead)" % CAN_L,
        "bolt_fired": "VKS_BOLT (the charging handle) back %.0f mm (a guess)" % BOLT_TRAVEL,
        "bipod": "VKS_BIPOD_FOLDED / VKS_BIPOD_DEPLOYED are modelled in place (zero offsets): show one of them",
        "sights": "VKS_BODY has both iron sights up; VKS_BODY_FD both folded (every optic: the sight line is the rail's)",
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K, "mag_origin_mm": list(MAG_O),
                      "bipod_pivot_mm": list(BIPOD_PIVOT),
                      "photo": {"file": "references/vks/m1_assembled.png", "x0": 1105.0, "y0": 308.5, "s": 1.569,
                                "size": [1904, 600]}}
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
    os.makedirs(TEX_DIR, exist_ok=True)
    body, sights = build_body()
    can = build_can()
    parts = [body, build_bolt(), build_bipod(False), build_bipod(True), can, build_magazine()]
    weighted_normals(parts)
    kit.unwrap(parts, 0.003)
    texture(parts, ["body", "bolt", "bipod", "bipod", "can", "mag"], 1024, os.path.join(TEX_DIR, "VKS.png"))
    bounds = {o.name: kit.bounds_of(o) for o in parts}
    mag = parts.pop()
    fd = fold_states(parts[0], sights)
    kit.export(parts + [fd], FBX)
    kit.export([mag], FBX_MAGS)
    # the off hand's point on the magazine for the bullpup (FAMAS) reload: GoM's FAMAS 25's own, moved by the two
    # meshes' centres (build_ash12.py's way)
    gom_mag = kit.import_mesh(os.path.join(kit.GOM, "models_X/weapons/magazines/assault_rifles.fbx"),
                              "556x45Magazine25_STANAG")
    prop2 = {mag.name: kit.bip01_prop2(mag, gom_mag, ([0.0200, 0.0538, -0.0146], [-94.96, 23.43, -89.82]))}
    out = points(bounds)
    out["_mag_prop2"] = prop2
    with open(POINTS_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")
    for name, bd in bounds.items():
        print("%-28s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
