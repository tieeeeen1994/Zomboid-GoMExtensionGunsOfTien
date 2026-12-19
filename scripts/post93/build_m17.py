"""SIG Sauer M17 and M18 (the US services' Modular Handgun System) for GoM Extension: Guns of Tien - Post-93
(Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_m17.py -- [--size 1024]

Writes (P = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    P/models_X/weapons/firearms/GunsOfTienPost93_M17.fbx            M17_BODY, M17_SLIDE
    P/models_X/weapons/firearms/GunsOfTienPost93_M18.fbx            M18_BODY, M18_SLIDE
    P/models_X/weapons/magazines/GunsOfTienPost93_M17_magazines.fbx 9x19Magazine17_M17, 9x19Magazine21_M17,
                                                                    9x19Magazine23_M17
    P/textures/weapons/GunsOfTienPost93/M17.png, M18.png            512 atlases (frame + slide)
    P/textures/weapons/GunsOfTienPost93/9x19Magazine<n>_M17.png     128 each
    scripts/post93/m17_points.json, m18_points.json

User, 2026-12-19: "Let's do FN2000, M17 and M18"; coyote tan; magazines 17 + 21 + 23 on both; "pls do end to end.
script it if you must. ii will review later." First pass, then remodel passes 2-3 (lofted grip, slide
and beavertail; every profile re-read on the level M18 photo), pass 4 (serrations' lean, slim tang, lever shapes,
the slide's nose facet, lighter tan, painted ledge and thumb groove); not reviewed by the user yet (docs/m17_coverage.md,
TODO.md).

Built as the main mod's build_glock21.py (GoM's pistol way): body + slide nodes, the magazines in the gun's own space,
modelled and baked upright and turned upside down at export, origin 11 mm behind the deepest point of the back strap
under the beavertail at its height, 0.603 of real size.

Pass 1 read the M17 on a turned photo; pass 3 (the block above CUT below) re-read everything on the level M18 photo.

GUESSES, named for the review (remodel pass 3 below re-read the profiles on the level M18 photo):
- half widths (no top view measured): slide 12.8, frame 13.2, grip 15.0;
- the M17's nose depth under its slide (pass 1 photo);
- the 21's and 23's lengths under the grip (22 and 33 mm more than the 17, 5.5 mm a round), the 23's stepped black
  base by eye from SIG's product photo.
"""

import sys as _sys
_sys.dont_write_bytecode = True
import json
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_mp7 as kit  # noqa: E402

MEDIA = kit.MEDIA
TEX_DIR = kit.TEX_DIR
FIRE_DIR = os.path.join(MEDIA, "models_X/weapons/firearms")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M17_magazines.fbx")

K = 0.000603
K_OLD = 0.00072                    # GoM's pistols: the `world` floor point is scaled from them
kit.K = K
MATS = ["polymer", "grip", "metal", "barrel", "dark", "magpoly", "brass", "copper", "base"]
kit.MATS[:] = MATS
BASE = {"polymer": (194, 160, 113), "grip": (194, 160, 113), "metal": (156, 124, 84), "barrel": (30, 30, 32),
        "dark": (26, 26, 27), "magpoly": (34, 34, 36), "brass": (150, 118, 62), "copper": (140, 82, 52),
        "base": (194, 160, 113)}
ZERO = [0.0, 0.0, 0.0]

# Remodel pass 3 (2026-12-19): every profile re-read on 5 mm grids over the LEVEL M18 photo,
# references/m17/search/sig_sauer_m18_pistol_left_side/10.jpg (1800 px, muzzle left, 9.361 px a mm from SIG's 183 mm:
# X0 43, Y0 1457, `--bore 0`; tmp/m17/g18a.png, g18b.png). The M17 photo of pass 1 is turned 1.2 degrees and read the
# slide 3.4 mm high, the dust cover 7 mm short and the grip 3-4.5 mm forward. Both guns share the grip module, so one
# frame, one grip, one tang: the M18 is the M17 with its slide 20.3 mm shorter (183 against 203 mm) and no nose under
# it (its frame's dust cover reaches its muzzle; on the M17 the slide runs on 21.8 mm past the frame). Coordinates:
# the M17's (L back from its muzzle), M18 photo L + 20.3. Read off the M18 and so only GUESSED for the M17: the M17
# nose's depth (13 mm under the slide, from the pass 1 photo).
CUT = 0.0                          # the M18: 20.3, where its slide starts (set by main() per gun)
BORE_H = 126.5
SLIDE_BOTTOM, SLIDE_TOP = 115.3, 136.5
SLIDE_REAR = (181.3, 187.3, 118.0)  # the slide's sloped rear face: top corner, bottom corner, its lowest H
NOSE = (21.8, 102.3)               # the M17's slide nose under the barrel: its rear end, its bottom
SLIDE_TRAVEL = 34.0
DUST_COVER_H = 92.8                # the rail's underside (GoM's pistol lights and lasers hang from it)
ORIGIN = (193.5, 78.0)             # 11 mm behind the back strap's deepest point (L 181.8, H 80)
W_SLIDE, W_FRAME, W_GRIP, W_GUARD = 12.8, 13.2, 15.0, 6.5
W_MAG, W_BASE = 11.0, 14.0
MAG_RAKE = 0.19                    # the front strap's lean (11.2 mm over 59)
MAG_TOP = 112.0
EXTRA = {17: 0.0, 21: 22.0, 23: 33.0}

FRONT_SIGHT = [(4.0, 136.3), (5.5, 140.3), (14.0, 140.3), (15.0, 136.3)]          # from the slide's front
REAR_SIGHT = [(168.3, 136.3), (168.3, 141.0), (169.5, 142.0), (179.8, 142.0), (180.3, 136.3)]
PLATE = (128.0, 168.0, SLIDE_TOP - 0.5, SLIDE_TOP + 0.9)
PORT = (84.3, 110.3, 124.5)
# the frame, its rail's three cross-slots under the dust cover, the guard
FRAME = [(21.8, SLIDE_BOTTOM), (21.8, 100.0), (24.5, 99.5), (25.8, 92.3), (29.8, 92.3), (29.8, 95.2), (35.8, 95.2),
         (35.8, 92.3), (40.8, 92.3), (40.8, 95.2), (45.8, 95.2), (45.8, 92.3), (51.3, 92.3), (51.3, 95.2), (55.3, 95.2),
         (55.3, 92.8), (80.0, 92.8), (139.0, 93.0), (141.0, 100.0), (186.0, 100.0), (188.0, 104.0),
         (188.5, SLIDE_BOTTOM)]
RAIL_LUGS = []
# the guard's top and rear run up into the frame and grip: a band under twice its bevel (3.2 mm) fills the opening
GUARD = [(79.3, 97.0), (79.8, 90.0), (80.3, 80.0), (80.0, 68.0), (81.0, 66.0), (100.0, 65.9), (120.0, 66.0),
         (128.0, 67.5), (132.5, 71.0), (136.0, 80.0), (136.0, 97.0)]
OPENING = [(92.3, 93.0), (130.0, 93.0), (132.3, 88.0), (132.0, 80.0), (130.0, 74.0), (125.0, 71.0), (105.0, 70.4),
           (88.0, 70.6), (85.3, 72.0), (84.6, 75.0), (85.9, 80.0), (86.8, 88.0), (88.5, 91.3)]
TRIGGER = [(113.0, 93.0), (120.0, 93.0), (119.5, 86.0), (117.0, 80.0), (113.0, 74.5), (108.0, 71.0), (107.0, 72.5),
           (111.0, 77.0), (114.0, 83.0), (114.5, 88.0)]
SAFETY = [(157.8, 110.5), (161.3, 114.0), (176.8, 115.0), (177.3, 104.3), (174.3, 103.6), (170.3, 106.0),
          (161.3, 109.0)]
SLIDE_CATCH = (142.3, 153.3, 108.5, 114.5)
TAKEDOWN = [(86.8, 112.0), (88.3, 113.5), (114.8, 113.5), (114.8, 107.0), (101.3, 107.0), (101.3, 105.0),
            (99.8, 102.0), (95.3, 101.5), (91.3, 103.5), (87.3, 109.0)]
MAG_CATCH = [(135.3, 74.0), (139.0, 70.0), (144.0, 71.0), (144.3, 77.0), (139.5, 78.5)]
GRIP_PANEL = [(145.6, 63.5), (151.1, 68.5), (171.5, 73.3), (175.3, 71.5), (181.0, 50.0), (190.0, 19.0), (189.5, 13.5),
              (151.5, 13.5), (147.5, 40.0)]


def P(L, H):
    return ORIGIN[0] - L, H - ORIGIN[1]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="polymer", x0=0.0, fn=None):
    fn = fn or P
    return kit.slab(b, [fn(L, H) for L, H in outline], [[fn(L, H) for L, H in h] for h in holes], half, bevel, res,
                    mat, x0)


def box(b, La, Lb, Ha, Hb, xa, xb, mat="polymer", bevel=0.0):
    ya, yb = sorted((P(La, 0)[0], P(Lb, 0)[0]))
    return b.box(min(xa, xb), max(xa, xb), ya, yb, Ha - ORIGIN[1], Hb - ORIGIN[1], mat=mat, bevel=bevel)


def both(fn):
    for s in (1, -1):
        fn(s)


# ---- remodel pass 1 (2026-12-19; user: "those look horrible"): sections instead of flat slabs. The grip is a skin
# lofted up its height (round-cornered sections between the front and back straps, its width running into the
# frame's at the top, so no ledge), the slide a prism with chamfered top edges and a round-bottomed nose.
GRIP_FRONT = [(6.0, 149.5), (10.6, 148.3), (29.2, 145.3), (47.8, 140.3), (66.0, 138.1), (75.6, 134.3), (85.0, 132.4),
              (101.0, 132.0)]
GRIP_BACK = [(6.0, 200.1), (10.6, 200.1), (19.9, 198.4), (29.2, 195.6), (38.5, 192.8), (47.8, 190.0), (57.0, 187.3),
             (66.4, 184.5), (75.6, 182.1), (80.0, 181.8), (85.0, 182.6), (101.0, 183.5)]   # under the tang above H 82
GRIP_W = [(6.0, 14.5), (12.0, 15.6), (60.0, 15.6), (85.0, 14.4), (101.0, 13.3)]
TANG = [(183.0, 101.0), (185.0, 85.0), (190.0, 91.0), (197.0, 96.5), (201.5, 98.8), (203.0, 100.5), (201.5, 102.6),
        (197.0, 107.0), (186.0, 114.5)]


def at(pts, v):
    if v <= pts[0][0]:
        return pts[0][1]
    for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
        if a0 <= v <= a1:
            return b0 + (b1 - b0) * (v - a0) / (a1 - a0)
    return pts[-1][1]


def build_grip(b):
    import math
    bm, rings = b.bm, []
    hs = sorted({h for pts in (GRIP_FRONT, GRIP_BACK, GRIP_W) for h, _ in pts} | {20.0, 35.0, 50.0, 93.0})
    for H in hs:
        f, r, w = at(GRIP_FRONT, H), at(GRIP_BACK, H), at(GRIP_W, H)
        mid, half, ring = (f + r) / 2.0, (r - f) / 2.0, []
        for k in range(16):
            a = 2.0 * math.pi * (k + 0.5) / 16
            c, s_ = math.cos(a), math.sin(a)
            L = mid + half * math.copysign(abs(c) ** (2.0 / 3.0), c)
            x = w * math.copysign(abs(s_) ** (2.0 / 3.0), s_)
            yy, zz = P(L, H)
            ring.append(bm.verts.new((x, yy, zz)))
        rings.append(ring)
    faces = [cap(bm, rings[0], rings[1]), cap(bm, rings[-1], rings[-2])]
    for ra, rb in zip(rings, rings[1:]):
        for k in range(16):
            k1 = (k + 1) % 16
            faces.append(bm.faces.new((ra[k], ra[k1], rb[k1], rb[k])))
    b._finish([v for r in rings for v in r], faces, "grip", 0.0, None)
    # the beavertail (remodel pass 2: a flat plate read as a fin): lofted back from the frame, its sections rounded
    # and narrowing to the tip, its top and bottom edges read on the measuring photo's grid
    # pass 4: both edges re-read on a 15 px a mm crop of the level M18 photo (tmp/m17/cmp/tang2.jpg): a horn 10 mm
    # deep at its root, 6 in the middle, its tip blunt and 3.4 mm thick (pass 3's top stood 4 mm high at L 194)
    tang_top = [(182.0, 115.3), (188.6, 115.2), (191.0, 110.8), (193.6, 106.7), (198.3, 103.7), (201.6, 102.8),
                (203.1, 102.4), (203.6, 101.6)]
    tang_bot = [(182.0, 78.5), (183.3, 83.7), (184.6, 87.7), (187.6, 91.7), (191.6, 95.0), (195.6, 96.7), (199.6, 97.7),
                (202.3, 98.6), (203.1, 99.0), (203.6, 99.9)]
    tang_w = [(182.0, 12.6), (192.0, 12.0), (199.0, 9.5), (203.1, 7.5), (203.6, 6.5)]       # a blunt tip (pass 3)
    bm, rings = b.bm, []
    for L in (182.0, 184.0, 185.4, 187.3, 188.6, 189.8, 191.0, 192.3, 193.6, 195.6, 197.4, 199.6, 201.6, 202.6, 203.1,
              203.6):
        t, bo, w = at(tang_top, L), at(tang_bot, L), at(tang_w, L)
        mid, half, ring = (t + bo) / 2.0, (t - bo) / 2.0, []
        for k in range(16):
            a = 2.0 * math.pi * (k + 0.5) / 16
            c, s_ = math.cos(a), math.sin(a)
            x = w * math.copysign(abs(c) ** (2.0 / 3.2), c)
            yy, zz = P(L, mid + half * math.copysign(abs(s_) ** (2.0 / 3.2), s_))
            ring.append(bm.verts.new((x, yy, zz)))
        rings.append(ring)
    faces = [cap(bm, rings[0], rings[1]), cap(bm, rings[-1], rings[-2])]
    for ra, rb in zip(rings, rings[1:]):
        for k in range(16):
            k1 = (k + 1) % 16
            faces.append(bm.faces.new((ra[k], ra[k1], rb[k1], rb[k])))
    b._finish([v for r in rings for v in r], faces, "grip", 0.0, None)


def build_body(gun):
    b = kit.Builder()
    slab(b, FRAME, half=W_FRAME, bevel=1.6, res=1)
    for La, Lb in RAIL_LUGS:
        box(b, La, Lb, DUST_COVER_H - 2.0, DUST_COVER_H + 1.0, -W_FRAME + 2.5, W_FRAME - 2.5, bevel=0.4)
    slab(b, GUARD, [OPENING], half=W_GUARD, bevel=1.6, res=1)
    build_grip(b)
    slab(b, TRIGGER, half=3.0, bevel=0.8, mat="dark")
    both(lambda s: slab(b, SAFETY, half=1.4, bevel=0.5, mat="dark", x0=s * (W_FRAME + 1.2)))
    La, Lb, Ha, Hb = SLIDE_CATCH
    both(lambda s: box(b, La, Lb, Ha, Hb, s * (W_FRAME - 0.5), s * (W_FRAME + 1.6), mat="dark", bevel=0.4))
    slab(b, TAKEDOWN, half=1.2, bevel=0.4, mat="dark", x0=W_FRAME + 0.9)
    yy, zz = P(95.0, 108.5)
    b.lathe("x", (0, yy, zz), [(-(W_FRAME + 0.8), 0), (-(W_FRAME + 0.8), 4.0), (-(W_FRAME - 1.0), 4.0),
                               (-(W_FRAME - 1.0), 0)], seg=12, mat="dark")
    both(lambda s: slab(b, MAG_CATCH, half=1.2, bevel=0.5, mat="dark", x0=s * (W_GRIP + 0.2)))
    t = lambda L: P(L, 0)[0]                                                    # noqa: E731
    c = CUT
    b.lathe("y", (0, 0, BORE_H - ORIGIN[1]), [(t(110.0), 0), (t(110.0), 7.0), (t(c + 0.6), 7.0),
                                              (t(c), 6.4), (t(c), 4.6), (t(c + 12.0), 4.6), (t(c + 12.0), 0)],
            seg=16, mat="barrel", phase=0.5)
    return b.to_object(gun + "_BODY")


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
        rings.append([bm.verts.new((x,) + P(L, H)) for x, H in section(L)])
    faces = [cap(bm, rings[0], rings[1]), cap(bm, rings[-1], rings[-2])]
    n = len(rings[0])
    for ra, rb in zip(rings, rings[1:]):
        for k in range(n):
            k1 = (k + 1) % n
            faces.append(bm.faces.new((ra[k], ra[k1], rb[k1], rb[k])))
    b._finish([v for r in rings for v in r], faces, mat, 0.0, None)


def build_slide(gun):
    """Sections along the slide: flat sides, the top edges chamfered, the front's top edge rounded off and the rear face
    sloping down and back (the M18 photo); the M17's round-bottomed nose under its barrel ahead of the frame."""
    b = kit.Builder()
    w, bo, c0 = W_SLIDE, SLIDE_BOTTOM, CUT
    r0, r1, rh = SLIDE_REAR

    def top(L):
        if L < c0 + 1.8:
            return 134.5 + (L - c0 - 0.3) / 1.5 * 2.0
        if L > r0:
            return SLIDE_TOP - (L - r0) / (r1 - r0) * (SLIDE_TOP - rh)
        return SLIDE_TOP

    def section(L):
        t = top(L)
        c = min(5.0, (t - bo) * 0.45)
        w = W_SLIDE - 2.6 * max(0.0, 1.0 - (L - c0) / 9.5)
        return [(-w, bo), (w, bo), (w, t - c), (w - 0.84 * c, t), (-(w - 0.84 * c), t), (-w, t - c)]

    stations = [c0 + 0.3, c0 + 1.0, c0 + 1.8, c0 + 9.5, r0, r0 + 2.0, r0 + 4.0, r1]
    loft(b, stations, section, "metal")
    if c0 == 0.0:
        nb, nl = NOSE[1], NOSE[0]
        nose = [(-w, bo + 1.0), (-w, nb + 6.0), (-(w - 4.0), nb + 1.5), (-(w - 8.0), nb), (w - 8.0, nb),
                (w - 4.0, nb + 1.5), (w, nb + 6.0), (w, bo + 1.0)]
        loft(b, [0.3, 9.5, nl], lambda L: [(x * (1.0 - 0.2 * max(0.0, 1.0 - L / 9.5)), H) for x, H in nose], "metal")
    slab(b, [(c0 + L, H) for L, H in FRONT_SIGHT], half=1.8, bevel=0.4, mat="dark")
    slab(b, REAR_SIGHT, half=8.0, bevel=0.8, mat="dark")
    La, Lb, Ha, Hb = PLATE
    box(b, La, Lb, Ha, Hb, -(W_SLIDE - 2.0), W_SLIDE - 2.0, mat="dark", bevel=0.3)
    return b.to_object(gun + "_SLIDE")


def build_magazine(rounds):
    """In the M17's space (the M18's grip sits the same from its origin)."""
    b = kit.Builder()
    ex = EXTRA[rounds]
    bottom = 9.0 - ex
    f0, r0 = 153.5, 186.5                                   # front and rear at H 9
    lean = lambda L, H: L - MAG_RAKE * (H - 9.0)            # noqa: E731
    body = [(lean(f0, bottom), bottom), (lean(r0, bottom), bottom), (lean(r0, MAG_TOP), MAG_TOP),
            (lean(f0, MAG_TOP), MAG_TOP)]
    slab(b, body, half=W_MAG, bevel=1.4, mat="magpoly")
    mat = "magpoly" if rounds == 23 else "base"
    if rounds == 17:
        plate = [(147.5, 5.0), (149.5, 9.5), (189.5, 9.0), (190.0, 2.0), (187.5, 0.0), (151.0, 0.0), (148.0, 2.0)]
        slab(b, plate, half=W_BASE, bevel=1.6, res=1, mat=mat)
    else:
        # the sleeve under the grip (coyote on the 21, black and stepped on the 23), then the floor plate
        top, low = 8.5, -ex
        sleeve = [(lean(149.0, top), top), (lean(191.0, top), top), (lean(192.0, low + 4.0), low + 4.0),
                  (lean(148.0, low + 4.0), low + 4.0)]
        slab(b, sleeve, half=W_BASE + (0.6 if rounds == 23 else 0.0), bevel=1.8, res=1, mat=mat)
        if rounds == 23:
            step = [(lean(150.5, top + 5.0), top + 5.0), (lean(189.5, top + 5.0), top + 5.0),
                    (lean(190.5, top), top), (lean(149.5, top), top)]
            slab(b, step, half=W_BASE - 1.5, bevel=1.2, res=0, mat=mat)
        plate = [(lean(147.0, low + 4.5), low + 4.5), (lean(193.0, low + 4.5), low + 4.5),
                 (lean(193.5, low + 1.0), low + 1.0), (lean(191.0, low), low), (lean(150.0, low), low),
                 (lean(147.0, low + 1.5), low + 1.5)]
        slab(b, plate, half=W_BASE + 0.6, bevel=1.4, res=1, mat=mat)
    front, rear = lean(f0, MAG_TOP), lean(r0, MAG_TOP)
    fl = [(front + 1.0, MAG_TOP - 0.2), (rear - 1.0, MAG_TOP - 0.2), (rear - 2.0, MAG_TOP + 2.0),
          (front + 6.0, MAG_TOP + 2.0)]
    both(lambda s: slab(b, fl, half=1.2, bevel=0.3, mat="magpoly", x0=s * (W_MAG - 1.2)))
    rL = front + 2.5                                        # the top round: 9x19mm, round nose forward
    L0 = ORIGIN[0]
    b.lathe("y", (0, 0, MAG_TOP + 2.6 - ORIGIN[1]), [(L0 - (rL + 29.7), 0), (L0 - (rL + 29.7), 4.95),
                                                    (L0 - (rL + 10.5), 4.9), (L0 - (rL + 10.5), 4.5)],
            seg=12, mat="brass", phase=0.5)
    b.lathe("y", (0, 0, MAG_TOP + 2.6 - ORIGIN[1]), [(L0 - (rL + 10.5), 4.5), (L0 - (rL + 5.0), 4.2),
                                                    (L0 - (rL + 1.5), 2.6), (L0 - rL, 0.5), (L0 - rL, 0)],
            seg=12, mat="copper", phase=0.5)
    return b.to_object("9x19Magazine%d_M17" % rounds)


# ==================================================================================================
# Painting
# ==================================================================================================

def in_poly(L, H, pts):
    inside = np.zeros(L.shape, bool)
    n = len(pts)
    for i in range(n):
        (l0, h0), (l1, h1) = pts[i], pts[(i + 1) % n]
        cond = ((h0 > H) != (h1 > H))
        with np.errstate(divide="ignore", invalid="ignore"):
            xs = l0 + (H - h0) * (l1 - l0) / (h1 - h0)
        inside ^= cond & (L < xs)
    return inside


def pin(col, L, H, sel, cL, cH, r=1.8):
    d = np.hypot(L - cL, H - cH)
    col[sel & (d < r) & (d > r - 0.6)] *= 0.5
    col[sel & (d <= r - 0.6)] *= 0.75


def common(maps, col, mat):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    is_metal = np.isin(mat, [MATS.index(m) for m in ("metal", "barrel", "brass", "copper")])
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.93 + 0.14 * mott)[..., None]
    streak = kit.vnoise(p * np.array([1.0, 0.08, 1.0]), 0.8, 3)
    col[is_metal] *= (0.93 + 0.14 * streak[is_metal])[..., None]
    col *= (0.97 + 0.08 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    convex = e * np.clip((ao_s - 0.55) / 0.4, 0, 1)
    wear = 26.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5))
    col += (convex * wear)[..., None] * np.array([1.0, 0.97, 0.9])
    col *= (1.0 - 0.3 * e * (1 - np.clip((ao_s - 0.4) / 0.4, 0, 1)))[..., None]
    return col


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x, yy, zz = p[..., 0], p[..., 1], p[..., 2]
    L, H = ORIGIN[0] - yy, zz + ORIGIN[1]
    Lg = L - CUT
    side = np.abs(n[..., 0]) > 0.7
    if kind == "slide":
        sl = (mat == MATS.index("metal")) & side
        # rear and front cocking serrations (slanted), the ejection port with the barrel's hood, the port's rim
        u = L + (H - SLIDE_BOTTOM) * 0.71                    # pass 4: along a groove (top toward the muzzle)
        for u0, top_h in ((150.8, 131.5), (CUT + 22.0, 128.0)):          # rear set, front set: 6 grooves, 5.3 mm apart
            band = sl & (u > u0) & (u < u0 + 6 * 5.3 - 2.0) & (H > SLIDE_BOTTOM + 0.6) & (H < top_h)
            ph = np.mod(u - u0, 5.3)
            col[band & (ph < 3.3)] *= 0.78
            col[band & (ph < 0.9)] *= 0.72
            col[band & (ph >= 3.3) & (ph < 4.1)] *= 1.08
        port = (mat == MATS.index("metal")) & (L > PORT[0]) & (L < PORT[1]) & ((H > PORT[2]) | (n[..., 2] > 0.7))
        port &= (n[..., 0] < -0.7) | ((n[..., 2] > 0.7) & (x < 8.5))                   # right side and the top
        col[port] = BASE["barrel"]
        col[port & (np.abs(L - PORT[0]) < 0.8)] = 14
        col[sl & (np.abs(H - 121.5) < 0.5) & (L > 26.0) & (L < 184.0)] *= 0.8
        # the muzzle face: the barrel's hole
        face = (mat == MATS.index("metal")) & (n[..., 1] > 0.7) & (Lg < 2.0)
        col[face & (np.hypot(x, H - BORE_H) < 7.4)] = 10
        col[face & (np.hypot(x, H - 108.5) < 3.3)] = 10      # the recoil spring guide's hole in the M17's nose
        back = (mat == MATS.index("metal")) & (n[..., 1] < -0.5) & (L > 178.0)
        col[back & (np.abs(x) < 6.5) & (H > 118.5) & (H < 133.5)] = BASE["barrel"]     # the slide's back plate
    elif kind == "gun":
        poly = (mat == MATS.index("polymer")) & side
        grip = (mat == MATS.index("grip")) & side
        # the grip's stippled panel, the stipple down the back strap, the serial plate, pins
        st = kit.vnoise(p, 0.9, 7) > 0.52
        panel = grip & in_poly(L, H, GRIP_PANEL)
        col[panel & st] *= 0.9
        col[panel & ~st] *= 1.03
        col[grip & in_poly(L, H, GRIP_PANEL) & ~in_poly(L, H, [(l + (0.8 if l < 170 else -0.8), h + (1 if h < 40 else -1))
                                                                 for l, h in GRIP_PANEL]) & False] *= 0.7
        back = (mat == MATS.index("grip")) & (L > 186.0 - (H - 60.0) * -0.2) & (H < 70.0) & (H > 14.0)
        col[back & st] *= 0.82
        col[poly & (n[..., 0] < -0.7) & kit.rounded_rect(L, H, 139.0, 154.0, 106.5, 112.0, 0.8)] = (120, 118, 112)
        col[poly & kit.rounded_rect(L, H, 60.0, 78.0, 104.0, 106.0, 0.8)] *= 0.85
        for cL, cH in ((125.0, 104.0), (160.0, 96.0)):
            pin(col, L, H, poly | grip, cL, cH)
        dk = mat == MATS.index("dark")
        col[dk] = (60, 61, 65)                                # pass 4: the levers are dark grey in every photo
        ribs = np.mod(H, 2.0) < 0.8
        col[dk & side & ribs & (H > 106.0) & (((L > 101.5) & (L < 114.5)) | ((L > 142.5) & (L < 153.0))
                                              | ((L > 160.0) & (L < 176.0)))] *= 0.6
        col[dk & side & (H < 80.0) & (np.mod(L + H, 2.2) < 0.9)] *= 0.65           # the magazine catch
        nose = (mat == MATS.index("polymer")) & (n[..., 1] > 0.7) & (L < 23.5) & (CUT > 0)   # the M18's front: the
        rr = np.hypot(x, H - 108.5)                                                       # slide's end in the frame
        col[nose & (rr < 5.6)] = BASE["metal"]
        col[nose & (rr < 3.3)] = 10
        tr = dk & (L > 104.0) & (L < 122.0) & (H < 99.0)
        col[tr] = (44, 44, 46)
        col[poly & (H > 100.3) & (H < 104.6) & (L > 25.5) & (L < 74.5 - (104.6 - H))] *= 0.8    # the dust cover's ledge
        col[poly & (np.abs(H - 105.0) < 0.5) & (L > 23.0) & (L < 82.0)] *= 1.1
        gc = [(133.0, 82.5), (145.0, 80.0), (156.0, 79.6), (166.0, 80.8), (174.0, 84.0), (180.0, 88.5), (184.5, 92.5)]
        hc = np.interp(L, [a for a, _ in gc], [c for _, c in gc])                   # the thumb groove's lower edge
        sw = (poly | grip | ((mat == MATS.index("grip")) & side)) & (L > 133.0) & (L < 184.5)
        col[sw & (np.abs(H - hc) < 0.9)] *= 1.1
        col[sw & (H > hc + 0.9) & (H < hc + 7.0)] *= 0.93
        col[(mat == MATS.index("polymer")) & (n[..., 1] > 0.6) & (L < 84.0) & (H > 70.0) & (H < 90.0)
            & (np.mod(H, 2.4) < 1.0)] *= 0.7                                         # the guard's front serrations
    else:                                                    # a magazine: witness holes up the back, the ribs
        body = (mat == MATS.index("magpoly")) & side & (H > 12.0)
        u = L - MAG_RAKE * (H - 9.0)                          # across the magazine at H 9's frame
        col[body & (np.abs(u - 162.0) < 0.6)] *= 1.5
        col[body & (np.abs(u - 174.0) < 0.6)] *= 0.7
        for k in (5, 10, 15):
            hole = body & (np.hypot(u - 180.5, H - (MAG_TOP - 6.0 - k * 5.5)) < 1.4)
            col[hole] = (120, 94, 50)
        bs = (mat == MATS.index("base")) & side
        col[bs & kit.rounded_rect(L - MAG_RAKE * (H - 9.0) + 0.0, H, 160.0, 180.0, -18.0, 4.0, 1.5)
            & (kit.vnoise(p, 0.9, 7) > 0.5)] *= 0.8
    return np.clip(common(maps, col, mat), 0, 255)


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


# ==================================================================================================
# Attachment points (GoM's pistol set, at the Glock 21's relations)
# ==================================================================================================

def g(L, H, x=0.0):
    y, z = P(L, H)
    return [round(x * K, 4), round(y * K, 4), round(z * K, 4)]


def points(gun, bounds):
    pts = {
        "muzzle": {"offset": g(CUT, BORE_H), "rotate": [-90.0, 0.0, -180.0]},
        "rail_up": {"offset": g(62.0, SLIDE_TOP - 11.4), "rotate": ZERO},
        "scope": {"offset": g(75.0, SLIDE_TOP + 12.6), "rotate": ZERO},
        "underbarrel": {"offset": g(38.0, DUST_COVER_H), "rotate": ZERO},
        "canon": {"offset": g(CUT, BORE_H), "rotate": ZERO},
        "slide_fired": {"offset": [0.0, round(-SLIDE_TRAVEL * K, 4), 0.0], "rotate": ZERO},
    }
    pts = {k: kit.turned(v) for k, v in pts.items()}
    pts["world"] = {"offset": [round(-0.009 * K / K_OLD, 4), round(0.062 * K / K_OLD, 4), 0.0], "rotate": ZERO}
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle; modelled upside down as GoM's pistols are: +Z the "
                 "gun's BOTTOM, +X its RIGHT; origin = the web of the grip under the beavertail",
        "magazine": "no magazine point: 9x19Magazine17/21/23_M17 are modelled in the gun's space",
        "underbarrel": "GoM's underbarrel lights and lasers on the dust cover's rail",
        "canon": "the barrel's crown: GoM's 9mm pistol mount device and suppressors, as on its Glock 17",
        "slide_fired": "%s_SLIDE back %.0f mm real" % (gun, SLIDE_TRAVEL),
    }
    pts["_extras"] = {"handgun_hold": True, "photo_origin_mm": [ORIGIN[0] - CUT, ORIGIN[1]], "k": K,
                      "length_mm": 203.0 - CUT, "centre_h": 75.0,
                      "magazines": ["9x19Magazine%d_M17" % r for r in (17, 21, 23)]}
    pts["_bounds"] = bounds
    return pts


def main():
    global CUT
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
    turn = Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0))              # upside down, as GoM's pistols

    CUT = 0.0
    mags = [build_magazine(r) for r in (17, 21, 23)]
    for m in mags:
        kit.unwrap([m], 0.012)
        texture([m], [[m]], ["mag"], 128, os.path.join(TEX_DIR, m.name + ".png"))
        m.data.transform(turn)
    mag_bounds = {m.name: kit.bounds_of(m) for m in mags}
    gom = kit.gom_glock17_magazine()                            # the off hand's point, from GoM's Glock 17 magazine
    prop2 = kit.bip01_prop2(mags[0], gom)                       # all three (the longer ones share the 17's top)
    bpy.data.objects.remove(gom)
    kit.export(mags, FBX_MAGS)

    for gun, cut in (("M17", 0.0), ("M18", 20.3)):
        CUT = cut
        body, slide = build_body(gun), build_slide(gun)
        kit.unwrap([body, slide], 0.006)
        texture([body, slide], [[body, slide], [body, slide]], ["gun", "slide"], 512,     # as the PPK: 256 lost the serrations
                os.path.join(TEX_DIR, gun + ".png"))
        for o in (body, slide):
            o.data.transform(turn)
        bounds = {o.name: kit.bounds_of(o) for o in (body, slide)}
        bounds.update(mag_bounds)
        pts = points(gun, bounds)
        pts["_extras"]["prop2"] = prop2
        with open(os.path.join(HERE, gun.lower() + "_points.json"), "w") as fh:
            json.dump(pts, fh, indent=2)
            fh.write("\n")
        kit.export([body, slide], os.path.join(FIRE_DIR, "GunsOfTienPost93_%s.fbx" % gun))
        for name, bd in bounds.items():
            print("%s %-22s tris %5d  min %s  max %s" % (gun, name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
