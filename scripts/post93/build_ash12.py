"""ASh-12 (2011) model and textures for GoM Extension: Guns of Tien's Post-93 add-on (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_ash12.py

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_ASH12.fbx            ASH12_BODY
    M/models_X/weapons/magazines/GunsOfTienPost93_ASH12_magazines.fbx  127x55Magazine10_ASH12, 127x55Magazine20_ASH12
    M/models_X/weapons/parts/GunsOfTienPost93_ASH12_parts.fbx          ASH12_Muzzle_Brake, ASH12_Suppressor (the
                                                                       compact can), ASH12_Suppressor_Long
    M/textures/weapons/GunsOfTienPost93/ASH12.png        512 (the body)
    M/textures/weapons/GunsOfTienPost93/ASH12_parts.png  256 (magazines, muzzle parts)
    scripts/post93/ash12_points.json                     attachment points (game space)

TsKIB SOO's 12.7x55mm bullpup for the FSB, the 2011 gun (user, 2026-12-05: "ash-12 pls"; magazines 10 and 20, no
grenade launcher). Coverage of every part by photo: docs/ash12_coverage.md.

Measured on KBP's "Штурмовой автомат АШ-12 обр. 2011 г." (references/ash12/search/шак_12_армия_2018/12.png, K1: the
RIGHT side, muzzle on the right, 2000 x 996, the 10-round magazine and the compact can on): 2.305 px a mm, from the
body's 1556 px (butt toe to the handguard's front face) against Modern Firearms' 675 mm; the 10-round magazine's
front-to-back depth then reads 81 mm against 82 measured beside a 73 mm round (аш_12_магазин_10_патронов/24.jpg).
Frame (L, H) mm: L back from the handguard's front face (column 1578), H up with the bore at H 100 (row 325, the can's
axis), read off 5 mm grid crops (`py -I scripts/photo_grid.py PHOTO 1578 325 2.305 L_FROM L_TO H_FROM H_TO 2.2 OUT
--flip`). Parts from the parts layout P1 (shak_12_rifle_left_side/03.jpg, right side, 0.90 px a mm): the 20-round magazine
239 long (244 on the rounds photo); the muzzle parts from its large copy P1L (see "muzzle parts" below).
Width from the user's photo of a ShAK-12 from the front (references/ash12/user_front_shak12_2026-12-05.jpg, real, at
an expo; the handguard is the same as the 2011 gun's apart from the ShAK's tall front sight at the muzzle): the
handguard's front an upright oval about 0.6 as wide as tall once the camera's angle is allowed for, so 56 mm (half
28), the side rails out to about 80, the underside narrowing to the bottom rail, the muzzle a recessed round opening
about 35 mm across with the barrel's end inside. Still guesses, named: the receiver and butt as wide as the
handguard; the magazine 34 mm thick; the carrying handle 24; what the round knob on the handguard's sides is (drawn
as a fixed knob). The user's render (references/ash12/user_render_shak12_2026-12-05.jpg, the later ShAK-12, CGI)
shows the handle's side plates.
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_ASH12.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_ASH12_magazines.fbx")
FBX_PARTS = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_ASH12_parts.fbx")
POINTS_JSON = os.path.join(HERE, "ash12_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "poly", "dark", "grip", "bright"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 301.0, 65.0                 # the pistol grip's rear-top (GoM's rifle origin rule)
W = 28.0                             # the body's half width (the user's front photo, see the docstring)

# pass 8 (user: "the mag also sits awkwardly ... the mag should fit on the gun's mag hole"): the magazine is a box
# ROTATED 11 degrees, foot forward, its floor square to its sides (K1: the 10's front edge L 377 / H 58 to L 360.5 /
# H -33, its rear edge L 456 / H 35 to L 445 / H -52, the floor's front corner 19 mm higher than its rear; M1's 20
# the same lean, its ribs sloping the same way), not the sheared box of passes 0-7 with a level floor. Its rear edge
# runs out of the housing's rear (L 456 at H 35), its front up behind the housing's swept front edge into the
# receiver (visible up to H 62).
MAG_LIPS = (382.5, 88.0)             # the magazine's front at the feed lips (inside the receiver)
MAG_TILT = 11.0                      # degrees, the foot forward, the whole box rotated
MAG_DEPTH = 82.0                     # front to back
MAG_HALF = 17.0                      # a guess (12.7x55 double stack: 14.9 mm heads staggered, plus the walls)
MAG_LEN = {10: 123.0, 20: 240.0}     # lips to the floorplate's bottom along the front edge: the 10 to H -33 on K1;
                                     # the 20 from P1's loose magazine (239)
# The magazine is curved, not straight (user, 2026-12-05: "Is the mag of ash 12 straight?" ... "we need our models to
# be as close to realistic"; passes 0-9 drew a straight box, never checked): every real photo shows its ribs fanning
# down its length, P1L's loose 20 from 21 to 27.5 degrees (top rib to bottom), M1's from about 7 to 11, and P1L's rear
# edge bows about 4 mm off straight over 147 mm. Read as one even bend of about 7 degrees over the 20's 240 mm, the
# foot curling forward (as an AK's); an estimate from those photos, no drawing. The front edge leaves the lips at
# MAG_TILT less half the 10's own turn, so the 10 (K1, where MAG_TILT was measured) keeps K1's line through lips and foot.
MAG_BEND = math.radians(7.0) / 240.0          # radians a mm along the front edge


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the bore at height H: profile [(L, radius)]."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def disc_x(b, L, H, r, x0, x1, seg=24, mat="steel"):
    x0, x1 = sorted((x0, x1))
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


def rail_top(b, La, Lb, H, width=21.2):
    """A Picatinny rail on top, its mounting face at H, from L La to Lb."""
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((u, y, H - H0 + h)), base_w=width - 4.0,
                  base_h=2.5, tooth_w=width, tooth_h=3.5, mat="metal")


def rail_side(b, La, Lb, Ha, Hb, side):
    """A Picatinny rail on a side (side +1 = the gun's left, +X), from H Ha to Hb, standing out of x = side * W."""
    hc = (Ha + Hb) / 2.0 - H0
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((side * (W + h), y, hc + u)),
                  base_w=Hb - Ha - 4.0, base_h=2.5, tooth_w=Hb - Ha, tooth_h=3.5, mat="metal")


def rail_bottom(b, La, Lb, H, width=21.2):
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((u, y, H - H0 - h)), base_w=width - 4.0,
                  base_h=2.5, tooth_w=width, tooth_h=3.5, mat="metal")


# ---------------------------------------------------------------------------------------------- the profiles (K1)
# the body: handguard front face L 3.6 (H 58.5-131.4), the top flat at H 131.4 under the rail, a step at the
# rail's end (L 363.5), the receiver cover to L 606 and the butt to its toe (L 672, H -2); underneath the stock's
# curve up to the magazine housing (L 380-472, its bottom H 38), the receiver's bottom H 65 past the grip, the
# handguard's underside H 58.5 from L 188 forward (g_butt, g_mag, g_mid, g_front crops)
# the underside ahead of the trigger guard (K1 at 1 mm, user 2026-12-05: "The trigger guard also doesnt touch the gun
# on the front end"): the body comes back to the guard's front post at H 58 and the post rises into it (up to pass 9
# it sloped up from L 190 to 196.5, H 68.5, leaving a gap in front of the post); its rear face L 198.5, behind the
# post's centre (L 196.5), so the bevel cannot open a gap
BODY = [(3.6, 58.5), (3.6, 131.4), (363.5, 131.4), (363.5, 132.0), (606.0, 132.0), (663.0, 132.6),
        (663.6, 72.0), (667.0, 22.5), (672.0, 4.8), (670.0, -2.1), (650.0, 1.5), (627.7, 4.4), (576.5, 6.8),
        (566.6, 12.6), (560.7, 20.5), (552.8, 30.4), (543.0, 38.3), (529.0, 45.2), (517.0, 48.2), (488.0, 49.0),
        (468.0, 41.0), (374.4, 65.0), (249.0, 65.0), (249.0, 68.5),
        (198.5, 68.5), (198.5, 60.0), (197.0, 58.0),
        (188.0, 58.0)]
# the rubber butt pad with its five holes (g_butt: L 637-672, holes at L 646.5, H 37-81)
BUTT_PAD = [(637.0, 0.5), (637.0, 132.6), (663.0, 132.6), (663.6, 72.0), (667.0, 22.5), (672.0, 4.8), (670.0, -2.1),
            (650.0, 1.5)]
PAD_HOLES = [(646.5, h) for h in (80.7, 69.8, 59.0, 48.2, 37.3)]
# the carrying handle: uprights L 190-200 and 327-363.5, the bar H 163-182. Pass 8 (user: "The carrying handle DOES
# NOT SIT on top of the rails"): its feet stand on the receiver's top (H 132) and straddle the top rail, which runs on
# through its window (K1, M1, the user's render: screws low on each foot, the rail's teeth seen inside the window);
# passes 0-7 stood it on the teeth (H 141.4). Its own rail covers only the bar's front part (K1: L 185-298); behind it
# the rear sight's elevation screw and leaf (L 298-363).
HANDLE = [(190.0, 132.0), (190.0, 182.0), (363.5, 182.0), (363.5, 132.0), (327.0, 132.0), (327.0, 163.0),
          (200.0, 163.0), (200.0, 132.0)]
HANDLE_SCREWS = [(194.5, 147.7), (346.0, 147.7)]          # K1: the heads low on each foot
# the iron sights, both UP (user: "By default, iron sights are up"). Rear: a leaf standing on the handle's rear end
# (M1: its top about 60 mm over the top rail, 22 over the handle; the user's render: two ears round an aperture), the
# elevation screw along the bar ahead of it (M1's serrated drum, K1's rod L 298-346). Front: K1 shows it folded back
# (the block L 8.6-61.6 on the rail's front); raised it is a tall post at the rail's front (M1: about 17 mm long, its
# top 48 mm over the rail; the user's front photo: a base with wings, a narrow stem, a U of two ears round the post)
REAR_BASE = [(298.0, 182.0), (298.0, 186.0), (363.5, 186.0), (363.5, 182.0)]
REAR_LEAF = [(349.0, 182.0), (349.0, 196.0), (351.0, 199.0), (361.0, 199.0), (363.0, 196.0), (363.0, 182.0)]
REAR_APERTURE = (356.0, 193.0, 1.8)                       # L, H, radius (painted through the leaf's faces)
FRONT_BASE = [(4.0, 140.0), (4.0, 152.0), (30.0, 152.0), (33.0, 140.0)]
FRONT_STEM = [(9.0, 150.0), (9.0, 178.0), (21.0, 178.0), (21.0, 150.0)]
FRONT_EARS = [(10.0, 176.0), (10.0, 189.0), (11.5, 191.0), (18.5, 191.0), (20.0, 189.0), (20.0, 176.0)]
FRONT_POST = [(13.5, 178.0), (13.5, 187.5), (16.5, 187.5), (16.5, 178.0)]
FRONT_FOLDED = [(8.6, 140.0), (8.6, 156.0), (10.5, 158.0), (61.6, 158.0), (61.6, 140.0)]   # K1, folded back
# the pistol grip: its rear edge (L 300-318), the toe forward and down to H -28.3, the front edge (L 254-266)
GRIP = [(300.0, 65.0), (303.4, 39.7), (311.2, 24.0), (317.6, 8.2), (317.2, -1.7), (311.2, -11.6), (301.4, -19.5),
        (289.5, -25.4), (273.8, -28.3), (266.0, -21.4), (262.0, 4.2), (258.0, 24.0), (250.0, 34.0), (249.0, 36.5), (249.0, 65.0)]
# the trigger guard: from the grip's front forward at H 36.5 and up to the receiver at L 196.5
# pass 2 (the openings check on K1): the guard's window top H 68.5, the grip's front edge at L 249
GUARD_LINE = [(250.0, 36.5), (210.0, 36.5), (205.0, 37.4), (201.0, 39.8), (198.5, 43.5), (197.2, 48.5), (196.5, 68.0)]
# the trigger (user, 2026-12-05: "the trigger comparison", "Straighten the curves", "Rework it. It's bad", then of the
# first K1 trace: "I like this, but make it shorter, and make it more look like a '('"): the first trace's blade,
# 9.6 mm deep at the root tapering to 1.6 at the tip, on an even circular arc whose ends both lie forward and whose
# middle bows 4 mm back (a "(" seen from the right, muzzle right), its tip at H 43 instead of K1's 36.
def _trigger(n=16, bow=4.0, root=(226.8, 68.5), tip=(225.6, 43.0)):
    (l0, h0), (l2, h2) = root, tip
    cl, ch = (l0 + l2) / 2, (h0 + h2) / 2
    half = math.hypot(l2 - l0, h2 - h0) / 2
    ul, uh = (l2 - l0) / (2 * half), (h2 - h0) / (2 * half)    # along the chord, root to tip
    nl, nh = -uh, ul
    if nl < 0:
        nl, nh = -nl, -nh                                       # the normal pointing back (+L)
    r = (half * half + bow * bow) / (2 * bow)                   # the circle through root, tip and the bowed middle
    ol, oh = cl - nl * (r - bow), ch - nh * (r - bow)           # its centre, ahead of the chord
    a0, a2 = math.atan2(h0 - oh, l0 - ol), math.atan2(h2 - oh, l2 - ol)
    front, back = [], []
    for i in range(n + 1):
        t = i / n
        a = a0 + (a2 - a0) * t
        L, H = ol + r * math.cos(a), oh + r * math.sin(a)
        dl, dh = (L - ol) / r, (H - oh) / r                     # outward = back
        w = (9.6 + (4.0 - 9.6) * t / 0.6 if t < 0.6 else 4.0 + (1.6 - 4.0) * (t - 0.6) / 0.4) / 2.0
        front.append((L - w * dl, H - w * dh))
        back.append((L + w * dl, H + w * dh))
    front[0], back[0] = (front[0][0], h0), (back[0][0], h0)
    return [back[0]] + front + back[1:][::-1]


TRIGGER = _trigger()
# the safety "П" above the trigger, the selector "ОД / АВ" behind the magazine, the butt's latch lever
SAFETY = [(232.0, 80.5), (232.0, 85.0), (256.0, 85.0), (258.0, 82.5), (256.0, 80.5)]
SELECTOR = [(505.0, 70.0), (505.0, 76.0), (528.0, 76.0), (530.0, 73.0), (528.0, 70.0)]
BUTT_LEVER = [(584.0, 88.0), (586.0, 92.0), (620.0, 101.0), (622.0, 97.0), (590.0, 85.5)]
# the magazine release hanging at the housing's rear (L 466-474, down to H 34)
MAG_RELEASE = [(466.0, 34.0), (466.0, 40.0), (472.0, 50.0), (474.0, 50.0), (474.0, 40.0), (470.0, 34.0)]
# the round knob on each side at the handguard's rear in its square housing (L 191-216.5, H 76-105.8)
KNOB = (204.7, 89.0, 10.8)
KNOB_HOUSING = [(191.0, 76.0), (191.0, 105.8), (216.5, 105.8), (216.5, 76.0)]
# the right side: the ejection port's plate (L 381-450, H 91-117)
PORT = [(381.0, 91.3), (381.0, 117.4), (450.0, 117.4), (450.0, 91.3)]


def build_body(scoped=False):
    b = kit.Builder()
    # the butt narrows a little behind the stock's curve (the user's render: its rear end reads a touch slimmer); the
    # pad stands 0.4 mm proud of the body's sides
    def taper(verts):
        for v in verts:
            L = L0 - v.co.y
            if L > 560.0:
                v.co.x *= 1.0 - 0.08 * min((L - 560.0) / 100.0, 1.0)
    def narrow(verts):
        """The handguard's underside narrows to the bottom rail (the front photo): 0.72 at H 58.5, full at H 80."""
        for v in verts:
            L, H = L0 - v.co.y, v.co.z + H0
            if L < 192.0 and H < 80.0:
                v.co.x *= 1.0 - 0.28 * min((80.0 - H) / 21.5, 1.0)
    # pass 3 (user: "These look terrible"): the body is built in layers as the photos show it, not one slab. The core
    # (the whole side outline) sits 1.8 mm in; over it, proud: the top cover from the handle back to the butt above
    # the seam at H 119 (K1: the line along the receiver, L 200-606), the handguard's upper band (H 108-131.4, with the
    # side rails) and its slotted lower band (H 58.5-84), leaving the long panel between them sunk (K1, g_front: the
    # bluish recessed panel L 6-188, H 84-108), the magazine housing a raised plate, the butt's end
    core = slab(b, BODY, half=W - 1.8, bevel=3.0, res=2, mat="steel")
    taper(core)
    narrow(core)
    cover = slab(b, [(196.0, 117.0), (196.0, 131.4), (363.5, 131.4), (363.5, 132.0), (606.0, 132.0),
                     (606.0, 117.0)], half=W, bevel=3.5, res=3, mat="steel")
    taper(cover)
    upper = slab(b, [(3.6, 108.0), (3.6, 131.4), (196.0, 131.4), (196.0, 108.0)], half=W, bevel=4.0, res=3,
                 mat="metal")
    # the lower band: a strip along the bottom, and above it (H 69-84) the material between seven slanted grooves cut
    # down to the core (K1 g_front: grooves 5 mm wide every 16 mm from L 52, leaning back 0.6 mm per mm up)
    lower = slab(b, [(3.6, 58.5), (3.6, 69.5), (188.0, 69.5), (188.0, 58.5)], half=W, bevel=3.0, res=2, mat="metal")
    narrow(lower)
    edges = [3.6]
    for i in range(7):
        g0 = 52.0 + 16.0 * i
        edges += [g0, g0 + 5.0]
    edges.append(188.0)
    for La, Lb in zip(edges[0::2], edges[1::2]):
        rib = [(La, 69.0), (La + (84.0 - 69.0) * 0.6 if La > 4.0 else La, 84.0),
               (Lb + (84.0 - 69.0) * 0.6 if Lb < 187.0 else Lb, 84.0), (Lb, 69.0)]
        narrow(slab(b, rib, half=W, bevel=1.2, res=1, mat="metal"))
    # the magazine well (pass 8). Underneath, the receiver's bottom runs straight down and back from the grip (L 374,
    # H 65) to behind the magazine (L 468, H 41) and the magazine goes up into it. A cover plate on each side (K1's
    # side; up to pass 9 on -X only, from M3; the user, 2026-12-05: "This detail should be on the other side as well")
    # (T1: a separate, browner plate with screws): its top edge
    # L 361-474 at H 74-72.5, its front edge sweeping down and back (L 368 / H 69.5, 377 / 62, 386 / 55, 394 / 49) to
    # its bottom at H 35 (L 399-457), its rear down along the magazine's rear edge; inboard it reaches the magazine's
    # side, so below the receiver it is a wall beside the magazine, which shows ahead of the sweep (K1)
    for side in (1, -1):
        xa, xb = side * (W + 0.3), side * (MAG_HALF - 1.0)
        slab(b, [(361.0, 74.0), (474.0, 72.5), (476.0, 66.0), (461.0, 50.0), (457.5, 35.0), (399.0, 35.0),
                 (398.0, 41.0), (394.0, 49.0), (386.0, 55.0), (377.0, 62.0), (368.0, 69.5)], half=abs(xb - xa) / 2.0,
             bevel=1.5, res=2, mat="steel", x0=(xa + xb) / 2.0)
    butt = slab(b, [(606.0, 1.0), (606.0, 132.0), (637.0, 132.3), (637.0, 1.0)], half=W, bevel=3.0, res=2,
                mat="steel")
    taper(butt)
    taper(slab(b, BUTT_PAD, half=W + 0.4, bevel=2.5, res=2, mat="grip"))
    # the top rail on its riser, the handle on it, its rail, the sights (pass 3: low rails as the photos, the riser
    # H 131.4-136.5 the dark band under the teeth on K1)
    slab(b, [(7.0, 130.0), (7.0, 136.5), (363.5, 136.5), (363.5, 130.0)], half=10.0, bevel=1.2, res=1, mat="steel")
    rail_top(b, 7.0, 363.5, 136.5)
    # the handle: two uprights and the top bar, its three oblong windows through (K1 g_mid: H 170-176 at L 222-250,
    # 262-290, 300-322), softer edges
    # (pass 8: wider than the rail it straddles, 27 mm: a guess, the user's front photo shows it about half the
    # handguard's width)
    # `scoped` (user, 2026-12-05: "when you install a scope in Ash 12, the carry handle is removed and the iron sights
    # undeployed"): ASH12_BODY_SC, the body Gunworks' ConditionalModel shows with any optic in the Scope slot (as the
    # HK416's sight states): no handle (it takes the rear sight with it), the top rail bare along its whole length,
    # the front sight folded back as on K1 (the block L 8.6-61.6, top H 158, its dial at L 44.6 / H 151)
    if not scoped:
        slab(b, HANDLE, holes=[[(La, 170.0), (La, 176.0), (Lb, 176.0), (Lb, 170.0)] for La, Lb in
                               ((222.0, 250.0), (262.0, 290.0), (300.0, 322.0))],
             half=13.5, bevel=2.5, res=2, mat="steel")
        for sL, sH in HANDLE_SCREWS:
            disc_x(b, sL, sH, 3.2, -15.0, 15.0, seg=14, mat="metal")
        rail_top(b, 185.0, 298.0, 182.0, width=18.0)
        # the rear sight: its base on the bar's rear part, the elevation screw (a rod on the left of the base), the leaf
        slab(b, REAR_BASE, half=9.0, bevel=0.8, res=1, mat="metal")
        lathe_y(b, 183.0, [(346.0, 0.0), (346.0, 2.4), (300.0, 2.4), (300.0, 0.0)], seg=12, mat="metal", x=-10.5)
        slab(b, REAR_LEAF, half=8.0, bevel=0.8, res=1, mat="metal")
        # the front sight, raised: base, stem, the two ears with the post between
        slab(b, FRONT_BASE, half=10.5, bevel=1.0, res=1, mat="steel")
        disc_x(b, 26.0, 146.0, 4.5, -12.5, 12.5, seg=16, mat="metal")
        slab(b, FRONT_STEM, half=4.5, bevel=0.8, res=1, mat="steel")
        for side in (1, -1):
            slab(b, FRONT_EARS, half=1.6, bevel=0.4, res=1, mat="metal", x0=side * 6.5)
        slab(b, [(10.0, 175.0), (10.0, 179.0), (20.0, 179.0), (20.0, 175.0)], half=8.1, bevel=0.5, res=1,
             mat="metal")
        slab(b, FRONT_POST, half=1.2, bevel=0.3, res=1, mat="metal")
    else:
        slab(b, FRONT_FOLDED, half=10.0, bevel=1.2, res=1, mat="steel")
        disc_x(b, 44.6, 151.0, 6.0, -11.5, 11.5, seg=20, mat="metal")
    # the handguard's rails: the short ones high on each side at the front, the long one underneath
    for side in (1, -1):
        rail_side(b, 6.6, 105.6, 99.4, 120.4, side)
    rail_bottom(b, 10.0, 186.0, 58.5)
    # the handguard's front (the front photo): a round opening 35 mm across with a thin rim, the barrel's threaded end
    # inside it, 3 mm back from the face
    lathe_y(b, BORE, [(4.0, 0.0), (4.0, 18.5), (3.0, 18.5), (3.0, 0.0)], seg=32, mat="metal")
    lathe_y(b, BORE, [(12.0, 0.0), (12.0, 9.5), (6.6, 9.5), (6.6, 0.0)], seg=18, mat="metal")
    # grip, guard, trigger, controls
    slab(b, GRIP, half=15.5, bevel=5.0, res=3, mat="grip")
    outer, inner = band(GUARD_LINE, 3.5)
    b.strip(outer, inner, -5.0, 5.0, mat="metal")
    slab(b, TRIGGER, half=3.0, bevel=0.8, res=2, mat="metal")
    slab(b, MAG_RELEASE, half=4.0, bevel=0.8, res=1, mat="metal")
    for side in (1, -1):
        sx = side * (W + 0.8)
        slab(b, SAFETY, half=1.0, bevel=0.3, res=1, mat="metal", x0=sx)
        disc_x(b, 234.5, 82.8, 3.2, side * W, side * (W + 2.0), seg=14, mat="metal")
        disc_x(b, 507.0, 73.0, 3.8, side * W, side * (W + 2.2), seg=14, mat="metal")
        if side < 0:
            slab(b, SELECTOR, half=1.0, bevel=0.3, res=1, mat="metal", x0=sx)
            slab(b, BUTT_LEVER, half=1.0, bevel=0.3, res=1, mat="metal", x0=sx * 0.93)
            disc_x(b, 609.0, 86.6, 4.0, side * W * 0.93, side * (W * 0.93 + 2.2), seg=14, mat="metal")
        # the knob in its housing
        slab(b, KNOB_HOUSING, half=0.8, bevel=0.3, res=1, mat="metal", x0=side * (W + 0.5))
        disc_x(b, KNOB[0], KNOB[1], KNOB[2], side * W, side * (W + 5.0), seg=28, mat="metal")
        disc_x(b, KNOB[0], KNOB[1], KNOB[2] - 1.5, side * (W + 5.0), side * (W + 6.5), seg=28, mat="metal")
    # the ejection port's plate on the right
    slab(b, PORT, half=0.8, bevel=0.3, res=1, mat="steel", x0=-(W + 0.5))
    # pass 9 (user: "q_left has nearly no details"): the other side (+X) as the museum gun shows it (M1, M3; positions
    # read against the selector's pivot and the pad's holes, about 1.17 px a mm): the cover's lower edge steps down
    # 9 mm from L 423 back to the butt, two slotted pin heads at that step (L 445, 489), the selector's short lever
    # pointing up from its pivot (not K1's side's long one back), two small pins over the magazine (L 467 / H 49,
    # 481 / 59), the butt's big round latch button (L 605, H 87) and a flat latch hanging at the butt's front seam
    # (L 618-629, H 48-76); slots, markings and "П" are painted
    xs = W - 0.9
    slab(b, [(423.0, 107.5), (423.0, 117.5), (606.0, 117.5), (606.0, 107.5)], half=0.9, bevel=0.4, res=1,
         mat="steel", x0=xs)
    for pL, pH in ((445.0, 111.5), (489.0, 111.0)):
        disc_x(b, pL, pH, 3.0, W, W + 1.6, seg=14, mat="metal")
    for pL, pH in ((467.0, 49.0), (481.0, 59.0)):
        disc_x(b, pL, pH, 1.7, W - 1.0, W + 0.8, seg=10, mat="metal")
    slab(b, [(505.0, 73.0), (503.0, 86.0), (507.0, 88.0), (510.0, 74.0)], half=1.0, bevel=0.3, res=1, mat="metal",
         x0=W + 0.8)
    disc_x(b, 605.0, 87.0, 6.5, W * 0.95, W * 0.95 + 2.0, seg=20, mat="metal")
    disc_x(b, 605.0, 87.0, 4.0, W * 0.95 + 2.0, W * 0.95 + 3.2, seg=20, mat="metal")
    slab(b, [(620.0, 48.0), (618.0, 74.0), (622.0, 76.5), (627.0, 75.0), (629.0, 50.0), (625.0, 47.0)], half=1.2,
         bevel=0.4, res=1, mat="metal", x0=W * 0.93 + 1.2)
    return b.to_object("ASH12_BODY_SC" if scoped else "ASH12_BODY")


# ---------------------------------------------------------------------------------------------- the charging handle
# pass 4 (user, 2026-12-05: "What in the world is the fin between the supposed iron sight and carry handle?"): the fin
# is the charging handle, which passes 0-3 had drawn as a front sight blade on the rail's centre. K1 and the user's
# render put it at the front end of the long slot along the receiver's upper right (K1's bright strip, L 164-342 at
# H 117-122), its foot in the slot (H 117), leaning forward as it rises past the cover's top edge to H 157.5, a thin
# plate just inboard of the right side; it runs back along the slot under the carry handle (its bar's underside H 163),
# as a FAMAS's does. Travel: a guess (no source), 120 of the slot's 178 mm.
CH_BLADE = [(163.0, 117.0), (163.0, 124.0), (149.0, 156.0), (144.0, 157.5), (139.6, 156.5), (140.6, 141.4),
            (146.0, 124.0), (146.0, 117.0)]
CH_SLOT = (146.0, 342.0, 116.5, 122.0)
BOLT_TRAVEL = 120.0


def build_bolt():
    b = kit.Builder()
    slab(b, CH_BLADE, half=2.5, bevel=0.7, res=1, mat="metal", x0=-(W - 1.5))
    return b.to_object("ASH12_BOLT")


# ---------------------------------------------------------------------------------------------- the magazines
def build_magazine(rounds):
    """A box bent MAG_BEND along its length (foot forward, floor square to the sides), ribs across its sides square to
    the bend (the 20; the 10 on K1 is plain), a floorplate a little proud. Origin at the front of the feed lips (GoM's
    magazines' way); modelled in the gun's frame round MAG_LIPS."""
    b = kit.Builder()
    La, Ha = MAG_LIPS
    n = MAG_LEN[rounds]
    k = MAG_BEND
    f0 = math.radians(MAG_TILT) - k * MAG_LEN[10] / 2.0

    def M(dl, dh):
        """dl back from the front edge, dh down the front edge from the lips (arc length), in the bent box: gun (L, H).
        The front edge turns at k a mm: at dh its direction down is (-sin f, -cos f), back is (cos f, -sin f)."""
        f = f0 + k * dh
        L = La + (math.cos(f) - math.cos(f0)) / k
        H = Ha - (math.sin(f) - math.sin(f0)) / k
        return L + dl * math.cos(f), H - dl * math.sin(f)

    def Q(pts):
        oy, oz = P(La, Ha)
        out = []
        for L, H in pts:
            y, z = P(L, H)
            out.append((y - oy, z - oz))
        return out

    def run(dl, a, z, step=12.0):
        """Points down (or up) an edge at dl from dh a to z, close enough together to follow the bend."""
        m = max(1, int(abs(z - a) / step))
        return [M(dl, a + (z - a) * i / m) for i in range(m + 1)]
    body = [M(6.0, 0.0), M(MAG_DEPTH - 6.0, 0.0)] + run(MAG_DEPTH, 10.0, n - 6.0) + run(0.0, n - 6.0, 8.0)
    kit.slab(b, Q(body), (), MAG_HALF, 2.0, 1, "poly", 0.0)
    floor = [M(-1.5, n - 8.0), M(MAG_DEPTH + 1.5, n - 8.0), M(MAG_DEPTH + 1.5, n), M(-1.5, n)]
    kit.slab(b, Q(floor), (), MAG_HALF + 1.0, 1.2, 1, "poly", 0.0)
    lips = [M(12.0, -3.0), M(MAG_DEPTH - 14.0, -3.0), M(MAG_DEPTH - 14.0, 2.0), M(12.0, 2.0)]
    kit.slab(b, Q(lips), (), MAG_HALF - 5.0, 0.5, 0, "metal", 0.0)
    # the ribs: proud bars across each side, every 38 mm below the well (M1, the rounds photo: five on the 20), each
    # square to the bend there, so they fan as on the photos
    dh = 58.0
    while rounds == 20 and dh < n - 14.0:
        rib = [M(8.0, dh), M(MAG_DEPTH - 10.0, dh), M(MAG_DEPTH - 12.0, dh + 3.0), M(8.0, dh + 3.0)]
        for side in (1, -1):
            kit.slab(b, Q(rib), (), 0.9, 0.4, 0, "poly", side * MAG_HALF)
        dh += 38.0
    return b.to_object("127x55Magazine%d_ASH12" % rounds)


# ---------------------------------------------------------------------------------------------- muzzle parts
# each in its own frame: origin on the bore at the handguard's front face (the gun's `canon`), +Y forward, mm.
# The face is at L 3.6 (BODY), not 0: up to pass 9 `canon` sat at L 0 and every part floated 3.6 mm ahead of the
# gun (user, 2026-12-05: "spaces in between the muzzle and the device").
# Real parts (user, 2026-12-05: "Base the real parts on reality"), measured on the parts layout's large copy
# (references/ash12/search/аш_12_дульный_тормоз/20.jpg = P1L, 1097 x 748, the same shot as P1: the gun, both cans, the
# brake, a loose 20-round magazine and three rounds on a white table) at 1.114 px a mm (the gun 752 px butt to the
# handguard's face against 675 mm; a round reads 72.4 mm against 73). Each part has a neck that slides into the
# handguard's 35 mm opening over the barrel:
# - the compact can: a neck 97 mm (r 15, its rear 34 mm a collar behind a groove) all inside the gun when fitted
#   (P1L's fitted can and K1 show only the body), a 9 mm shoulder, the body 170 x 63 / 60: a 27 mm ring at each end
#   a touch wider than the 113 mm plain middle, the front edge rounded; 263 mm overall;
# - the long can: a neck 82 mm inside (its rear 33 mm a crowned collar r 16, six notches, then r 13.5), the body
#   392 x 88 (M1 shows its rear flush with the face), a 11 mm rear flange, a 15 mm front ring a little slimmer with a
#   rounded edge; 474 overall;
# - the brake: 135 mm, a rear collar 31 mm (r 17), the neck 56 mm (r 15.7 to 16), the head 49 mm (r 17, a step up) with two
#   windows through it side to side (20 and 14 mm long, 17 tall, a 5 mm wall behind them, 5 mm bar between, 5 mm ring in front, light shows
#   through them on P1L); fitted (G1) about 30 mm of neck shows before the head, so 56 mm sits inside. Which way the
#   windows face when fitted is a guess (sideways, as brakes vent; G1's angle does not settle it).
# The fronts' bores and the brake's chamber are drawn hollow; nothing else inside.
FACE = 3.6


def lathe_fwd(b, profile, seg=28, mat="steel"):
    b.lathe("y", (0.0, 0.0, 0.0), profile, seg=seg, mat=mat)


def cut(ob, cutters):
    """Boolean difference of each Builder-made cutter from `ob`, applied (both are in the same scaled FBX space)."""
    for c in cutters:
        mod = ob.modifiers.new("cut", 'BOOLEAN')
        mod.operation, mod.solver, mod.object = 'DIFFERENCE', 'EXACT', c
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(c)
    return ob


def cutter(name, boxes):
    c = kit.Builder()
    for x0, x1, y0, y1, z0, z1, xf in boxes:
        c.box(x0, x1, y0, y1, z0, z1, mat="steel", xf=xf)
    return c.to_object(name)


def build_brake():
    b = kit.Builder()
    lathe_fwd(b, [(-56.0, 0.0), (-56.0, 16.0), (-55.0, 17.0), (-25.5, 17.0), (-25.0, 15.7), (30.0, 16.0),
                  (31.0, 17.0), (79.0, 17.0), (80.0, 16.0), (80.0, 7.0), (76.0, 7.0), (76.0, 12.0), (35.0, 12.0), (35.0, 0.0)],
              seg=32)
    ob = b.to_object("ASH12_Muzzle_Brake")
    return cut(ob, [cutter("win", [(-20.0, 20.0, 36.0, 56.0, -8.5, 8.5, None),
                                    (-20.0, 20.0, 61.0, 75.0, -8.5, 8.5, None)])])


def build_mount():
    """The 12.7x55mm family's mount device (user, 2026-12-05: the cans and the brake need one, GoM's rule): the
    barrel's threaded collar seen in the handguard's opening, 31 mm deep, its front 0.8 mm out of the face; each part's
    neck covers it."""
    b = kit.Builder()
    lathe_fwd(b, [(-31.0, 0.0), (-31.0, 15.6), (0.0, 15.6), (0.8, 15.0), (0.8, 8.0), (-3.0, 7.0), (-3.0, 0.0)], seg=28)
    return b.to_object("ASH12_Muzzle_Mount_Device")


def build_can(long):
    b = kit.Builder()
    if long:
        prof = [(-82.0, 0.0), (-82.0, 16.0), (-49.0, 16.0), (-49.0, 13.5), (-1.0, 13.5), (-1.0, 40.0), (0.0, 42.0),
                (10.0, 42.0), (11.0, 44.0), (376.0, 44.0), (377.0, 42.5), (389.0, 42.5), (392.0, 39.0), (392.0, 8.0),
                (387.0, 7.0), (387.0, 0.0)]
        lathe_fwd(b, prof, seg=36)
        ob = b.to_object("ASH12_Suppressor_Long")
        notches = [(-2.2, 2.2, -83.0, -78.0, 11.0, 20.0, Matrix.Rotation(math.radians(60.0 * i + 30.0), 4, 'Y'))
                   for i in range(6)]
        return cut(ob, [cutter("crown", notches)])
    prof = [(-97.0, 0.0), (-97.0, 15.2), (-64.0, 15.2), (-63.0, 14.2), (-62.0, 15.0), (-9.0, 15.0), (-4.0, 22.0),
            (0.0, 31.5), (27.0, 31.5), (28.0, 30.0), (141.0, 30.0), (142.0, 31.5), (167.0, 31.5), (170.0, 28.0),
            (170.0, 8.0), (165.0, 7.0), (165.0, 0.0)]
    lathe_fwd(b, prof, seg=36)
    return b.to_object("ASH12_Suppressor")


# ---------------------------------------------------------------------------------------------- painting
# pass 3: a step lighter (black reads as a silhouette, the AN-94's lesson); "metal" is the handguard's bands and the
# rails, the blued steel of the photos a touch blue
BASE = {"steel": (74, 75, 79), "metal": (70, 74, 84), "poly": (64, 64, 66), "dark": (22, 22, 24),
        "grip": (60, 60, 61), "bright": (160, 162, 166)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.86 + 0.3 * np.clip(n[..., 2], -1, 1))[..., None]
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
    steel = (mat == MATS.index("steel")) | (mat == MATS.index("metal"))
    grip = mat == MATS.index("grip")
    if kind == "body":
        # the handguard's side: the long recessed panel (L 6-200, H 84-108) a shade darker, its seam lines
        panel = steel & side & (L > 6.0) & (L < 188.0) & (H > 84.0) & (H < 108.0)
        col[panel] = np.array([64.0, 72.0, 96.0])                     # K1's bluish panel
        col[steel & side & (L > 6.0) & (L < 188.0) & ((np.abs(H - 84.0) < 0.7) | (np.abs(H - 108.0) < 0.7))] = 18
        # the diagonal slots below it (L 54-162, H 69-86): seven slanted cuts
        u = L - (H - 69.0) * 0.6
        slots = steel & side & (H > 69.0) & (H < 86.0) & (L > 50.0) & (L < 166.0) & (np.mod(u - 52.0, 16.0) < 5.0)
        col[slots] = 14
        # the receiver's seams: the cover's end at L 606, the line along the side (H 117-122) with its bright strip
        col[steel & side & (np.abs(L - 606.0) < 0.6) & (H > 60.0)] = 16
        # the charging handle's slot along the right (its rear stretch shows the bright bolt inside on K1)
        sa, sb, sh0, sh1 = CH_SLOT
        col[steel & right & (H > sh0) & (H < sh1) & (L > sa) & (L < sb)] = 14
        col[steel & right & (H > sh0 + 1.0) & (H < sh1 - 1.0) & (L > 318.0) & (L < sb - 1.0)] = 185
        # the ejection port's dark window and its latch on the right
        col[steel & right & (L > 393.0) & (L < 438.0) & (H > 97.0) & (H < 112.0)] = 12
        col[steel & right & (np.hypot(L - 415.5, H - 104.5) < 2.5)] = 120
        # the butt's slot (L 622-640, H 7-103) and the pad's five holes
        col[side & (L > 622.0) & (L < 637.0) & (H > 7.0) & (H < 103.0)] = 14
        for hL, hH in PAD_HOLES:
            col[grip & side & (np.hypot(L - hL, H - hH) < 3.6)] = 8
        # the knob's face ring and its housing's edge, the safety's and the selector's white marks
        rr = np.hypot(L - KNOB[0], H - KNOB[1])
        col[steel & side & (np.abs(rr - 6.0) < 0.8) & (np.abs(p[..., 0]) > W + 5.0)] = 20
        col[steel & side & (np.abs(L - 228.0) < 1.5) & (np.abs(H - 79.0) < 2.0)] = 205       # "П"
        col[steel & side & (np.abs(L - 225.0) < 1.0) & (np.abs(H - 86.5) < 1.0)] = np.array([190.0, 40.0, 36.0])
        col[steel & side & (L > 515.0) & (L < 524.0) & (np.abs(H - 80.0) < 1.3)] = 205        # "ОД"
        col[steel & side & (L > 515.0) & (L < 524.0) & (np.abs(H - 66.5) < 1.3)] = 205        # "АВ"
        # pass 9: the three oblong slots along the handguard's upper band, both sides (K1 / M1: L 112-131, 142-160,
        # 170-188, 4 mm tall, just over the band's bevelled bottom edge); on +X (M1) the serial stamped on the cover (L 289-340 just over the seam), the
        # "П" of the selector's plate (L 560, H 57) and the plate's outline
        for sa_, sb_ in ((112.0, 131.0), (142.0, 160.0), (170.0, 188.0)):
            col[steel & side & (L > sa_) & (L < sb_) & (H > 112.5) & (H < 116.5)] = 10
        leftside = n[..., 0] > 0.6
        ser = steel & leftside & (L > 289.0) & (L < 340.0) & (H > 119.5) & (H < 122.5) & (np.mod(L, 4.2) < 2.6)
        col[ser] = 120
        col[steel & leftside & (np.abs(L - 560.0) < 1.3) & (np.abs(H - 57.0) < 1.6)] = 205
        plate = ((np.abs(H - 77.0) < 0.5) & (L > 512.0) & (L < 548.0)) | \
                ((np.abs(H - (77.0 - (L - 548.0) * 0.6)) < 0.5) & (L > 548.0) & (L < 562.0))
        col[steel & leftside & plate] = 18
        # the rear sight's aperture, seen through the leaf
        aL, aH, ar = REAR_APERTURE
        col[(np.abs(n[..., 1]) > 0.6) & (L > 348.0) & (L < 364.0) & (np.hypot(p[..., 0], H - aH) < ar)] = 6
        # the opening in the handguard's front (dark inside the rim) and the bore
        face = steel & (n[..., 1] > 0.6) & (L < 8.0)
        rr = np.hypot(p[..., 0], H - BORE)
        col[face & (rr < 16.8) & (rr > 9.8)] = 12
        col[face & (rr < 6.5)] = 6
        # the grip's stippled panel
        gp = grip & side & (H < 55.0) & (H > -15.0) & (L > 265.0) & (L < 310.0)
        st = (np.mod(L / 2.2, 2.0) < 1.0) ^ (np.mod(H / 2.2, 2.0) < 1.0)
        col[gp & st] *= 0.8
    elif kind == "can":
        col[(np.abs(n[..., 1]) > 0.6) & (np.hypot(p[..., 0], p[..., 2]) < 8.5)] = 6
    elif kind == "brake":
        col[(n[..., 1] > 0.6) & (np.hypot(p[..., 0], p[..., 2]) < 8.0)] = 6
    elif kind == "grip":
        pass
    wear = steel & (maps["occ"][..., 2] > 0.06)
    col[wear] += 18.0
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
    out = {"ASH12": {
        "muzzle": {"offset": gp(FACE, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(FACE, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_LIPS), "rotate": ZERO},
        "rail_up": {"offset": gp(245.0, 182.0 + 4.5), "rotate": ZERO},
        "scope": {"offset": gp(240.0, 182.0 + 4.5), "rotate": ZERO},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        # GoM's foregrips on the bottom rail (its mounting face H 58.5, teeth to H 52.5): 5 mm over the teeth's
        # bottom as the SCARs' and HK416's points, under the handguard's front half (the photos' grip at about L 70)
        "foregrip": {"offset": gp(70.0, 57.5), "rotate": ZERO},
        # GoM's lights (left, +X) and lasers (right) on the handguard's short side rails (rail_side: L 6.6-105.6,
        # H 99.4-120.4, crossbar faces at W + 5.0), mid-rail; 0.0007 / 0.0018 out and the laser 0.0008 down from
        # the crossbar face, as the HK417's
        "light_left": {"offset": [round((W + 5.0) * K + 0.0007, 4), gp(56.0, 0)[1], gp(0, 109.9)[2]],
                       "rotate": ZERO},
        "laser_right": {"offset": [round(-(W + 5.0) * K - 0.0018, 4), gp(56.0, 0)[1],
                                   round(gp(0, 109.9)[2] - 0.0008, 4)], "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }}
    # the scoped body: every point the same but the optics, which go on the receiver's bare top rail (its teeth top
    # H 140; scope point 4.5 over the mounting face as on the handle), centred where the handle's rail was
    out["ASH12_SC"] = dict(out["ASH12"])
    out["ASH12_SC"]["rail_up"] = {"offset": gp(270.0, 136.5 + 4.5), "rotate": ZERO}
    out["ASH12_SC"]["scope"] = {"offset": gp(265.0, 136.5 + 4.5), "rotate": ZERO}
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "our 127x55Magazine10_ASH12 / 20, origin at the feed lips' front, the tilt modelled in",
        "canon": "the handguard's front face (L 3.6) on the bore: the brake and both cans are modelled about it, each with a plug into the opening",
        "foregrip": "none: the vertical grip on the photos is a rail accessory, not the gun's (user, 2026-12-05); the "
                    "bottom rail takes GoM's foregrips at `foregrip`",
        "rail_up": "the carrying handle's rail (mounting face)",
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K, "half_width_mm": W}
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
    body = build_body()
    body_sc = build_body(scoped=True)
    bolt = build_bolt()
    mags = [build_magazine(10), build_magazine(20)]
    parts = [build_brake(), build_can(False), build_can(True), build_mount()]
    weighted_normals([body, body_sc, bolt] + mags + parts)
    kit.unwrap([body, bolt], 0.003)
    kit.unwrap([body_sc], 0.003)
    kit.unwrap(mags + parts, 0.006)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture([body, bolt], ["body", "bolt"], 512, os.path.join(TEX_DIR, "ASH12.png"))
    texture([body_sc], ["body"], 512, os.path.join(TEX_DIR, "ASH12_SC.png"))
    texture(mags + parts, ["mag", "mag", "brake", "can", "can", "can"], 256, os.path.join(TEX_DIR, "ASH12_parts.png"))
    allo = [body, body_sc, bolt] + mags + parts
    bounds = {o.name: kit.bounds_of(o) for o in allo}
    out = points(bounds)
    # the off hand's point on each magazine for the bullpup (FAMAS) reload: GoM's FAMAS 25's own, its offset moved by
    # the two meshes' centres (build_9a91.py's way, there on GoM's AS VAL 20)
    gom_mag = kit.import_mesh(os.path.join(kit.GOM, "models_X/weapons/magazines/assault_rifles.fbx"),
                              "556x45Magazine25_STANAG")
    out["_mag_prop2"] = {m.name: kit.bip01_prop2(m, gom_mag, ([0.0200, 0.0538, -0.0146], [-94.96, 23.43, -89.82]))
                         for m in mags}
    with open(POINTS_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")
    kit.export([body, body_sc, bolt], FBX_GUN)
    kit.export(mags, FBX_MAGS)
    kit.export(parts, FBX_PARTS)
    for name, bd in bounds.items():
        print("%-28s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
