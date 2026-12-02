"""Makarov PM pistol model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_makarov.py -- [--size 1024] [--samples 48] [--debug DIR]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_MAKAROV.fbx            MAKAROV_BODY, MAKAROV_SLIDE
    M/models_X/weapons/magazines/GunsOfTien_MAKAROV_magazines.fbx 9x18Magazine8_MAKAROV
    M/textures/weapons/GunsOfTien/MAKAROV.png                      512 atlas (frame, grip, slide)
    M/textures/weapons/GunsOfTien/9x18Magazine8_MAKAROV.png        128
    scripts/makarov_points.json                                  attachment points (game space)

Nikolay Makarov's service pistol in 9x18mm (1951; user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635",
the main mod: East German and Bulgarian surplus filled US gun shops from 1991). A blowback double-action pistol: the
round-topped slide with its slanted serrations and the safety lever on its left, the slide stop on the frame's left,
the one-piece red-brown bakelite grip wrapping the back strap (a star in a ring, a knurled field under a smooth thumb
rest), the round spur hammer, the trigger guard (it hinges down to strip the gun), an eight-round single-stack
magazine with a finger lip and the catch at the heel.

Built as build_tt.py builds the TT-33 (GoM's way for pistols; this file was written from it): body + slide nodes,
the slide drawn through MarzGuns.Slide_Lock / Slide_Fired, the magazine in the gun's own space, modelled and baked
upright and turned upside down at export, origin 11 mm behind the deepest point of the back strap under the tang at
its height, 0.603 of real size (every Guns of Tien gun).

References: references/makarov/ (SOURCES.tsv). Measured on Wikimedia Commons "Pistole Makarov Waffe links in der
WTS-Koblenz.jpg" (the Wehrtechnische Studiensammlung Koblenz's 1966 gun, its left side, 3840 px; the inventory tag
at the heel masked: references/makarov/makarov_left_masked.png), traced (post93/trace_outline.py, threshold 175,
scripts/makarov_reference_outline.json) at the published 161.5 mm (21.9 px a mm). Profiles are in that photo's
(L, H) mm: L back from the muzzle, H up from the magazine's base; read off gridded crops at 12 px a mm, the grip
panel by its colour (bakelite red against blued steel). The shadow under the barrel joins the traced outline, so the
trace is a check only. Widths: 29.4 mm over the grip (published), the slide 22.5, the frame 19.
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_MAKAROV.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_MAKAROV_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "makarov_points.json")
MAG_NAME = "9x18Magazine8_MAKAROV"

K = 0.000603                       # game units per real mm: the M16A2's proportion (every Guns of Tien gun)
K_OLD = 0.00072                    # GoM's pistols: the `world` floor point is scaled from them
kit.K = K
MATS = ["metal", "grip", "barrel", "dark", "magsteel", "brass", "copper"]
kit.MATS[:] = MATS
for ch, rows in {"C": ["111", "100", "100", "100", "111"], "8": ["111", "101", "111", "101", "111"],
                 "9": ["111", "101", "111", "001", "111"], "5": ["111", "100", "111", "001", "111"]}.items():
    kit.FONT.setdefault(ch, rows)

# Origin: 11 mm behind the deepest point of the back strap under the tang (L 144.8, H 79), at its height
L0, H0 = 155.8, 79.0
BORE_H = 107.0                     # the barrel's centre at the muzzle (the slide's face H 96.2 to 118)
SLIDE_TOP, SLIDE_BOTTOM = 118.3, 96.2
SLIDE_TRAVEL = 38.0
W_SLIDE, W_FRAME, W_GRIP, W_GUARD = 11.25, 9.5, 14.7, 4.5
W_MAG, W_BASE = 5.6, 6.8
ROUND_TOP = 7.0                    # the Makarov's slide is round over the top
TOP_FLAT = 4.0
RAKE = 0.136                       # the front strap's lean: mm forward per mm up (L 107 H 10 to L 100.6 H 57)


def P(L, H):
    return L0 - L, H - H0


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="metal", x0=0.0):
    return kit.slab(b, [P(L, H) for L, H in outline], [[P(L, H) for L, H in h] for h in holes], half, bevel, res,
                    mat, x0)


# ==================================================================================================
# Profiles (photo L, H mm)
# ==================================================================================================

SLIDE_PROFILE = [(0.4, 112.0), (0.9, 115.6), (2.0, 117.4), (3.8, 118.3), (139.5, 118.3), (140.6, 117.7),
                 (148.0, 109.6), (155.2, 101.6), (155.6, 99.0), (155.6, 96.4)]


def slide_top(L):
    return float(np.interp(L, [p[0] for p in SLIDE_PROFILE], [p[1] for p in SLIDE_PROFILE]))


def slide_half(L):
    """The front is rounded seen from above, the rear corners too."""
    return float(np.interp(L, [0.4, 1.5, 3.5, 150.0, 155.6], [W_SLIDE - 1.8, W_SLIDE - 0.6, W_SLIDE, W_SLIDE,
                                                             W_SLIDE - 1.4]))


SLIDE_STATIONS = sorted(set([0.4, 0.9, 1.5, 2.0, 2.8, 3.8, 20.0, 50.0, 90.0, 120.0, 139.5, 140.6, 144.0, 148.0,
                             151.5, 155.2, 155.6]))
ARC = 7


def slide_section(L):
    hb, ht, w = SLIDE_BOTTOM, slide_top(L), slide_half(L)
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


FRONT_SIGHT = [(5.0, 118.0), (5.6, 119.6), (6.4, 120.2), (10.6, 120.2), (11.0, 119.6), (11.0, 118.0)]
REAR_SIGHT = [(132.2, 118.0), (132.6, 121.2), (133.2, 121.7), (136.0, 121.7), (136.6, 121.2), (137.0, 118.0)]

# Frame: the dust cover's front, along the slide to the tang, the back strap (under the grip), the butt, the front
# strap, the trigger guard's rear root, the opening's rear wall and roof, the guard's front root
# (Remodelled 2026-12-02, user: "The triggers ... are terrible": the first frame closed the guard's opening with a flat
# roof at H 81 and a square rear wall at L 89.5, the guard sat 3 mm low and the trigger was a thin crescent 4 mm too
# far back; that pass's photo overlay had been laid 17 mm off (render_makarov.py's cameras.json centre). Re-read on
# the photo's 1 mm grid, tmp/review/mak2: the frame's underside slants up to the muzzle, the opening's roof is at
# H 85-86 and its rear wall curves down to the guard's pivot pin, the front strap leans 0.136.)
FRAME = [(25.5, 96.2), (155.6, 96.2), (155.8, 90.0), (155.3, 86.6), (153.5, 84.2), (150.0, 82.2), (146.5, 80.6),
         (145.0, 79.3), (145.6, 75.0), (148.3, 65.0), (152.2, 50.0), (156.9, 30.0), (159.8, 15.0), (160.0, 9.5),
         (159.0, 6.0), (157.0, 4.8), (108.0, 4.8), (107.0, 10.0), (105.2, 20.0), (103.6, 30.0), (102.3, 40.0),
         (101.3, 50.0), (100.5, 56.0), (98.0, 57.6), (95.0, 58.8), (92.5, 60.2), (90.8, 62.0), (91.3, 65.0),
         (91.5, 69.0), (90.6, 74.0), (88.8, 79.0), (86.0, 82.5), (82.0, 84.5), (74.0, 84.8), (66.0, 85.4),
         (57.0, 85.8), (53.0, 85.6), (49.0, 86.3), (45.3, 87.3), (40.0, 88.0), (35.0, 88.8), (30.0, 89.3),
         (28.0, 89.6), (26.0, 90.8), (25.2, 93.0)]
# The trigger guard, a band from its root under the frame round to its pivot pin (it hinges down at its front to
# strip the gun): its outer and inner lines, point for point; both ends run into the frame
GUARD_OUT = [(45.3, 88.5), (45.6, 84.0), (46.0, 80.0), (46.0, 76.0), (46.6, 72.0), (48.2, 67.5), (51.0, 63.5),
             (55.0, 60.5), (60.0, 58.8), (66.0, 57.9), (74.0, 57.3), (82.0, 56.9), (88.0, 56.5), (94.0, 56.3),
             (101.6, 55.2)]
GUARD_IN = [(48.6, 88.5), (48.7, 84.0), (48.6, 80.0), (48.6, 77.0), (49.0, 73.5), (50.4, 69.5), (53.0, 65.6),
            (56.6, 63.0), (61.0, 61.5), (66.5, 60.7), (74.0, 60.1), (82.0, 59.8), (87.5, 60.0), (93.0, 60.6),
            (101.6, 60.6)]
GUARD_FILLET = [(48.3, 88.0), (48.4, 79.0), (49.3, 80.5), (50.8, 83.4), (53.2, 85.3), (56.0, 86.0), (56.0, 88.0)]
GUARD_PIN = (92.3, 62.8, 1.6)
# The trigger: a curved blade, its tip forward, and the tail behind its pivot under the frame
TRIGGER = [(71.0, 88.0), (71.0, 82.0), (70.8, 78.0), (70.0, 75.0), (68.5, 72.5), (66.0, 70.3), (63.0, 68.8),
           (60.0, 68.0), (58.2, 67.7), (57.3, 67.1), (57.5, 66.2), (59.0, 65.8), (62.0, 66.1), (65.0, 67.0),
           (68.0, 68.5), (70.5, 70.5), (72.5, 73.0), (73.8, 76.0), (74.4, 78.5), (75.0, 79.9), (77.0, 79.3),
           (79.5, 79.9), (81.5, 81.5), (82.4, 83.5), (82.0, 85.5), (80.5, 88.0)]
# The one-piece grip (bakelite, wrapping the back strap): the panel's outline off the photo's red-brown pixels,
# smoothed; a smooth rounded thumb rest above, the knurled field below it, the star in a ring
GRIP = [(100.6, 72.0), (99.9, 77.0), (100.5, 81.5), (101.6, 83.4), (104.2, 85.7), (109.0, 87.5), (116.7, 88.5),
        (123.4, 87.9), (129.1, 86.3), (133.5, 84.0), (137.7, 81.6), (140.6, 80.5), (141.0, 77.0), (141.3, 72.0),
        (143.5, 66.0), (148.7, 58.5), (153.2, 48.7), (156.9, 37.0), (158.6, 28.0), (160.3, 21.5), (160.6, 17.0),
        (160.0, 10.0), (158.0, 6.0), (155.0, 4.9), (144.0, 5.0), (124.0, 4.6), (119.5, 4.9), (118.6, 9.0),
        (118.0, 14.2), (116.2, 22.0), (114.5, 30.0), (112.6, 40.0), (110.5, 51.0), (109.2, 57.0), (108.5, 64.0)]
KNURL_TOP = 69.0                   # the knurled field's top: the smooth thumb rest above
EMBLEM = (136.5, 37.5, 7.4, 5.6)   # centre, the ring's outer and inner radius

HAMMER_C, HAMMER_R = (149.2, 109.8), 4.9        # the round knurled spur
# the safety lever on the slide's left: a teardrop, the thumb piece forward
SAFETY = [(121.0, 111.0), (123.0, 113.4), (128.0, 113.6), (136.0, 113.0), (140.0, 111.5), (141.0, 108.5),
          (139.5, 105.5), (136.0, 104.2), (131.0, 104.4), (127.0, 106.0), (122.5, 108.5)]
# the slide stop on the frame's left, its ribbed thumb piece
SLIDE_STOP = [(90.5, 88.6), (103.5, 88.6), (104.0, 90.0), (104.0, 93.8), (103.0, 94.5), (90.5, 94.5), (90.0, 93.5),
              (90.0, 89.5)]
MAG_BUTTON = (151.0, 7.5, 3.0)     # the magazine catch at the heel (the European kind)

# The magazine: single stack, raked as the front strap, 31 mm deep; the base plate with its finger lip
MAG_DEPTH, MAG_TOP, MAG_FOOT = 31.0, 88.0, 3.0


def mag_front(H):
    return 110.2 - RAKE * (H - 4.8)


MAG_BODY = [(mag_front(MAG_FOOT), MAG_FOOT), (mag_front(MAG_FOOT) + MAG_DEPTH, MAG_FOOT),
            (mag_front(MAG_TOP) + MAG_DEPTH, MAG_TOP), (mag_front(MAG_TOP), MAG_TOP)]
MAG_BASE = [(109.6, 4.8), (109.2, 2.6), (110.0, 0.6), (111.9, 0.0), (149.5, 0.2), (151.5, 1.2), (151.6, 4.8)]
ROUND_TIP = mag_front(MAG_TOP) + 0.8


# ==================================================================================================
# Geometry
# ==================================================================================================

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
            bevel=0.7)
    slab(b, GUARD_FILLET, half=W_GUARD, bevel=0.7, res=0)
    pL, pH, pr = GUARD_PIN
    b.lathe("x", (0.0, L0 - pL, pH - H0), [(-W_FRAME - 0.5, 0.0), (-W_FRAME - 0.5, pr - 0.4), (-W_FRAME, pr),
                                           (W_FRAME, pr), (W_FRAME + 0.5, pr - 0.4), (W_FRAME + 0.5, 0.0)],
            seg=10, mat="metal")
    slab(b, GRIP, half=W_GRIP, bevel=3.2, res=2, mat="grip")
    slab(b, TRIGGER, half=3.3, bevel=0.9, res=1)
    cL, cH = HAMMER_C
    hammer = []                                           # the spur's rim is cut into teeth
    for k in range(57):
        a = math.radians(-60.0 + 260.0 * k / 56)
        r = HAMMER_R - (0.5 if k % 2 else 0.0)
        hammer.append((cL + r * math.cos(a), cH + r * math.sin(a)))
    hammer += [(146.0, 100.0), (152.5, 100.0)]
    slab(b, hammer, half=3.0, bevel=0.25)
    slab(b, SLIDE_STOP, half=0.9, bevel=0.35, res=1, x0=W_FRAME + 0.7)
    bL, bH, br = MAG_BUTTON
    b.lathe("y", (0.0, L0 - bL, bH - H0), [(-1.5, 0.0), (-1.5, br), (2.5, br), (2.5, 0.0)], seg=12, mat="metal")
    t = lambda L: L0 - L
    b.lathe("y", (0, 0, BORE_H - H0), [(t(SLIDE_TRAVEL + 20.0), 0), (t(SLIDE_TRAVEL + 20.0), 5.2), (t(0.6), 5.2),
                                       (t(0.2), 4.7), (t(0.2), 3.0), (t(1.4), 2.6), (t(1.4), 0)], seg=18,
            mat="barrel", phase=0.5)
    return b.to_object("MAKAROV_BODY")


def build_slide():
    b = kit.Builder()
    loft(b, [(L, slide_section(L)) for L in SLIDE_STATIONS], "metal")
    slab(b, FRONT_SIGHT, half=1.0, bevel=0.3, res=1)
    slab(b, REAR_SIGHT, half=3.6, bevel=0.5, res=1)
    slab(b, SAFETY, half=0.7, bevel=0.3, res=1, x0=W_SLIDE + 0.5)
    return b.to_object("MAKAROV_SLIDE")


def build_magazine():
    b = kit.Builder()
    slab(b, MAG_BODY, half=W_MAG, bevel=0.9, res=1, mat="magsteel")
    slab(b, MAG_BASE, half=W_BASE, bevel=0.8, res=1, mat="magsteel")
    front, rear = mag_front(MAG_TOP), mag_front(MAG_TOP) + MAG_DEPTH
    lips = [(front + 7.0, MAG_TOP - 0.2), (rear - 1.0, MAG_TOP - 0.2), (rear - 2.0, MAG_TOP + 2.6),
            (front + 12.0, MAG_TOP + 2.6)]
    for s in (1, -1):
        slab(b, lips, half=0.6, bevel=0.2, mat="magsteel", x0=s * (W_MAG - 0.6))
    rL = ROUND_TIP                          # the top round: a straight case, a round-nosed jacketed bullet
    t = lambda L: L0 - L
    b.lathe("y", (0, 0, MAG_TOP + 3.4 - H0), [(t(rL + 25.0), 0), (t(rL + 25.0), 4.95), (t(rL + 24.0), 4.95),
                                              (t(rL + 23.8), 4.4), (t(rL + 23.0), 4.4), (t(rL + 22.8), 4.85),
                                              (t(rL + 7.0), 4.75), (t(rL + 7.0), 4.6), (t(rL + 3.6), 4.0),
                                              (t(rL + 1.4), 2.6), (t(rL), 0)], seg=12, mat="brass", phase=0.5)
    return b.to_object(MAG_NAME)


BASE = {  # sRGB, off the measuring photo: the blue-black finish worn grey on the edges, red-brown bakelite
    "metal": (44, 46, 52), "grip": (92, 36, 30), "barrel": (58, 58, 62), "dark": (18, 18, 20),
    "magsteel": (50, 52, 58), "brass": (156, 122, 64), "copper": (150, 100, 70),
}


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


def star(L, H, cL, cH, ro, ri, turn=0.0):
    """A five-pointed star, one point up (turned `turn` degrees)."""
    pts = []
    for k in range(10):
        a = math.radians(90.0 + turn + 36.0 * k)
        r = ro if k % 2 == 0 else ri
        pts.append((cL + r * math.cos(a), cH + r * math.sin(a)))
    return in_poly(L, H, pts)


SERR = dict(first=93.0, pitch=2.5, count=11, top=113.2, bottom=102.8, slant=6.0)   # slanted cuts, tops forward


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    left, right = n[..., 0] > 0.6, n[..., 0] < -0.6      # upright game space: +X the gun's left
    fwd = n[..., 1] > 0.5
    metal = mat == MATS.index("metal")
    if kind == "gun":
        grip = mat == MATS.index("grip")
        gs = grip & side & (np.abs(x) > W_GRIP - 1.6)
        eL, eH, ro, ri = EMBLEM
        d = np.hypot(L - eL, H - eH)
        # the knurled field: a diamond knurl inside a smooth border, under the thumb rest
        inner = gs & (H < KNURL_TOP) & (H > 9.0) & (d > ro + 0.6)
        inner &= (L > 119.5 - 0.13 * (H - 9.0)) & (L < 157.0 - 0.32 * np.clip(H - 20.0, 0, None))
        dk = (np.mod(L + H, 1.6) < 0.45) | (np.mod(L - H, 1.6) < 0.45)
        col[inner & dk] *= 0.55
        col[inner & ~dk] += 10
        col[gs & (H >= KNURL_TOP) & (H < KNURL_TOP + 1.0) & (L > 112.0) & (L < 143.0)] *= 0.6   # the rest's rim
        ring = gs & (d <= ro) & (d > ri)
        col[ring] += 26
        col[gs & (np.abs(d - ro) < 0.45)] *= 0.4
        ground = gs & (d <= ri)
        col[ground] *= 0.85
        st = ground & star(L, H, eL, eH, 4.8, 1.9)
        col[st] = np.array(BASE["grip"]) + 40
        col[st & ~star(L, H, eL, eH, 4.2, 1.5)] *= 0.5
        frame = metal & side & (np.abs(x) > W_FRAME - 0.6) & (np.abs(x) < W_FRAME + 0.25)
        col[frame & left & kit.text_mask(L, H, "1966", 125.0, 90.6, 2.9)] += 26
        stop = metal & left & (x > W_FRAME + 0.3)
        col[stop] += 14
        col[stop & (np.mod(L, 1.2) < 0.45)] *= 0.5
        cL, cH = HAMMER_C
        dh = np.hypot(L - cL, H - cH)
        rim_f = metal & ~side & (dh > HAMMER_R - 1.0) & (H > 104.0) & (np.abs(x) < 3.2)
        angh = np.arctan2(H - cH, L - cL)
        col[rim_f & (np.mod(angh * 30 / np.pi, 1.0) < 0.45)] *= 0.45
        r = np.hypot(x, p[..., 2] - (BORE_H - H0))
        col[(mat == MATS.index("barrel")) & (r < 2.8) & (L < 1.5)] = 8              # the bore
    elif kind == "slide":
        sl = metal & side & (np.abs(x) > W_SLIDE - 1.0)
        s = SERR
        ser = sl & (H > s["bottom"]) & (H < s["top"])
        for k in range(s["count"]):
            # each cut leans forward toward its top
            c = s["first"] + s["pitch"] * k + s["slant"] * (1.0 - (H - s["bottom"]) / (s["top"] - s["bottom"]))
            col[ser & (np.abs(L - c) < 0.55)] *= 0.3
            col[ser & (np.abs(L - c - 0.9) < 0.35)] += 40
        col[sl & (np.abs(H - SLIDE_BOTTOM - 0.4) < 0.3)] *= 0.6
        saf = metal & left & (x > W_SLIDE + 0.2)
        col[saf] += 20
        col[saf & in_poly(L, H, [(121.0, 111.0), (123.0, 113.4), (127.0, 113.4), (125.0, 109.0)]) &
            (np.mod(L * 1.2, 1.0) < 0.4)] *= 0.5
        pa, pb = 99.0, 121.0                                    # the ejection port on the right
        port = metal & right & (L > pa) & (L < pb) & (H > 104.0)
        col[port] = (30, 30, 32)
        col[metal & (L > 131.6) & (L < 137.6) & (H > 120.4) & (np.abs(x) < 0.8)] = 8      # the rear notch
        r = np.hypot(x, p[..., 2] - (BORE_H - H0))
        col[metal & fwd & (L < 1.5) & (r < 5.6)] = 12           # the bore's hole in the slide's face
    elif kind == "mag":
        ms = mat == MATS.index("magsteel")
        msd = ms & side & (H > 5.0)
        for k in range(4):                                     # witness holes for rounds 2, 4, 6, 8
            hh = MAG_TOP - 14.0 - k * 13.0
            ll = mag_front(hh) + MAG_DEPTH * 0.5
            dd = np.hypot(L - ll, H - hh)
            col[msd & (dd < 1.4)] = 10
            col[msd & (dd < 1.9) & (dd >= 1.4)] += 16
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
# Attachment points: the muzzle (flash), the slide's travel, GoM's pistol floor pose; no GoM parts
# ==================================================================================================

def g(L, H, x=0.0):
    y, z = P(L, H)
    return [round(x * K, 4), round(y * K, 4), round(z * K, 4)]


ZERO = [0.0, 0.0, 0.0]


def points(bounds):
    pts = {
        "muzzle": {"offset": g(0.0, BORE_H), "rotate": [-90.0, 0.0, -180.0]},
        "slide_fired": {"offset": [0.0, round(-SLIDE_TRAVEL * K, 4), 0.0], "rotate": ZERO},
    }
    pts = {k: kit.turned(v) for k, v in pts.items()}
    pts["world"] = {"offset": [round(-0.009 * K / K_OLD, 4), round(0.062 * K / K_OLD, 4), 0.0], "rotate": ZERO}
    pts["_notes"] = {
        "units": "game units (0.603 of real size, the M16A2's proportion); +Y muzzle; modelled upside down as GoM's "
                 "pistols are: +Z the gun's BOTTOM, +X its RIGHT; origin = the web of the grip under the tang "
                 "(photo L %.1f, H %.0f)" % (L0, H0),
        "magazine": "no magazine point: %s is modelled in the gun's space and drawn at its origin" % MAG_NAME,
        "parts": "none: no rail and no threaded barrel on a Makarov",
        "slide_fired": "MAKAROV_SLIDE back %.0f mm real" % SLIDE_TRAVEL,
    }
    pts["_extras"] = {"handgun_hold": True, "photo_origin_mm": [L0, H0], "real_mm_per_game_unit": round(1.0 / K, 2)}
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
    kit.unwrap([body, slide], 0.006)
    kit.unwrap([mag], 0.012)

    os.makedirs(TEX_DIR, exist_ok=True)
    texture([body, slide], [[body, slide], [body, slide]], ["gun", "slide"], 512, os.path.join(TEX_DIR, "MAKAROV.png"))
    texture([mag], [[mag]], ["mag"], 128, os.path.join(TEX_DIR, MAG_NAME + ".png"))

    for o in (body, slide, mag):                           # upside down, as GoM's pistols
        o.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))
    bounds = {o.name: kit.bounds_of(o) for o in (body, slide, mag)}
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
