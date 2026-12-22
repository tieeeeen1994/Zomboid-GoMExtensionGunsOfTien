"""Ruger SP101 in three versions for Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_sp101.py -- [--samples 48] [--only 2|3|22|loaders]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_SP101_{2,3,22}.fbx   SP101_*_BODY, _CYLINDER_READY / _FIRED / _OPEN,
                                                                _HAMMER_READY / _FIRED (GoM's revolver nodes)
    M/textures/weapons/GunsOfTien/SP101_{2,3,22}.png            1024 atlases
    M/models_X/weapons/magazines/GunsOfTien_SP101_loaders.fbx   38357SpeedLoader5_SP101, 22LRSpeedLoader6_SP101
    M/textures/weapons/GunsOfTien/<speedloader>.png             128 each
    scripts/sp101_points.json                                   attachment points and bounds

User, 2026-12-22: all three (docs/sp101_coverage.md): .357 Magnum 2.25 in and 3 in (five shots), .22 LR 4 in (the old
six-shot with the full-length lug and the small adjustable rear sight, not the eight-shot of 2011).

Frame: L mm back from the 3 in gun's muzzle, H mm up, both read off Ruger's own right-side photo of the 3 in .357
(references/sp101/a3_right.jpg, 7.71 px a mm from the published 8.0 in; contours traced off its mask, inner edges off
references/sp101/grids). Checks: the 2.25 in photo laid over it (6.867 px a mm from 7.2 in) gives the same guard, frame
and grip within 0.3 mm, 20.9 mm shorter (3.06 - 2.25 in = 20.6). The left side (crane, ejector rod's shroud, latch) off
references/sp101/b2_left.jpg; the widths off the rear and quarter photos (top strap 15 mm against the cylinder's 34.2).
Modelled upright, turned upside down at export as GoM's pistols; origin 11 mm behind the back of the grip under the tang.
"""

import sys as _sys
_sys.dont_write_bytecode = True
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
import build_saiga12 as sg  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
FBX_DIR = os.path.join(MEDIA, "models_X/weapons/firearms")
FBX_LOADERS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_SP101_loaders.fbx")
POINTS_JSON = os.path.join(HERE, "sp101_points.json")

K = 0.000603
K_OLD = 0.00072
kit.K = K
MATS = ["steel", "rubber", "insert", "black", "dark", "screw", "brass", "copper"]
kit.MATS[:] = MATS
kit.FONT.update({"5": ["111", "100", "111", "001", "111"], "8": ["111", "101", "111", "101", "111"],
                 "L": ["100", "100", "100", "100", "111"], "U": ["101", "101", "101", "101", "111"],
                 "-": ["000", "000", "111", "000", "000"]})
L0, H0 = 181.0, 80.0
sg.L0, sg.H0 = L0, H0
slab, lathe_y, disc_x, smooth, G = sg.slab, sg.lathe_y, sg.disc_x, sg.smooth, sg.G

BORE = 101.2                # the crown's middle (its chamfer runs from H 95.5 to 107.8)
AXIS = 90.2                 # the cylinder's: an 11.0 mm chamber circle under the bore, 17.1 mm of radius
CYL_L = (76.6, 118.7)
CYL_R = 17.1
CRANE = (11.0, 65.5)        # the crane's hinge, x (left) and H
HAMMER_PIVOT = (141.0, 84.0)
COCKED = 36.0
# muzzle: L of the crown; chambers; chamber radius; the ejector rod's slot starts 32 mm ahead of the frame on every one
V = {"2": {"name": "SP101_2", "muzzle": 20.9, "shots": 5, "rc": 5.0, "bore": 4.55, "text": ".357 MAGNUM CAL.", "serial": "573-61508"},
     "3": {"name": "SP101_3", "muzzle": 0.0, "shots": 5, "rc": 5.0, "bore": 4.55, "text": ".357 MAGNUM CAL.", "serial": "574-16827"},
     "22": {"name": "SP101_22", "muzzle": -28.4, "shots": 6, "rc": 3.4, "bore": 2.8, "text": ".22 L.R. CAL.", "serial": "575-26814"}}
JOINT = 61.0                # the barrel meets the frame

# the frame's side: the strap, the tower's slope, the tang, under the grip, the guard's opening (its upper edge is the
# frame's own), the front with the crane's lug
OPEN_TOP = [(130.3, 48.6), (130.1, 50.8), (129.2, 53.3), (128.5, 54.6), (126.7, 56.9), (124.8, 58.6), (121.8, 60.4),
            (118.0, 61.8), (113.0, 62.8), (107.3, 62.8), (104.0, 62.5), (98.5, 61.3), (93.5, 59.3), (91.0, 57.6),
            (90.1, 56.8), (89.2, 55.1), (88.8, 53.3)]
FRAME = ([(JOINT, 84.7), (60.6, 113.6), (61.6, 115.0), (62.5, 115.2), (96.3, 115.2), (99.0, 115.6), (102.1, 116.0),
          (126.4, 116.0), (128.5, 115.3), (130.1, 114.0), (132.1, 111.8), (133.7, 109.2), (134.6, 105.6), (136.4, 102.0),
          (139.4, 98.9), (143.4, 96.0), (148.0, 94.0), (153.5, 92.6), (160.0, 91.4), (165.0, 90.2), (167.4, 88.6), (165.4, 84.6), (158.0, 77.0),
          (152.0, 68.0), (149.0, 58.0), (147.5, 50.5), (143.5, 47.0), (139.5, 46.9), (136.5, 46.5), (133.6, 46.8),
          (131.4, 47.4)]
         + OPEN_TOP
         + [(86.6, 53.4), (84.9, 53.6), (82.3, 56.2), (80.0, 58.6), (78.2, 59.9), (73.7, 61.8), (70.5, 62.3),
            (67.1, 62.2), (66.4, 62.5), (65.8, 70.0), (64.8, 78.0), (63.2, 81.5)])
# (75.5-120.1 x 72.2-108 on the photo, drawn closed up to the cylinder: its gaps were see-through slits)
# (a tenth inside the cylinder's own outline all round: 0.3 mm clear of it still showed as a line of daylight)
WINDOW = [(76.7, 75.2), (78.7, 73.2), (116.6, 73.2), (118.6, 75.2), (118.6, 105.2), (116.6, 107.2), (78.7, 107.2),
          (76.7, 105.2)]
GUARD = [(80.5, 64.5), (80.5, 58.0), (83.4, 55.0), (84.9, 51.9), (86.3, 47.8), (87.5, 44.4), (88.6, 42.6), (90.0, 41.0),
         (92.6, 39.1), (95.4, 37.7), (98.4, 36.5), (102.4, 35.3), (106.4, 34.4), (111.0, 33.6), (115.9, 33.3),
         (118.6, 33.35), (121.0, 33.6), (122.8, 34.1), (124.4, 34.7), (126.7, 36.0), (128.5, 37.5), (130.0, 39.3),
         (131.6, 42.0), (133.0, 44.2), (134.7, 45.7), (137.5, 47.4), (138.5, 64.5)]
OPENING = [(88.8, 49.0), (89.2, 47.6), (90.1, 46.0), (91.0, 44.7), (92.2, 43.7), (94.5, 42.2), (96.9, 41.0),
           (99.6, 39.9), (102.4, 39.0), (106.0, 38.1), (109.5, 37.5), (112.5, 37.15), (115.5, 37.0), (119.6, 37.0),
           (122.0, 37.35), (124.0, 37.9), (126.3, 39.6), (127.7, 41.1), (128.9, 43.1), (129.7, 45.1),
           (130.2, 47.3)] + OPEN_TOP
TRIGGER = ([(125.5, 64.5), (125.2, 58.6)] + smooth([(124.8, 58.0), (122.3, 56.5), (119.5, 55.6), (116.4, 54.8)], 3)
           + smooth([(115.5, 52.9), (115.1, 50.6), (114.6, 48.4), (113.2, 45.7), (112.1, 44.0), (110.8, 42.7),
                     (108.0, 41.0), (105.7, 40.2)], 3)
           + smooth([(104.3, 40.4), (104.0, 41.2), (104.7, 42.3)], 2)
           + smooth([(105.4, 42.6), (107.4, 43.7), (110.1, 45.8), (111.9, 49.0), (112.6, 51.9), (112.6, 54.8),
                     (111.7, 58.0), (109.8, 60.7), (107.0, 63.2)], 3) + [(105.8, 64.5)])
SPUR = [(141.3, 101.0), (140.7, 102.0), (140.8, 103.2), (142.4, 105.2), (144.4, 107.3), (145.8, 108.2), (148.9, 109.1),
        (150.0, 109.7), (150.3, 110.6), (150.1, 111.8), (149.3, 112.9), (148.3, 113.1), (145.0, 112.7), (141.6, 112.2),
        (140.7, 111.6), (140.0, 110.3), (139.1, 109.4), (137.7, 108.8), (136.4, 108.6), (134.6, 109.0), (133.4, 109.8)]
HAMMER = SPUR + [(130.2, 108.6), (129.6, 100.0), (133.0, 88.0), (141.0, 81.0), (150.5, 84.0), (155.5, 89.0),
                 (157.0, 91.6), (151.2, 95.3), (146.5, 96.8), (143.2, 99.2)]
# the grip, ring by ring down from the tang: rear (L, H), front (L, H), half width
GRIP = [((168.9, 88.6), (166.8, 87.6), 3.5), ((169.4, 87.6), (163.6, 84.4), 6.5), ((169.9, 84.6), (158.6, 81.6), 8.6),
        ((170.7, 79.4), (152.4, 77.8), 9.6), ((172.3, 74.9), (147.6, 74.2), 10.4), ((175.2, 69.6), (143.9, 69.4), 11.4),
        ((178.6, 64.9), (142.0, 64.2), 12.3), ((183.0, 59.0), (141.2, 58.6), 13.2), ((186.8, 53.0), (141.1, 53.0), 14.0),
        ((189.6, 47.9), (141.5, 47.4), 14.5), ((190.9, 45.3), (143.4, 45.0), 14.7), ((192.4, 42.4), (149.2, 42.4), 14.9),
        ((194.0, 38.8), (152.9, 38.8), 15.0), ((195.9, 33.9), (155.2, 34.0), 15.1), ((197.4, 28.8), (157.0, 28.8), 15.2),
        ((199.7, 20.3), (160.2, 20.3), 15.3), ((201.5, 15.4), (161.5, 15.0), 15.2), ((202.9, 11.4), (162.6, 10.2), 15.0),
        ((203.2, 8.6), (163.3, 6.2), 14.6), ((202.2, 5.2), (164.2, 2.9), 13.8), ((200.0, 2.2), (166.0, 0.6), 12.4),
        ((196.7, 0.0), (168.8, -0.9), 10.2), ((192.4, -1.0), (172.4, -1.4), 6.5)]
PANEL = smooth([(172.9, 57.9), (177.0, 54.9), (180.6, 48.5), (185.2, 39.5), (190.0, 28.5), (194.2, 17.0),
                (196.6, 10.2), (196.0, 6.8), (192.6, 4.5), (172.0, 4.3), (168.6, 6.6), (167.4, 12.0), (164.5, 24.0),
                (160.6, 35.5), (156.4, 42.4), (155.3, 45.5), (157.0, 49.6), (161.5, 54.0), (167.0, 56.8),
                (172.9, 57.9)], 4)
RIBS = [(51.0, 164.0, 174.9), (47.2, 160.0, 177.4), (43.2, 158.8, 179.8), (39.3, 161.2, 181.9), (35.4, 162.9, 183.9),
        (31.5, 164.5, 185.7), (27.6, 165.8, 187.2), (23.7, 167.3, 188.8), (19.7, 168.4, 190.1), (15.8, 169.3, 191.5),
        (12.0, 170.4, 192.6), (8.1, 171.4, 193.9)]
SCREW = (175.9, 25.6)


def superellipse(xc, w, d, n=18, e=2.6):
    """n * 2 points of a rounded section, half width w across and half depth d along: [(x, t)]."""
    out = []
    for i in range(2 * n):
        a = math.pi * i / n
        c, s = math.cos(a), math.sin(a)
        out.append((xc + w * math.copysign(abs(c) ** (2.0 / e), c), d * math.copysign(abs(s) ** (2.0 / e), s)))
    return out


def grip_rings():
    rings = []
    for (La, Ha), (Lb, Hb), w in GRIP:
        cL, cH = (La + Lb) / 2.0, (Ha + Hb) / 2.0
        d = math.hypot(La - Lb, Ha - Hb) / 2.0
        uL, uH = (La - Lb) / (2.0 * d), (Ha - Hb) / (2.0 * d)
        rings.append([(x, cL + uL * t, cH + uH * t) for x, t in superellipse(0.0, w, d)])
    return rings


# the barrel's section: [(x, H)] of its right half from the top's middle down: a flat rib, round sides about the bore,
# the lug narrowing to a flat bottom
SECTION = [(0.0, 114.4), (4.6, 114.4), (5.4, 113.4), (7.2, 109.6), (8.9, 106.0), (9.7, 101.8), (9.6, 97.5), (8.9, 93.5),
           (8.0, 90.0), (7.4, 87.0), (6.9, 85.4), (6.0, 84.7), (0.0, 84.7)]


def barrel_rings(m, n=48):
    """Three rings of (x, L, H) about the bore: the muzzle's face (6.2 mm of radius), the edge where the crown's cone
    leaves the section (2.95 mm a mm upward to 1.75 downward, as the photo's chamfer), the section in the frame."""
    poly = SECTION + [(-x, h) for x, h in SECTION[::-1][1:-1]]
    face, edge, back = [], [], []
    for i in range(n):
        a = 2.0 * math.pi * (i + 0.5) / n
        dx, dh = math.sin(a), math.cos(a)
        r = 1e9
        for (x1, h1), (x2, h2) in zip(poly, poly[1:] + poly[:1]):
            ex, eh = x2 - x1, h2 - h1
            det = dh * ex - dx * eh
            if abs(det) < 1e-9:
                continue
            q = ((h1 - BORE) * ex - x1 * eh) / det
            t = (dx * (h1 - BORE) - dh * x1) / det
            if q > 0 and -1e-6 <= t <= 1.0 + 1e-6:
                r = min(r, q)
        face.append((dx * 6.2, m, BORE + dh * 6.2))
        edge.append((dx * r, m + (r - 6.2) / (2.35 + 0.6 * dh), BORE + dh * r))
        back.append((dx * r, JOINT + 2.0, BORE + dh * r))
    return [face, edge, back]


def shield_ring(L, w, n=9):
    """The shield's section at L, half width w at its middle: round sides from under the strap (or the hammer slot's
    sloping edge) to the frame's belly."""
    top = min(112.5, float(np.interp(L, [126.4, 131.7, 135.6, 143.0, 147.8], [113.0, 107.4, 99.4, 93.2, 90.4])))
    low, mid = 72.4 + max(0.0, L - 134.0) * 0.4, 89.5
    right = []
    for i in range(n + 1):
        a = math.pi / 2 - math.pi * i / n
        c, d = math.cos(a), math.sin(a)
        right.append((6.8 + (w - 6.8) * c ** 0.8 if c > 1e-6 else 6.8, mid + ((top - mid) if d > 0 else (mid - low)) * d))
    return right + [(-x, h) for x, h in right[::-1]]


def front_ring(w):
    """The frame's front section, half width w at the bore; its left side ends at the crane's gap line."""
    side = [(3.4, 113.6), (6.4, 114.6), (0.62 * w + 1.6, 113.6), (0.86 * w, 110.0), (0.97 * w, 106.0), (w, 101.0), (0.99 * w, 96.0)]
    return ([(-x, h) for x, h in [(0.78 * w, 82.5), (0.9 * w, 86.5), (0.96 * w, 90.5)] + side[::-1]] + side
            + [(0.97 * w, 93.6), (0.5, 93.4)])


def oval(L, H, a, b, n=20):
    return [(L + a * math.cos(2 * math.pi * i / n), H + b * math.sin(2 * math.pi * i / n)) for i in range(n)]


def cutter(fn):
    c = kit.Builder()
    fn(c)
    return c.to_object("cutter")


def front_sight(m):
    return [(m + 2.4, 112.6), (m + 2.8, 114.6), (m + 4.2, 117.0), (m + 5.0, 117.5), (m + 7.9, 117.5), (m + 13.0, 116.2),
            (m + 18.9, 114.9), (m + 18.9, 112.6)]


def build_body(v):
    m = v["muzzle"]
    b = kit.Builder()
    # the barrel with its lug, a skin over sections behind the crown's cone, 2 mm into the frame
    sg.loft3(b, barrel_rings(m), mat="steel")
    barrel = b.to_object(v["name"] + "_BODY")
    slot = JOINT - 32.0
    cuts = [cutter(lambda c: lathe_y(c, BORE, [(m + 9.0, 0.0), (m + 9.0, v["bore"]), (m + 0.7, v["bore"]),
                                               (m - 0.2, v["bore"] + 1.0), (m - 1.0, v["bore"] + 1.0), (m - 1.0, 0.0)],
                                     seg=20, mat="dark")),
            # the ejector rod's bed, open to the left along the lug's upper half, its front end round
            cutter(lambda c: (slab(c, [(slot + 2.8, 87.4), (slot + 1.0, 88.0), (slot, 90.2), (slot + 1.0, 92.3),
                                       (slot + 2.8, 92.9), (JOINT + 4.0, 92.9), (JOINT + 4.0, 87.4)], half=7.0,
                                   bevel=0.4, res=0, mat="dark", x0=5.2)))]
    sg.cut(barrel, cuts)
    f = kit.Builder()
    slab(f, FRAME, [WINDOW], half=8.4, bevel=1.5, res=2, mat="steel")
    frame = f.to_object("frame")
    # the frame's front end is rounded below, where the crane hinges
    for sx in (1, -1):
        sg.cut(frame, [cutter(lambda c: sg.loft(c, [(L, [(sx * 9.43, 60.13 + d), (sx * 9.43, 68.91 - d), (sx * (3.57 + d), 60.13 + d)][::sx])
                                                    for L, d in ((58.3, 0.0), (70.2, 0.0), (74.3, 2.9))], mat="steel"))])
    # the slot the hammer falls in, 9.6 mm wide, and the sighting groove along the strap
    sg.cut(frame, [cutter(lambda c: slab(c, [(131.0, 120.0), (131.0, 100.0), (136.0, 90.0), (150.0, 86.5),
                                             (161.5, 87.0), (161.5, 100.0), (150.0, 120.0)], half=4.8, bevel=0.3, res=0,
                                         mat="dark")),
                   cutter(lambda c: slab(c, [(66.0, 118.0), (69.0, 114.2), (134.0, 114.2), (134.0, 118.0)], half=2.3,
                                         bevel=0.2, res=0, mat="steel"))])
    e = kit.Builder()
    slab(e, GUARD, [OPENING], half=4.6, bevel=1.3, res=2, mat="steel")
    slab(e, TRIGGER, half=3.7, bevel=1.1, res=2, mat="steel")
    # the frame's front ring round the barrel, wider than the strap, running back into its sides
    sg.loft(e, [(L, front_ring(w)) for L, w in ((JOINT - 0.1, 10.0), (JOINT + 0.6, 10.5), (68.0, 10.4), (72.5, 9.6),
                                                (76.2, 8.2))], mat="steel")
    # the recoil shield: the frame flares out behind the window to the cylinder's width and runs back into its sides
    sg.loft(e, [(L, shield_ring(L, w)) for L, w in ((119.3, 11.8), (120.0, 12.5), (124.0, 12.6), (128.0, 12.1),
                                                    (132.0, 11.4), (136.0, 10.5), (140.0, 9.4), (144.5, 8.2))],
            mat="steel")
    # the cylinder latch in the shield's round well on the left (the well painted), ribbed at the rear
    slab(e, oval(135.4, 89.9, 4.2, 4.9), half=3.0, bevel=1.1, res=1, mat="screw", x0=9.6)
    disc_x(e, 146.5, 76.4, 2.2, 7.0, 9.1, seg=16, mat="screw")                 # the trigger group's pin, left
        # the crane's hinge lug, a round boss low on the left under the window's front
    lathe_y(e, 66.0, [(77.9, 0.0), (77.9, 4.6), (70.6, 4.6), (69.8, 3.8), (69.8, 0.0)], seg=16, mat="steel", x=6.9)
    slab(e, front_sight(m), half=1.6, bevel=0.35, res=0, mat="black")
    for s in (1, -1):
        disc_x(e, m + 11.8, 111.3, 0.9, s * 5.0, s * 7.0, seg=10, mat="screw")    # the front sight's cross pin
    if v is V["22"]:
        # the old .22's small adjustable rear sight: a blade in the strap's rear, its windage screw on the right
        slab(e, [(122.4, 114.0), (122.4, 118.6), (124.0, 119.4), (127.4, 119.4), (128.0, 114.0)], half=5.4, bevel=0.5,
             res=1, mat="black")
        disc_x(e, 125.2, 116.2, 1.3, -5.0, -6.6, seg=10, mat="black")
    sg.loft3(e, grip_rings(), mat="rubber")
    for s in (1, -1):
        disc_x(e, SCREW[0], SCREW[1], 4.6, s * 13.6, s * 15.8, seg=24, mat="screw")
    return sg.join(barrel, [frame, e.to_object("extras")])


def build_cylinder(v):
    La, Lb = CYL_L
    n = v["shots"]
    b = kit.Builder()
    lathe_y(b, AXIS, [(La, 0.0), (La, CYL_R - 1.0), (La + 0.9, CYL_R), (Lb - 0.4, CYL_R), (Lb, CYL_R - 0.4), (Lb, 0.0)],
            seg=60, mat="steel")
    cyl = b.to_object(v["name"] + "_CYLINDER_READY")
    cuts = []
    ring = BORE - AXIS
    for i in range(n):
        a = math.radians(90.0 + 360.0 * i / n)
        cx, ch = ring * math.cos(a), AXIS + ring * math.sin(a)
        for l1, l2 in ((La - 1.0, La + 7.0), (Lb - 7.0, Lb + 1.0)):
            cuts.append(cutter(lambda c: lathe_y(c, ch, [(l1, 0.0), (l1, v["rc"]), (l2, v["rc"]), (l2, 0.0)], seg=18,
                                                 mat="dark", x=cx)))
        # a flute between two chambers: 26.5 mm long, its rear end a point (photo: L 77-103, 6 mm wide)
        a += math.pi / n
        d = CYL_R + (4.2 if n == 5 else 3.4)
        fx, fh = d * math.cos(a), AXIS + d * math.sin(a)
        r = 6.6 if n == 5 else 5.6
        cuts.append(cutter(lambda c: lathe_y(c, fh, [(La - 2.0, 0.0), (La - 2.0, r), (La + 12.0, r), (La + 17.0, r * 0.95),
                                                     (La + 21.0, r * 0.84), (La + 24.5, r * 0.68), (La + 27.5, 0.0)],
                                             seg=20, mat="steel", x=fx)))
    sg.cut(cyl, cuts)
    e = kit.Builder()
    # the ratchet star's boss behind, the gas ring ahead, the ejector rod, the crane's arm down to its hinge
    lathe_y(e, AXIS, [(Lb - 1.0, 0.0), (Lb - 1.0, 5.4), (Lb + 1.8, 5.0), (Lb + 1.8, 1.4), (Lb + 2.6, 1.2), (Lb + 2.6, 0.0)],
            seg=5 if n == 5 else 6, mat="steel")
    lathe_y(e, AXIS, [(La + 1.0, 0.0), (La + 1.0, 5.6), (La - 1.6, 5.6), (La - 1.6, 0.0)], seg=24, mat="steel")
    lathe_y(e, AXIS, [(La, 0.0), (La, 2.3), (34.0, 2.3), (33.4, 1.8), (33.4, 0.0)], seg=14, mat="screw")
    slab(e, [(66.6, 66.0), (65.9, 72.0), (65.0, 78.0), (63.4, 82.0), (62.0, 85.0), (62.0, 92.6), (75.0, 92.6),
             (75.0, 66.0)], half=3.0, bevel=0.9, res=1, mat="steel", x0=7.0)
    disc_x(e, 72.0, 85.4, 1.5, 8.0, 10.5, seg=12, mat="screw")                 # the crane's lock pin
    return sg.join(cyl, [e.to_object("extras")])


def build_hammer(v):
    b = kit.Builder()
    slab(b, HAMMER, half=4.1, bevel=0.8, res=1, mat="steel")
    slab(b, [(141.4, 109.4), (141.0, 111.4), (141.8, 112.5), (148.3, 113.5), (149.6, 113.2), (150.6, 111.8),
             (150.7, 110.4), (150.0, 109.4), (148.9, 108.9)], half=5.4, bevel=0.6, res=1, mat="steel")
    return b.to_object(v["name"] + "_HAMMER_FIRED")


# HKS's twist-knob loaders, whose chart lists the SP101 under both: 36-A (.38/.357, five) and 22-J (.22 LR, six)
# (references/sp101/search/ruger_sp101_speedloader_5_round_hks: 13 the chart, 28 the side view the lengths are off,
# scaled by the cylinder's 34.2 mm: body 20.5, knob 18 behind it). shots, body radius, chamber circle, case radius,
# rim radius, case length out of the loader's face, the bullet's radius and length
LOADERS = {"38357SpeedLoader5_SP101": (5, 17.0, 11.0, 4.8, 5.5, 14.5, 4.5, 11.0),
           "22LRSpeedLoader6_SP101": (6, 15.5, 11.0, 2.85, 3.5, 6.5, 2.8, 8.0)}


def build_loader(name):
    """Drawn in its own space as the RSh-12's moon clip: the rounds along +Y, the knob behind."""
    n, R, ring, rc, rim, case, rb, lb = LOADERS[name]
    b = kit.Builder()
    b.lathe("y", (0, 0, 0), [(-10.0, 0.0), (-10.0, R - 0.8), (-9.2, R), (9.8, R), (10.5, R - 0.7), (10.5, 0.0)], seg=36,
            mat="black")
    b.lathe("y", (0, 0, 0), [(-28.0, 0.0), (-28.0, 6.4), (-27.0, 7.5), (-20.0, 7.5), (-19.2, 6.6), (-18.4, 4.6),
                             (-12.0, 4.6), (-10.6, 7.0), (-9.8, 7.0), (-9.8, 0.0)], seg=24, mat="steel")
    b.lathe("y", (0, 0, 0), [(10.0, 0.0), (10.0, 2.4), (13.0, 2.4), (13.0, 0.0)], seg=12, mat="steel")
    for i in range(n):
        a = math.radians(90.0 + 360.0 * i / n)
        c = (ring * math.cos(a), 0.0, ring * math.sin(a))
        b.lathe("y", c, [(10.2, 0.0), (10.2, rim), (10.7, rim), (10.7, 0.0)], seg=14, mat="dark")
        e = 10.5 + case
        b.lathe("y", c, [(10.0, 0.0), (10.0, rc), (e, rc), (e, 0.0)], seg=14, mat="brass")
        b.lathe("y", c, [(e - 1.0, 0.0), (e - 1.0, rb), (e + lb * 0.35, rb), (e + lb * 0.75, rb * 0.76),
                         (e + lb * 0.95, rb * 0.42), (e + lb, 0.0)], seg=14, mat="copper")
    return b.to_object(name)


def build_loaders():
    sg.L0, sg.H0 = 0.0, 0.0
    out = []
    for name in LOADERS:
        ob = build_loader(name)
        sg.weighted_normals([ob])
        kit.unwrap([ob], 0.01)
        texture([ob], ["loader"], 128, os.path.join(TEX_DIR, name + ".png"), {})
        out.append(ob)
    bounds = {o.name: kit.bounds_of(o) for o in out}
    kit.export(out, FBX_LOADERS)
    return bounds


# ================================================================================================ painting
BASE = {"steel": (190, 189, 186), "rubber": (50, 51, 54), "insert": (28, 28, 30), "black": (30, 31, 33),
        "dark": (26, 26, 27), "screw": (184, 184, 182),
        "brass": (190, 150, 74), "copper": (178, 108, 70)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    col *= (0.95 + 0.1 * (kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4))[..., None]
    col *= (0.86 + 0.26 * np.clip(n[..., 2], -1, 1))[..., None]
    col *= ((0.66 + 0.34 * np.clip(ao_b, 0, 1) ** 1.3) * (0.7 + 0.3 * np.clip(ao_s, 0, 1)))[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 26.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def text_mask(u, v, text, u0, v0, height):
    """Mask of `text` in Blender's own font, baseline-left corner at (u0, v0) mm, capitals `height` mm high."""
    cu = bpy.data.curves.new("text", 'FONT')
    cu.body = text
    ob = bpy.data.objects.new("text", cu)
    me = ob.to_mesh()
    uses = {}
    for p in me.polygons:
        for e in p.edge_keys:
            uses[e] = uses.get(e, 0) + 1
    pts = np.array([q.co[:2] for q in me.vertices])
    s = height / pts[:, 1].max()
    pts = pts * s + np.array([u0, v0])
    m = np.zeros(u.shape, bool)
    box = (u > pts[:, 0].min()) & (u < pts[:, 0].max()) & (v > pts[:, 1].min()) & (v < pts[:, 1].max())
    bu, bv, c = u[box], v[box], np.zeros(int(box.sum()), bool)
    for (i, j), k in uses.items():                                     # even-odd over the glyphs' outlines
        (x1, y1), (x2, y2) = pts[i], pts[j]
        if k == 1 and y1 != y2:
            c ^= ((y1 > bv) != (y2 > bv)) & (bu < (x2 - x1) * (bv - y1) / (y2 - y1) + x1)
    m[box] = c
    ob.to_mesh_clear()
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cu)
    return m


def paint(maps, kind, v):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x, L, H = p[..., 0], L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.55
    left, right = n[..., 0] > 0.4, n[..., 0] < -0.4
    steel = mat == MATS.index("steel")
    # brushed stainless: fine streaks along the gun
    col[steel] *= (0.93 + 0.14 * kit.vnoise(p * np.array([1.0, 0.12, 3.0]), 0.9, 7))[steel][:, None]

    def line(d, w, sel, tone):
        k = np.clip(1.0 - np.abs(d) / w, 0, 1) * sel
        col[...] = col * (1 - k[..., None]) + np.array(tone, np.float32) * k[..., None]

    if kind == "body":
        m = v["muzzle"]
        fr = steel & side & (np.abs(x) > 7.0)
        line(L - JOINT, 0.5, steel & (np.abs(x) > 3.0) & (H > 84.0), (70, 70, 70))
        # the trigger group's parting line across the frame, front to rear (both sides)
        seam = np.interp(L, [86.0, 92.0, 100.0, 110.0, 118.0, 130.0, 146.0], [53.6, 58.6, 62.4, 64.3, 63.6, 61.0, 57.8])
        line(H - seam, 0.35, fr & (L > 86.0) & (L < 147.0), (92, 92, 92))
        # the crane's gap lines, left: under the barrel, its front edge, over the hinge
        cr = fr & left & (L > 61.0) & (L < 75.5)
        line(H - 93.4, 0.5, cr, (52, 52, 52))
        line(H - 71.8, 0.4, cr, (84, 84, 84))
        # the latch's ribs, the well's dark ring
        r = np.hypot((L - 135.4) / 4.2, (H - 89.9) / 4.9)
        line(r - 1.1, 0.14, left & steel, (40, 40, 40))
        well = left & steel & (r > 1.05) & (np.hypot((L - 134.6) / 6.6, (H - 90.4) / 10.6) < 1.0)
        col[well] *= np.clip(0.98 - 0.03 * (H - 84.0) + 0.02 * (L - 134.0), 0.6, 1.05)[well][:, None]
        lat = left & (r < 0.95) & (np.abs(x) > 11.0) & (L > 135.6)
        col[lat & (np.mod(L, 1.1) < 0.45)] *= 0.55
        # the shield's thumb scoop, right: shaded at the rear edge, lit at the front
        sc = steel & right & (np.hypot((L - 130.6) / 5.6, (H - 89.4) / 9.8) < 1.0) & (np.abs(x) > 6.0)
        col[sc] *= np.clip(0.72 + (136.5 - L) * 0.05, 0.7, 1.12)[sc][:, None]
        # the grip pin's slotted lug behind the shield, right
        t = ((L - 150.2) * -0.7 + (H - 74.0) * 0.72)
        u = np.abs((L - 146.0) * 0.72 + (H - 76.6) * 0.7)
        line(u - 2.6, 0.35, fr & right & (L > 141.0) & (H > 70.0) & (H < 81.0) & (np.abs(t) < 6.0), (80, 80, 80))
        # markings: the calibre and the model's name on the barrel's right, a serial on the frame
        mk = steel & right
        t1 = text_mask(-L, H, v["text"], -min(m + 46.0, 57.5) if m > -1 else -(m + 52.0), 86.6, 2.25 if m > 10 else 2.6)
        col[mk & (H < 92.0) & (L < JOINT - 2.0) & t1] *= 0.5
        t2 = text_mask(-L, H, "SP101", -(m + 34.0), 99.4, 3.4)
        col[mk & (H > 96.0) & (L < JOINT - 2.0) & t2] *= 0.55
        t3 = text_mask(-L, H, v["serial"], -118.0, 67.0, 2.6)
        col[mk & (H < 71.0) & (L > 90.0) & (L < 120.0) & t3] *= 0.55
        # the rubber and its glossy ribbed panels
        rub = mat == MATS.index("rubber")
        col[rub] *= (0.92 + 0.16 * kit.vnoise(p, 0.7, 4))[rub][:, None]
        pan = rub & side & (np.abs(x) > 9.0) & inside(PANEL, L, H)
        col[pan] = BASE["insert"]
        col[pan] *= (0.9 + 0.5 * np.clip((np.abs(x) - 13.0) / 2.4, 0, 1))[pan][:, None]
        for hr, la, lb in RIBS:
            bow = hr - 0.012 * np.abs(L - (la + lb) / 2.0) * 1.5
            s = pan & (L > la) & (L < lb)
            col[s & (np.abs(H - bow) < 0.75)] = (74, 75, 78)
            col[s & (np.abs(H - bow + 1.05) < 0.45)] = (12, 12, 13)
        edge = rub & side & (np.abs(x) > 8.0) & (poly_dist(PANEL, L, H) < 0.45)
        col[edge] = (14, 14, 15)
        scr = (mat == MATS.index("screw")) & side
        rs = np.hypot(L - SCREW[0], H - SCREW[1])
        col[scr & (np.abs(rs - 3.3) < 0.35)] = (90, 90, 90)
        col[scr & (rs < 3.0) & (np.abs((L - SCREW[0]) * 0.6 - (H - SCREW[1]) * 0.8) < 0.55)] = (54, 54, 54)
        blk = mat == MATS.index("black")
        col[blk & (n[..., 2] > 0.5) & (np.mod(L, 1.2) < 0.45)] *= 0.6                    # the sights' serrations
    if kind == "cyl":
        ang = np.degrees(np.arctan2(H - AXIS, x))
        step = 360.0 / v["shots"]
        skin = steel & (np.hypot(x, H - AXIS) > CYL_R - 0.35) & (np.abs(n[..., 1]) < 0.4)
        off = np.mod(ang - 90.0 + step / 2.0 + 6.0, step) - step / 2.0                    # past each chamber's middle
        arc = np.radians(off) * CYL_R
        notch = skin & (np.abs(L - 110.6) < 3.6) & (np.abs(arc) < 1.5)
        lead = skin & (np.abs(L - 110.6) < 2.4) & (arc > 1.4) & (arc < 5.4 - np.abs(L - 110.6) ** 2 * 0.4)
        col[lead] *= 0.86
        col[notch] = (62, 62, 63)
        rear = steel & (n[..., 1] < -0.6) & (L > 117.0)
        rr = np.hypot(x, H - AXIS)
        line(rr - 6.4, 0.4, rear, (80, 80, 80))
    if kind == "loader":
        y = p[..., 1]
        a = np.degrees(np.arctan2(p[..., 2], x))
        knurl = steel & (y > -27.0) & (y < -20.0) & (np.hypot(x, p[..., 2]) > 7.0)
        col[knurl & ((np.mod(a / 15.0 + y / 2.0, 1.0) < 0.35) | (np.mod(a / 15.0 - y / 2.0, 1.0) < 0.35))] *= 0.6
    if kind == "hammer":
        col[steel & (n[..., 2] > 0.3) & (H > 110.0) & ((np.mod(L + x, 1.3) < 0.5) | (np.mod(L - x, 1.3) < 0.5))] *= 0.62
    if kind == "body":
        # the front ring and the shield are one casting with the frame: no contact shadow where the bodies cross
        flow = steel & side & (((L > 63.0) & (L < 78.0) & (H > 95.0)) | ((L > 121.0) & (L < 148.0) & (H > 71.0) & (r > 1.6)))
        maps["occ"][..., 0][flow] = np.maximum(maps["occ"][..., 0][flow], 0.9)
        maps["occ"][..., 2][flow] = 0.0
    return np.clip(common(maps, col), 0, 255)


def inside(poly, L, H):
    c = np.zeros(L.shape, bool)
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if y1 != y2:
            c ^= ((y1 > H) != (y2 > H)) & (L < (x2 - x1) * (H - y1) / (y2 - y1) + x1)
    return c


def poly_dist(poly, L, H):
    d = np.full(L.shape, 1e9)
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        ex, ey = x2 - x1, y2 - y1
        q = ex * ex + ey * ey
        if q < 1e-9:
            continue
        t = np.clip(((L - x1) * ex + (H - y1) * ey) / q, 0, 1)
        d = np.minimum(d, np.hypot(L - x1 - t * ex, H - y1 - t * ey))
    return d


def texture(objects, kinds, size, path, v):
    bake = max(min(size * 4, 2048) if kit.SAMPLES > 8 else size, kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, kind in zip(objects, kinds):
        maps = kit.bake_maps(ob, [ob], bake)
        c = paint(maps, kind, v)
        m = maps["cover"]
        col[m] = c[m]
        cover |= m
    kit.save_png(kit.dilate(col, cover, 4 * (bake // size)), size, path)


# ================================================================================================ points and export
def g(L, H, x=0.0):
    y, z = sg.P(L, H)
    return [round(x * K, 4) + 0.0, round(y * K, 4) + 0.0, round(z * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def gun_points(v):
    pts = {"muzzle": {"offset": g(v["muzzle"], BORE), "rotate": [-90.0, 0.0, -180.0]},
           "cylinder": {"offset": ZERO}, "hammer": {"offset": ZERO}}
    pts = {k: kit.turned(p, part=k == "muzzle") for k, p in pts.items()}
    for k in ("cylinder", "hammer"):
        pts[k]["rotate"] = ZERO
    pts["world"] = {"offset": [round(-0.009 * K / K_OLD, 4), round(0.062 * K / K_OLD, 4), 0.0], "rotate": ZERO}
    return pts


def turned_about(ob, axis, pivot, deg, name):
    """A copy of a finished node turned about an axis ('x' or 'y', game space) through pivot (game mm)."""
    c = ob.copy()
    c.data = ob.data.copy()
    bpy.context.scene.collection.objects.link(c)
    piv = Matrix.Translation((pivot[0] * K, pivot[1] * K, -pivot[2] * K))
    # node data has z mirrored (Builder.to_object), so a game turn about x or y is the opposite one here
    c.data.transform(piv @ Matrix.Rotation(math.radians(-deg), 4, axis.upper()) @ piv.inverted())
    c.name = c.data.name = name
    return c


def build_gun(key):
    v = V[key]
    name = v["name"]
    parts = [build_body(v), build_cylinder(v), build_hammer(v)]
    sg.weighted_normals(parts)
    kit.unwrap(parts, 0.004)
    if not kit.arg("--notex", 0):
        texture(parts, ["body", "cyl", "hammer"], 1024, os.path.join(TEX_DIR, name + ".png"), v)
    body, cyl, ham = parts
    fired = turned_about(cyl, "y", G(0.0, AXIS), 0.0, name + "_CYLINDER_FIRED")
    opened = turned_about(cyl, "y", G(0.0, CRANE[1], CRANE[0]), 78.0, name + "_CYLINDER_OPEN")
    ready = turned_about(ham, "x", G(*HAMMER_PIVOT), COCKED, name + "_HAMMER_READY")
    nodes = [body, cyl, fired, opened, ready, ham]
    for o in nodes:                                         # upside down, as GoM's pistols
        o.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))
    bounds = {o.name: kit.bounds_of(o) for o in nodes}
    kit.export(nodes, os.path.join(FBX_DIR, "GunsOfTien_%s.fbx" % name))
    return bounds


def main():
    only = kit.arg("--only", "")
    bounds = {}
    for key in ([only] if only else list(V) + ["loaders"]):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        scene = bpy.context.scene
        scene.render.engine = 'CYCLES'
        scene.cycles.device = 'CPU'
        scene.cycles.seed = 0
        scene.cycles.use_denoising = False
        scene.render.bake.margin = 0
        scene.world = bpy.data.worlds.new("w")
        scene.world.color = (0, 0, 0)
        part = build_loaders() if key == "loaders" else build_gun(key)
        bounds.update(part)
        for nm, bd in part.items():
            print("%-26s tris %5d  min %s  max %s" % (nm, bd["tris"], bd["min"], bd["max"]))
    old = json.load(open(POINTS_JSON)) if os.path.exists(POINTS_JSON) else {}
    sg.L0, sg.H0 = L0, H0                                   # build_loader works about zero
    out = {v["name"]: gun_points(v) for v in V.values()}
    out["_extras"] = {"k": K, "photo_origin_mm": [L0, H0], "bore_mm": BORE, "axis_mm": AXIS, "handgun_hold": True}
    out["_bounds"] = dict(old.get("_bounds", {}), **bounds)
    with open(POINTS_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()
