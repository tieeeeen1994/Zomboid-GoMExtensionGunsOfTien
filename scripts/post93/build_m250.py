"""M250 and M250A1 automatic rifles (SIG LMG-6.8): models and textures for GoM Extension: Guns of Tien's Post-93 add-on
(Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_m250.py [-- --samples 8] [-- --only m250|m250a1|box]

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_M250.fbx     M250_BODY, M250_BOLT (the charging handle, left side),
                                                              M250_COVER (feed cover, origin on its hinge along the
                                                              gun's RIGHT side: it swings up and over to the right),
                                                              M250_BIPOD_FOLDED / _DEPLOYED (in the gun's space),
                                                              M250_STOCK (origin at the receiver's rear face)
    M/models_X/weapons/firearms/GunsOfTienPost93_M250A1.fbx   the same nodes as M250A1_*
    M/models_X/weapons/firearms/GunsOfTienPost93_M250_box.fbx 68x51Box100_M250, 68x51Box50_M250 (origin: top middle),
                                                              68x51_M250_1..9 (belt rounds, in the gun's space)
    M/textures/weapons/GunsOfTienPost93/M250.png, M250A1.png  1024
    M/textures/weapons/GunsOfTienPost93/68x51Box_M250.png     256
    scripts/post93/m250_points.json                           attachment points of both guns (game space)

Coverage of every part by photo, sources and guesses: docs/m250_coverage.md.

Measured on A1 = references/m250/a1_level.png: the Army's photo of an M250 (Commons File:M250 Automatic Rifle.jpg,
Todd Mozes, public domain), the RIGHT side, muzzle right, turned 5.8 degrees level: 3.42 px a mm from 8 pitches of
the handguard's top rail (10.0076 mm); the receiver's rivets then stand 40.0 and 30.2 mm apart, as on the level 2022
photo B1 (1.202 px a mm from its rail). Butt to can 1068 mm against the published 1,064; butt to the flash hider's
tip 935 against 933. Frame (L, H) mm: L back from the handguard's nose at the bore (column 2548), H up with the bore
at H 100 (row 609.5). Outline by column and row: `python -I scripts/post93/photo_edges.py m250 ...`.
The M250A1's own parts (13 in barrel, barrel handle, forearm, side rail, tripod lugs, trigger guard, Magpul stock on
a tube, bipod) are read off T1 = references/m250/t1_rectified.png: TWZ's AUSA 2026 show photo turned into A1's frame
by a homography through 14 receiver rivets (scripts/post93/m250_rectify.py; key `m250a1`). Only the right side's plane is true there: parts on the
gun's middle (barrel, stock) read about 7 mm too far back at the nose, corrected by the nose itself.

GUESSES, named (docs/m250_coverage.md has the list): every width (no real top view: read by eye off two 3/4 photos);
the flash hider under the M250's suppressor (the M250A1's, bare on T1); the left side's charging handle place and
travel; the stock's travel; the 50-round pouch's size; the bipod legs' spread; the M250A1's left side (mirrored).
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
import flip_sights  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx")
POINTS_JSON = os.path.join(HERE, "m250_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["tan", "poly", "grip", "black", "steel", "bright", "pouch", "brass", "copper", "pad", "web"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 551.0, 40.0                  # the pistol grip's rear-top (GoM's rifle origin rule)
WR = 28.0                             # the receiver's and handguard's half width (guess: 3/4 photos, rail = 21.2)
WL = 17.0                             # the trigger housing's
WG = 15.0                             # the grip's
WS = 20.0                             # the stock's
RAIL_FACE = 150.0                     # the top rails' mounting face (teeth to H 153.7)
GAS_H = 69.3                          # the gas tube's axis
HINGE = (325.0, 113.5)                # the feed cover's hinge rod along the right side (its middle)
COVER_OPEN = 100.0                    # degrees over to the right (a1_001: it stands a little past upright)
STOCK_O = (568.0, 120.0)              # the stock's origin: the receiver's rear face on the tube's axis
BOX_O = (287.5, 20.0)                 # the pouches' origin: the mount block's top middle, at the hanger's underside
                                      # (A1: H 20.3); the block runs 2 mm up into it
# the pouches: (along the gun, fabric depth) mm; see build_pouch
# (along the gun, top to bottom, across). 2026-12-14, the user on a SIG sheet of the three guns ("I don't like the
# M250 alignment with its mag and belt feed"): the pouch hangs SHUT, its top at the hanger's underside (H +18), and the
# belt drops straight into it. A1's pouch is empty and open: its fabric folded down to H -20 round a black stiffener
# that stands to H +18, which the first build took for a tower under the hanger. Bottoms: A1's (the 100) at H -125;
# the small one 72 deep (A2, the sheet's M250A1: about 1.25 along to 1 deep). 172 across holds 11 rounds a layer
POUCH_TOP = 18.0
POUCHES = {"box100": (96.0, 143.0, 172.0), "box50": (90.0, 72.0, 172.0)}
# a belt round's base and tip (71.8 mm). A1's right flank has the links' window at L 285-335 (the link sits 14-35 mm
# from the base), so the tray's rounds lie at L 260-332: over the hanger and the pouch (L 240-335), not 25 mm behind
BELT_L = (332.0, 260.2)
BOLT_TRAVEL = 110.0                   # the charging handle's pull (guess)

# per gun: the flash hider's rear shoulder (`canon`: the suppressor's rear face sits there) and its tip; the stock as
# photographed (mm out from fully in) and its travel
GUNS = {
    # A1: the can's rear face is at L -168 with the hider's shoulder about 3 mm inside it; bare length 933 puts the tip at -216
    "M250": {"canon": -165.0, "muzzle": -218.0, "stock_photo": 0.0, "stock_travel": 60.0},
    # T1 (rectified, less 7 mm of parallax): hider L -104 to -157; the stock stands 78 mm out on its tube
    "M250A1": {"canon": -104.0, "muzzle": -157.0, "stock_photo": 78.0, "stock_travel": 78.0},
}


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


def rod(b, a, c, r, seg=10, mat="steel", over=0.0, profile=None):
    """A round bar from a to c (game mm); `profile` [(t 0..1, radius)] instead of one radius."""
    a, c = Vector(a), Vector(c)
    d = c - a
    n = d.length
    rot = Vector((0, 1, 0)).rotation_difference(d / n).to_matrix().to_4x4()
    prof = [(-over, 0.0), (-over, r), (n + over, r), (n + over, 0.0)] if profile is None else \
        [(profile[0][0] * n, 0.0)] + [(t * n, rr) for t, rr in profile] + [(profile[-1][0] * n, 0.0)]
    b.lathe("y", (0, 0, 0), prof, seg=seg, mat=mat, xf=Matrix.Translation(a) @ rot)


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


def arc3(a, m, z, n=14):
    """Points along the circle through a, m, z, from a to z."""
    (x1, y1), (x2, y2), (x3, y3) = a, m, z
    d = 2.0 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    cx = ((x1 * x1 + y1 * y1) * (y2 - y3) + (x2 * x2 + y2 * y2) * (y3 - y1) + (x3 * x3 + y3 * y3) * (y1 - y2)) / d
    cy = ((x1 * x1 + y1 * y1) * (x3 - x2) + (x2 * x2 + y2 * y2) * (x1 - x3) + (x3 * x3 + y3 * y3) * (x2 - x1)) / d
    r = math.hypot(x1 - cx, y1 - cy)
    a0, a1, a2 = (math.atan2(y - cy, x - cx) for x, y in (a, m, z))
    while a1 < a0:
        a1 += 2 * math.pi
    while a2 < a0:
        a2 += 2 * math.pi
    if a1 > a2:
        a2 -= 2 * math.pi
    return [(cx + r * math.cos(a0 + (a2 - a0) * i / n), cy + r * math.sin(a0 + (a2 - a0) * i / n))
            for i in range(n + 1)]


def smooth(pts, k=4):
    """Catmull-Rom through pts, k steps a span (an open line)."""
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for j in range(k):
            t = j / k
            out.append(tuple(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                                    + (-a + 3 * b - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    out.append(pts[-1])
    return out


def ribbon(line, w0, w1):
    """A band along `line`, w0 wide at its start and w1 at its end: a closed outline."""
    left, right = [], []
    n = len(line) - 1
    for i, (x, y) in enumerate(line):
        xa, ya = line[max(i - 1, 0)]
        xb, yb = line[min(i + 1, n)]
        d = math.hypot(xb - xa, yb - ya)
        nx, ny = -(yb - ya) / d, (xb - xa) / d
        w = (w0 + (w1 - w0) * i / n) / 2.0
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + right[::-1]


def circle(L, H, r, n=16):
    return [(L + r * math.cos(2 * math.pi * i / n), H + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def loft(b, stations, mat="tan"):
    """A skin over cross-sections along the gun: stations [(L, [(x, H), ...])], every ring with as many points."""
    rings = [[b.bm.verts.new((x, L0 - L, H - H0)) for x, H in ring] for L, ring in stations]
    n = len(rings[0])
    faces = [b.bm.faces.new(rings[0][::-1]), b.bm.faces.new(rings[-1])]
    for ra, rb in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            faces.append(b.bm.faces.new((ra[i], ra[j], rb[j], rb[i])))
    return b._finish([v for r in rings for v in r], faces, mat, 0.0, None)


def roof(w, low, shoulder, top, flat):
    """A section with a chamfered top: walls w either side from `low` to `shoulder`, a flat `flat` wide at `top`."""
    return [(-w, low), (-w, shoulder), (-flat, top), (flat, top), (w, shoulder), (w, low)]


def rail_top(b, La, Lb, face=RAIL_FACE, width=21.2):
    """A Picatinny rail on top, its mounting face at `face` (crossbar tops 3.7 mm over it, as A1's teeth)."""
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((u, y, face - H0 + h)),
                  base_w=width - 4.0, base_h=1.7, tooth_w=width, tooth_h=3.0, mat="tan")


def rail_side(b, La, Lb, Ha, Hb, side, w):
    hc = (Ha + Hb) / 2.0 - H0
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((side * (w + h), y, hc + u)),
                  base_w=Hb - Ha - 4.0, base_h=1.2, tooth_w=Hb - Ha, tooth_h=2.6, mat="tan")


def shift(ob, origin):
    """Move a part modelled in the gun's place so that `origin` (L, H) becomes its own origin."""
    oy, oz = P(*origin[:2])
    ox = origin[2] if len(origin) > 2 else 0.0
    for v in ob.data.vertices:
        v.co.x -= ox * K
        v.co.y -= oy * K
        v.co.z += oz * K            # mesh data z is game -z
    return ob


# ---------------------------------------------------------------------------------------------- the profiles (A1)
# receiver and lower handguard, one body from the rear plate to the nose (photo_edges m250): top deck H 150 under the
# rear rail (the roof above H 142 is lofted), H 140 under the feed cover, H 111 under the forearm's top cover; bottom
# H 45.5 from L 60 to 382; the nose's lower lip L 1 at H 89.5-111, the front face behind the bipod head L 27
MAIN = [(568.0, 136.0), (556.0, 142.0), (432.0, 142.0), (432.0, 140.0), (219.0, 140.0), (219.0, 111.0), (1.0, 111.0),
        (1.0, 89.5), (27.0, 88.0), (27.0, 62.0), (30.0, 56.6), (40.0, 49.6), (50.0, 46.1), (60.0, 45.5),
        (382.0, 45.5), (390.0, 47.0), (560.0, 47.0), (568.0, 52.0)]
# the trigger housing under it (narrower): its front slants down to the guard (columns L 380-420), its underside
# level at H 21 over the guard and the grip module's block, then up along the module's curved top to the beavertail
# (pass 2, p1_guard at 8 px a mm: brown to H 20 from L 487 to 517, rising to H 40 at L 536-546)
LOWER = [(384.0, 50.0), (390.0, 36.4), (400.0, 29.1), (410.0, 24.1), (420.0, 21.8), (423.0, 21.0), (517.0, 21.0),
         (521.0, 26.7), (526.7, 34.7), (536.0, 40.5), (552.0, 40.5), (567.0, 50.0)]
LOWER_A1 = [(384.0, 50.0), (390.0, 36.4), (400.0, 29.1), (406.0, 25.5), (409.0, 21.0), (517.0, 21.0),
            (521.0, 26.7), (526.7, 34.7), (536.0, 40.5), (552.0, 40.5), (567.0, 50.0)]
# the guard (pass 2; passes 0-1 had a thin strap): part of the housing, its front strut a wedge 10 mm thick at H 20
# and 5 at H 10, a flat 3.4 mm bottom to the grip module's front at L 487; the window L 436-477.5, H -6.2..24.2
GUARD = [(423.0, 26.0), (424.5, 21.0), (430.0, 7.7), (435.5, -2.5), (440.0, -7.7), (446.0, -10.2), (452.0, -11.2),
         (487.0, -11.5), (487.0, 26.0)]
# the M250A1's, opened up for Arctic gloves (T1 rectified: the window L 422-476, its front strut from L 408)
GUARD_A1 = [(408.0, 26.0), (410.0, 21.0), (416.0, 7.5), (421.5, -3.0), (426.0, -8.0), (432.0, -10.6), (438.0, -11.5),
            (487.0, -11.5), (487.0, 26.0)]


def oval(cL, cH, a, b, n=2.5, k=28):
    """A superellipse: the guard's window (rows H 0 / 10 / 20: its front edge at L 437.4 / 434.5 / 439.5)."""
    out = []
    for i in range(k):
        t = 2.0 * math.pi * i / k
        c, s_ = math.cos(t), math.sin(t)
        out.append((cL + a * math.copysign(abs(c) ** (2.0 / n), c), cH + b * math.copysign(abs(s_) ** (2.0 / n), s_)))
    return out


GUARD_WINDOW = oval(455.4, 8.2, 21.0, 15.7)
GUARD_A1_WINDOW = oval(448.5, 7.8, 28.0, 15.2, 3.0)


def arch(lower, window):
    """The housing's underside over the guard's window follows the window's top (A1 by column: the light reaches H 23.0
    at L 446, 23.6 at 449-452, 23.9 at 461, 23.0 at 467; the level underside H 21 hid the trigger's root)."""
    i = next(n for n, q in enumerate(lower) if q[1] == 21.0) + 1
    top = []
    for j, (L, H) in enumerate(window):
        if H > 21.0:
            top.append((L, H))
            for qL, qH in (window[j - 1], window[(j + 1) % len(window)]):     # where the window crosses H 21
                if qH <= 21.0:
                    top.append((L + (qL - L) * (H - 21.0) / (H - qH), 21.0))
    return lower[:i] + sorted(top) + lower[i:]


LOWER = arch(LOWER, GUARD_WINDOW)
LOWER_A1 = arch(LOWER_A1, GUARD_A1_WINDOW)
# the trigger, both edges read off A1 row by row (1 mm rows, its black against the white through the window, the
# edge at half way between the two: 2.8-3.1 mm thick; user, 2026-12-14: "redo the trigger of M250s", 2026-12-15:
# "M250 needs trigger redo indeed", the first redo read at the darkest pixels came out 2.3-2.6): a root flared
# FORWARD under the housing, standing to H 13 with its back at L 460.3, then sweeping forward to a tip at L 452 on
# the guard's floor. The first one was one arc with an even taper: its root on the wrong side and its tip 3 mm
# short. Rear edge down, the tip, front edge up
TRIGGER = [(460.0, 27.0), (460.0, 24.0), (460.3, 20.0), (460.3, 13.0), (460.0, 11.0), (459.7, 9.0), (459.2, 7.0),
           (458.9, 5.0), (458.3, 3.0), (457.4, 1.0), (456.5, -1.0), (455.7, -3.0), (454.5, -5.0), (454.0, -6.5),
           (453.0, -7.3), (452.0, -6.8),
           (452.0, -5.0), (452.8, -3.0), (453.4, -1.0), (454.3, 1.0), (455.5, 3.0), (456.0, 5.0), (456.3, 7.0),
           (456.9, 9.0), (457.2, 11.0), (457.2, 15.0), (456.9, 17.0), (456.3, 19.0), (456.0, 20.0), (455.2, 22.0),
           (454.4, 23.5), (453.6, 25.0), (453.0, 27.0)]
# SIG's grip (rows H -80..30): finger hook under the guard, swept back, the bottom rising to the rear
GRIP = [(487.0, 25.0), (487.0, -11.0), (490.0, -12.4), (498.2, -20.0), (500.3, -30.0),
        (502.3, -40.0), (504.7, -50.0), (506.7, -60.0), (508.5, -70.0), (507.3, -80.0), (510.0, -81.4),
        (520.0, -80.0), (530.0, -77.3), (540.0, -74.4), (550.0, -71.2), (553.2, -70.0), (557.3, -60.0),
        (555.3, -50.0), (552.6, -40.0), (549.4, -30.0), (545.3, -20.0), (541.2, -10.0), (535.1, 0.0), (531.0, 10.0),
        (536.3, 20.0), (545.3, 30.0), (549.5, 36.0), (550.5, 40.5), (548.0, 43.0), (536.0, 43.5), (527.0, 37.0),
        (521.0, 29.0), (517.0, 24.5)]
# the selector's lever (both sides)
SELECTOR = [(512.0, 44.0), (512.0, 40.5), (499.0, 38.5), (494.0, 39.5), (494.0, 45.0), (499.0, 46.0)]
# the pouch hanger under the receiver and its latch bar on the right
HANGER = [(318.0, 47.5), (318.0, 19.5), (250.0, 19.5), (250.0, 30.0), (237.0, 30.0), (237.0, 47.5)]
LATCH = [(301.0, 40.6), (301.0, 33.0), (240.0, 33.0), (236.5, 36.8), (240.0, 40.6)]
# the cover's hinge block on the right (two rivets, a screw over them)
HINGE_BLOCK = [(232.0, 111.0), (232.0, 136.0), (228.0, 139.0), (201.0, 139.0), (197.0, 135.0), (197.0, 111.0)]
# the dust cover hanging open under the ejection port (black, right side)
DUST = [(343.0, 82.0), (343.0, 61.0), (339.0, 58.0), (246.0, 58.0), (241.0, 62.0), (241.0, 82.0)]
# the bipod's head on the gas tube
HEAD = [(38.0, 82.0), (2.0, 82.0), (-4.0, 76.0), (-4.0, 30.0), (2.0, 22.0), (22.0, 22.0), (28.0, 30.0), (34.0, 40.0),
        (44.0, 49.5)]
BIPOD_PIVOT = (12.0, 32.0)
# rivets (bright heads): top row and bottom row on both sides, A1's columns
RIVETS_TOP = [(543.5 - 30.15 * i, 141.5) for i in range(6)]
RIVETS_BOTTOM = [(376.6 - 40.16 * i, 52.05) for i in range(9)]
# the M250's stock (SIG's, Magpul-made) as A1 has it, pushed in: columns L 570-720
STOCK = [(566.5, 138.0), (706.0, 138.2), (706.0, 29.5), (679.0, 29.5), (676.0, 40.0), (670.0, 53.4), (662.0, 64.2),
         (650.0, 65.9), (640.0, 67.4), (630.0, 69.2), (620.0, 70.6), (610.0, 71.8), (600.0, 72.7), (590.0, 74.7),
         (580.0, 77.6), (568.0, 78.5), (566.5, 82.0)]
STOCK_SLOT = [(692.0, 86.0), (692.0, 62.0), (685.5, 62.0), (685.5, 86.0)]
PAD = [(703.0, 139.0), (707.0, 138.5), (712.0, 134.5), (716.0, 126.0), (717.5, 110.0), (716.5, 80.0), (713.5, 52.0),
       (709.0, 37.0), (704.0, 29.0), (700.0, 28.5), (700.0, 139.0)]
STOCK_LEVER = [(670.0, 82.0), (668.0, 86.0), (640.0, 93.0), (622.0, 100.5), (616.0, 100.5), (616.0, 96.0),
               (640.0, 88.0)]
# the M250A1's Magpul stock (T1's stock region, rectified): body L 655-820 on the tube, the pad to L 828
STOCK_A1 = [(655.0, 140.0), (806.0, 140.0), (820.0, 134.0), (820.0, 6.0), (800.0, 2.5), (794.0, 3.5), (760.0, 18.0),
            (700.0, 33.0), (662.0, 43.0), (657.0, 47.0), (655.0, 55.0)]
STOCK_A1_WINDOW = [(751.0, 93.0), (760.0, 91.0), (767.0, 82.0), (767.5, 52.0), (752.0, 41.0), (701.0, 55.0),
                   (699.0, 90.0), (712.0, 93.0)]
STOCK_A1_SLOT = [(797.0, 80.0), (797.0, 52.0), (790.5, 52.0), (790.5, 80.0)]
PAD_A1 = [(808.0, 140.5), (820.0, 139.0), (825.0, 132.0), (828.0, 118.0), (828.5, 100.0), (827.0, 60.0),
          (823.0, 22.0), (817.0, 7.0), (812.0, 3.0), (808.0, 3.0)]
STOCK_A1_LEVER = [(751.0, 81.0), (750.0, 87.0), (745.0, 94.5), (697.0, 96.0), (697.0, 91.0), (722.0, 87.0)]


def barrel_parts(b, a1):
    g = GUNS["M250A1" if a1 else "M250"]
    canon, tip = g["canon"], g["muzzle"]
    # barrel: r 10.4 at the nose, 8.9 ahead of the gas block (columns L -160..0); its extension in the forearm's window
    lathe_y(b, BORE, [(214.0, 0.0), (214.0, 14.0), (150.0, 14.0), (146.0, 10.6), (-60.0, 10.4), (-98.0, 8.9),
                      (canon, 8.9), (canon, 0.0)], seg=20, mat="steel")
    # the barrel nut's rings in the window
    for L in (190.0, 172.0):
        lathe_y(b, BORE, [(L, 0.0), (L, 15.5), (L - 9.0, 15.5), (L - 9.0, 0.0)], seg=20, mat="black")
    # gas block: a clamp round the barrel (L -67..-97, top H 114) with its leg down to the gas tube
    lathe_y(b, BORE, [(-67.0, 0.0), (-67.0, 13.6), (-97.0, 13.6), (-97.0, 0.0)], seg=20, mat="black")
    slab(b, [(-67.0, 96.0), (-67.0, 76.0), (-97.0, 76.0), (-97.0, 96.0)], half=9.0, bevel=1.5, res=1, mat="black")
    slab(b, [(-69.0, 108.0), (-69.0, 114.6), (-95.0, 114.6), (-95.0, 108.0)], half=9.5, bevel=1.2, res=1, mat="black")
    if a1:
        # T1: a short rail stub for a front sight on the gas block
        slab(b, [(-70.0, 113.0), (-70.0, 121.0), (-73.0, 126.5), (-90.0, 126.5), (-93.0, 121.0), (-93.0, 113.0)],
             half=7.0, bevel=1.0, res=0, mat="black")
    # gas tube under the barrel: thin rod, hex, cylinder, regulator with its ring (columns L -130..0)
    lathe_y(b, GAS_H, [(40.0, 0.0), (40.0, 6.6), (-24.0, 6.6), (-24.0, 9.6), (-41.0, 9.6), (-41.0, 12.2),
                       (-97.0, 12.2), (-97.0, 9.8), (-106.0, 9.8), (-106.0, 0.0)], seg=16, mat="black")
    slab(b, [(-102.0, 79.5), (-126.0, 79.5), (-130.0, 75.0), (-130.0, 63.5), (-126.0, 59.5), (-102.0, 59.5)],
         holes=[circle(-116.5, GAS_H + 0.2, 4.7, 14)], half=4.5, bevel=1.2, res=1, mat="black")
    # the flash hider (SIG's taper mount for the SLX can; bare on T1, under the can on A1): collar, rings, a
    # three-prong crown; built apart and cut
    h = kit.Builder()
    n = tip - canon                                        # negative: towards the muzzle
    prof = [(canon + 2.0, 0.0), (canon + 2.0, 12.2), (canon - 9.0, 12.2), (canon - 10.5, 10.4), (canon - 14.0, 10.4),
            (canon - 15.0, 11.4), (canon - 19.0, 11.4), (canon - 20.0, 10.4), (canon - 24.0, 10.2), (tip + 3.0, 11.0),
            (tip, 9.6), (tip, 5.6), (canon - 22.0, 5.6), (canon - 22.0, 0.0)]
    h.lathe("y", (0.0, 0.0, BORE - H0), [(L0 - L, r) for L, r in prof][::-1], seg=18, mat="steel", phase=0.5)
    hob = h.to_object("hider")
    cutters = []
    for k in range(3):
        c = kit.Builder()
        y0, y1 = L0 - (canon - 29.0), L0 - (tip - 4.0)
        c.box(-2.6, 2.6, y0, y1, BORE - H0, BORE - H0 + 20.0, mat="steel",
              xf=Matrix.Translation((0, 0, BORE - H0)) @ Matrix.Rotation(math.radians(120.0 * k), 4, 'Y')
              @ Matrix.Translation((0, 0, -(BORE - H0))))
        cutters.append(c.to_object("slot%d" % k))
    cut(hob, cutters)
    assert n < 0 and len(hob.data.polygons) > 60, "the flash hider's cut left nothing"
    return hob


def cut(ob, cutters):
    for c in cutters:
        n = len(ob.data.polygons)
        mod = ob.modifiers.new("cut", 'BOOLEAN')
        mod.operation, mod.solver, mod.object = 'DIFFERENCE', 'EXACT', c
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        assert len(ob.data.polygons) > n // 2, "a cut emptied %s" % ob.name
        bpy.data.objects.remove(c)
    ob.data.shade_smooth()
    ob.data.set_sharp_from_angle(angle=math.radians(35))
    return ob


def join(ob, others):
    with bpy.context.temp_override(active_object=ob, selected_editable_objects=[ob] + list(others)):
        bpy.ops.object.join()
    return ob


SIGHTS = {}


def build_body(name, a1):
    b = kit.Builder()
    slab(b, MAIN, half=WR, bevel=2.5, res=1, mat="tan")
    # the receiver's roof under the rear rail, chamfered to the deck (a2 and a1_001 show the chamfers), falling to
    # the rear plate (columns L 540-568)
    loft(b, [(431.0, roof(WR, 139.0, 142.5, 150.0, 17.0)), (538.0, roof(WR, 139.0, 142.5, 150.0, 17.0)),
             (556.0, roof(WR, 138.0, 140.0, 142.5, 20.0)), (568.0, roof(WR, 133.0, 135.0, 137.0, 22.0))])
    rail_top(b, 532.0, 434.0)
    # the forearm's top cover: flush sides, the chamfers up to the rail, the nose falling to the barrel (columns
    # L 0-60: H 151.3 at 60, 140.2 at 40, 130.6 at 20, 122.4 at 10, 112.5 at the lip)
    top = [(221.0, roof(WR - 0.5, 109.0, 139.0, 150.0, 17.0)), (60.0, roof(WR - 0.5, 109.0, 139.0, 150.0, 17.0)),
           (40.0, roof(WR - 0.5, 109.0, 131.5, 141.0, 18.0)), (30.0, roof(WR - 0.5, 109.0, 128.0, 137.0, 18.5)),
           (20.0, roof(WR - 0.5, 109.0, 123.0, 130.6, 19.0)),
           (10.0, roof(WR - 0.5, 109.0, 116.5, 122.4, 20.0)), (1.0, roof(WR - 0.5, 109.0, 110.5, 112.5, 22.0))]
    if a1:
        # T1: the rail runs to L 77, the nose from there to the lip (L 12, H 115 less the parallax)
        top = [(221.0, roof(WR - 0.5, 109.0, 139.0, 150.0, 17.0)), (72.0, roof(WR - 0.5, 109.0, 139.0, 150.0, 17.0)),
               (45.0, roof(WR - 0.5, 109.0, 127.0, 135.0, 18.0)), (20.0, roof(WR - 0.5, 109.0, 117.0, 122.0, 19.0)),
               (4.0, roof(WR - 0.5, 109.0, 110.5, 113.0, 22.0))]
    loft(b, top)
    rail_top(b, 213.0, 74.0 if a1 else 62.0)
    # the flip-up iron sights (user, 2026-12-14: "M250 should have an iron sight too. where is it?"). Only B1, the
    # Army's 2022 photo, has them (A1 and T1 show bare rails), both folded: bases 27 mm long, the rear's 30-57 mm
    # ahead of the rear rail's rear end, the front's 15-42 mm behind the forearm rail's front end (B1's own L: 448-475
    # and 10-37; its rails end 30 mm / 67 mm off this frame's, so placed from the rail ends). Built UP here
    # (flip_sights.py); no photo shows them up: 30 mm over the rail's face and the leaf shapes are GUESSES after
    # SIG's flip-ups. The folded states are made from this body
    def sl(outline, **kw):
        return slab(b, outline, **kw)
    front = (74.0 if a1 else 62.0) + 15.0
    SIGHTS[name] = {"rear": flip_sights.build(sl, 475.0, RAIL_FACE, RAIL_FACE + 32.0, "rear", base=8.5, length=27.0,
                                              leaf=1.6),
                    "front": flip_sights.build(sl, front, RAIL_FACE, RAIL_FACE + 30.0, "front", base=8.5,
                                               length=27.0)}
    slab(b, HINGE_BLOCK, half=2.2, bevel=0.8, res=0, mat="tan", x0=-(WR + 0.9))
    # trigger housing, guard, trigger, grip, selector
    slab(b, LOWER_A1 if a1 else LOWER, half=WL, bevel=2.0, res=1, mat="tan")
    slab(b, GUARD_A1 if a1 else GUARD, holes=[GUARD_A1_WINDOW if a1 else GUARD_WINDOW], half=9.0, bevel=1.6, res=1,
         mat="tan")
    slab(b, TRIGGER, half=3.4, bevel=0.7, res=1, mat="black")
    slab(b, GRIP, half=WG, bevel=6.0, res=3, mat="grip")
    for side in (1, -1):
        slab(b, SELECTOR, half=1.8, bevel=0.6, res=0, mat="black", x0=side * (WL + 1.4))
        disc_x(b, 506.0, 42.0, 4.4, side * (WL - 1.0), side * (WL + 2.6), mat="black")
        # QD sockets at the rear plate (A1: a black ring at L 564, H 92)
        disc_x(b, 564.0, 92.0, 6.4, side * (WR - 1.0), side * (WR + 1.2), mat="black")
    slab(b, [(338.0, 119.0), (338.0, 114.5), (257.0, 114.5), (257.0, 119.0)], half=3.2, bevel=0.8, res=0, mat="black",
         x0=WR + 1.6)                                       # the feed tray's lip under the mouth (left: a2, a1_001)
    # hanger and latch, dust cover, bipod head
    slab(b, HANGER, half=21.0, bevel=2.0, res=1, mat="tan")
    slab(b, LATCH, half=1.6, bevel=0.5, res=0, mat="black", x0=-22.0)
    slab(b, DUST, half=1.6, bevel=0.5, res=0, mat="black", x0=-(WR + 0.6))
    slab(b, HEAD, half=15.0, bevel=3.0, res=2, mat="black")
    disc_x(b, BIPOD_PIVOT[0], BIPOD_PIVOT[1], 6.0, -17.5, 17.5, mat="black")
    # the stock's tube (hidden while the M250's stock is in; the M250A1's stands out on it)
    if a1:
        lathe_y(b, STOCK_O[1], [(556.0, 0.0), (556.0, 16.0), (700.0, 16.0), (700.0, 0.0)], seg=18, mat="tan")
        lathe_y(b, STOCK_O[1], [(562.0, 0.0), (562.0, 19.0), (577.0, 19.0), (577.0, 0.0)], seg=18, mat="tan")
        # T1: the side rail on the forearm (ten bars, L 183-83, H 62.6-84.6) in place of the slanted cuts; the right
        # one is seen, the left is mirrored (a guess)
        for side in (1, -1):
            rail_side(b, 183.0, 83.0, 62.6, 84.6, side, WR - 1.0)
        # the tripod lugs: a black block with four bolts under the forearm and a ring lug, another under the
        # receiver's front (T1: L 137-52 / H 36.5-51 and L 377-360)
        slab(b, [(137.0, 47.0), (137.0, 40.5), (131.0, 36.5), (58.0, 36.5), (52.0, 40.5), (52.0, 47.0)], half=13.0,
             bevel=1.5, res=1, mat="black")
        for L in (124.0, 106.0, 84.0, 66.0):
            disc_x(b, L, 42.0, 4.2, -15.5, 15.5, seg=6, mat="black")
        slab(b, circle(71.0, 27.0, 10.5, 16) + [], holes=[circle(71.0, 27.0, 5.0, 12)], half=5.0, bevel=1.0, res=0,
             mat="black")
        slab(b, [(63.0, 38.0), (79.0, 38.0), (78.0, 30.0), (64.0, 30.0)], half=5.0, bevel=0.6, res=0, mat="black")
        slab(b, [(380.0, 47.0), (377.0, 40.0), (372.0, 31.0), (364.0, 31.0), (358.0, 40.0), (356.0, 47.0)],
             holes=[circle(368.0, 37.0, 3.6, 12)], half=5.0, bevel=1.0, res=0, mat="black")
        # the barrel handle (T1, AR1): a collar on the barrel in the forearm's window, an arm up to the right, the
        # ribbed grip lying along the top cover's right shoulder (L 166-55, 25 mm thick)
        lathe_y(b, BORE, [(192.0, 0.0), (192.0, 17.0), (170.0, 17.0), (170.0, 0.0)], seg=18, mat="black")
        rod(b, G(181.0, 112.0, -10.0), G(176.0, 139.0, -22.0), 6.5, mat="black", over=2.0)
        rod(b, G(178.0, 139.0, -22.0), G(55.0, 136.0, -24.0), 12.5, seg=14, mat="black",
            profile=[(0.0, 9.0), (0.08, 9.0), (0.1, 13.4), (0.13, 12.4), (0.93, 12.0), (0.97, 14.0), (1.0, 13.2)])
    else:
        lathe_y(b, STOCK_O[1], [(540.0, 0.0), (540.0, 14.0), (650.0, 14.0), (650.0, 0.0)], seg=16, mat="tan")
    ob = b.to_object(name)
    return join(ob, [_barrel(a1)])


def _barrel(a1):
    b = kit.Builder()
    hob = barrel_parts(b, a1)
    return join(b.to_object("barrel"), [hob])


def build_bolt(name):
    """The charging handle on the left: a folding bar on its slide (a2, a1_001; its place is read by eye)."""
    b = kit.Builder()
    slab(b, [(338.0, 77.0), (338.0, 68.0), (300.0, 68.0), (296.0, 72.5), (300.0, 77.0)], half=2.2, bevel=0.6, res=0,
         mat="black", x0=WR + 1.6)
    slab(b, [(312.0, 78.5), (312.0, 66.5), (300.0, 66.5), (300.0, 78.5)], half=7.0, bevel=1.5, res=1, mat="tan",
         x0=WR + 9.0)
    return b.to_object(name)


def build_cover(name):
    """The feed cover, modelled closed, origin moved to the hinge rod on the right (HINGE at x -WR - 1)."""
    b = kit.Builder()
    ring = roof(WR, 139.0, 142.5, 150.0, 17.0)
    loft(b, [(431.2, ring), (220.5, ring)])
    rail_top(b, 429.0, 222.0)
    # its right flank down to the hinge (A1: L 366-221, H 108-141), the strip behind it
    slab(b, [(366.0, 142.0), (366.0, 112.0), (361.0, 108.0), (226.0, 108.0), (221.0, 112.0), (221.0, 142.0)],
         half=1.8, bevel=0.6, res=0, mat="tan", x0=-(WR + 0.4))
    rod(b, G(390.0, HINGE[1], -(WR + 1.2)), G(214.0, HINGE[1], -(WR + 1.2)), 2.2, mat="steel")
    # the feed mechanism under it (seen with the cover open, a1_001): a black block
    slab(b, [(424.0, 141.0), (424.0, 131.0), (228.0, 131.0), (228.0, 141.0)], half=19.0, bevel=1.5, res=0,
         mat="black")
    return shift(b.to_object(name), HINGE + (-(WR + 1.2),))


def leg(b, side, deployed, a1):
    """One bipod leg, hung from the head's pivot. M250 (A1, a2): a box-section leg 14 x 9 mm with a black catch at
    its middle and a black cleated foot; M250A1 (T1): a round ribbed leg with a black top and a padded foot. Built
    hanging plumb, then splayed outwards (deployed; pass 5's front view had them crossing: the turn's sign) or swung
    back flat against the handguard's underside (folded, as B1; its top 0.5 mm into the handguard)."""
    pv = Vector(G(BIPOD_PIVOT[0], BIPOD_PIVOT[1], side * 13.0))
    if deployed:
        xf = Matrix.Translation(pv) @ Matrix.Rotation(math.radians(-side * 19.0), 4, 'Y') @ Matrix.Translation(-pv)
    else:
        xf = (Matrix.Translation(pv + Vector((0, 0, 7.0))) @ Matrix.Rotation(math.radians(-90.0), 4, 'X')
              @ Matrix.Translation(-pv))
    z0 = pv.z
    if a1:
        b.lathe("z", (pv.x, pv.y, 0), [(z0 + 6, 0.0), (z0 + 6, 6.0), (z0 - 14, 6.0), (z0 - 14, 7.0), (z0 - 150, 7.0),
                                       (z0 - 150, 0.0)], seg=12, mat="tan", xf=xf)
        b.lathe("z", (pv.x, pv.y, 0), [(z0 - 146, 0.0), (z0 - 146, 6.0), (z0 - 160, 8.0), (z0 - 170, 8.0),
                                       (z0 - 172, 0.0)], seg=10, mat="black", xf=xf)
        b.box(pv.x - 6.5, pv.x + 6.5, pv.y - 9.0, pv.y + 9.0, z0 - 24.0, z0 + 8.0, mat="black", bevel=1.5, xf=xf)
    else:
        b.box(pv.x - 4.5, pv.x + 4.5, pv.y - 7.0, pv.y + 7.0, z0 - 150.0, z0 + 6.0, mat="tan", bevel=1.2, xf=xf)
        b.box(pv.x - 5.6, pv.x + 5.6, pv.y - 8.0, pv.y + 8.0, z0 - 92.0, z0 - 76.0, mat="black", bevel=1.0, xf=xf)
        b.box(pv.x - 5.4, pv.x + 5.4, pv.y - 8.0, pv.y + 8.0, z0 - 172.0, z0 - 146.0, mat="black", bevel=1.5, xf=xf)
        b.box(pv.x - 5.0, pv.x + 5.0, pv.y - 8.5, pv.y + 8.5, z0 - 16.0, z0 + 8.0, mat="black", bevel=1.5, xf=xf)


def build_bipod(name, deployed, a1):
    """In the gun's space. Deployed: the legs hang plumb in the side view (A1), splayed 19 degrees (a2; the angle
    is a guess). Folded: back along the handguard's underside (B1)."""
    b = kit.Builder()
    for side in (1, -1):
        leg(b, side, deployed, a1)
    return b.to_object(name)


def build_stock(name, a1):
    """Modelled where its photo has it, origin moved to STOCK_O."""
    b = kit.Builder()
    if a1:
        slab(b, STOCK_A1, holes=[STOCK_A1_WINDOW, STOCK_A1_SLOT], half=WS, bevel=4.0, res=2, mat="poly")
        slab(b, PAD_A1, half=WS + 1.0, bevel=3.0, res=2, mat="pad")
        slab(b, STOCK_A1_LEVER, half=6.0, bevel=1.0, res=0, mat="poly")
        for side in (1, -1):
            disc_x(b, 777.0, 85.0, 6.2, side * (WS - 1.0), side * (WS + 1.0), mat="black")
    else:
        slab(b, STOCK, holes=[STOCK_SLOT], half=WS, bevel=4.0, res=2, mat="poly")
        slab(b, PAD, half=WS + 1.0, bevel=3.0, res=2, mat="pad")
        for side in (1, -1):
            slab(b, STOCK_LEVER, half=1.6, bevel=0.5, res=0, mat="poly", x0=side * (WS + 0.6))
    return shift(b.to_object(name), STOCK_O)


# ---------------------------------------------------------------------------------------------- pouches and belt
def round_parts(b, x, H, dL=0.0):
    """A 6.8x51mm round (case 51.2, round 71.8, .308's head: rim 12.0, shoulder 11.5, neck 7.9, bullet 7.04), its
    base at BELT_L[0] + dL, with a black link over the case's middle (search/xm250_100_round_pouch_belt_6_8/08.jpg)."""
    Lb = BELT_L[0] + dL

    def lat(prof, mat):
        b.lathe("y", (x, 0, H - H0), [(L0 - (Lb - t), r) for t, r in prof], seg=10, mat=mat, phase=0.5)

    lat([(0.0, 0.0), (0.0, 5.4), (0.9, 6.0), (1.5, 6.0), (1.9, 5.2), (3.0, 5.2), (3.6, 5.95), (9.0, 5.95), (9.0, 0.0)],
        "bright")                                           # the hybrid case's steel head
    lat([(9.0, 0.0), (9.0, 5.95), (39.6, 5.75), (43.5, 3.95), (51.2, 3.95), (51.2, 0.0)], "brass")
    lat([(51.2, 0.0), (51.2, 3.52), (57.0, 3.5), (64.0, 2.5), (69.0, 1.3), (71.8, 0.4), (71.8, 0.0)], "copper")
    lat([(14.0, 0.0), (14.0, 6.7), (35.0, 6.7), (35.0, 0.0)], "black")


# (x, H, dL) of each round's axis (A2, the user's sheet): one round on the tray, then a plumb column down the gun's
# left side, a link's pitch (14.7 mm) apart, into the mouth in the pouch's top; the last one stands half in it
BELT = [(22.0, 130.0, 0.0)] + [(WR + 8.5 + 0.5 * i, 119.0 - 14.7 * i, 0.0) for i in range(8)]
MOUTH_X = WR + 12.0                   # the mouth's middle in the pouch's top, under the column


def build_round(i):
    b = kit.Builder()
    x, H, dL = BELT[i]
    round_parts(b, x, H, dL)
    if i > 0:                                               # the link's tab towards the round before it
        xp, Hp, dLp = BELT[i - 1]
        Lb = BELT_L[0] + (dL + dLp) / 2.0
        m = ((x + xp) / 2.0, (H + Hp) / 2.0)
        rod(b, G(BELT_L[0] + dL - 24.0, H, x), G(Lb - 24.0, m[1], m[0]), 3.2, seg=6, mat="black", over=1.0)
    return b.to_object("68x51_M250_%d" % (i + 1))


def build_pouch(name, depth, along, across):
    """SIG's soft belt pouch, hung shut under the hanger (docs/post93_m250_pouch.png, docs/m250_coverage.md "Pouch";
    user, 2026-12-14: "i don't agree with the models of the M250 mags", "the bullets don't even go in the pouch", "I
    don't like the M250 alignment with its mag and belt feed"). A box ACROSS the gun, short along it, its top
    (POUCH_TOP) at the hanger's underside; the belt drops plumb into a mouth in the top beside the gun's left wall.
    - A1 (the Army's M250, right side, 9 px a mm): an END, 96 mm along the gun (L 236-332), bottom at H -125 with a
      folded panel; a webbing sleeve (L 257-294, H -43 to -96) holding a black spring tongue (H -11 to -112, a window
      at its foot). A1's pouch is empty, open and hung the other way round: A2 has that end at the gun's LEFT.
    - A2 (the 2022 gun from the front left, belt in, the small pouch): seven rounds between the tray and the pouch's
      top, a black guide plate standing on the top outboard of them, the strap with its sewn loop and snap across the
      FRONT face, the velcro flap stitched with an X round the front left corner.
    - exh04 / exh07 (defensa.com, SIG's display): the rigid black top plate screwed down round its edge, the taped
      rim; plan about 1.8 : 1.
    `across` is NOT measured (no photo square on the front face): 1.8 x 96 from SIG's display pouch."""
    b = kit.Builder()
    W = across / 2.0
    top, bot = POUCH_TOP, POUCH_TOP - depth
    La, Lb = BOX_O[0] - along / 2.0, BOX_O[0] + along / 2.0   # front, rear
    body = [(La + 0.5, top), (Lb - 0.5, top), (Lb + 0.8, top - depth * 0.4), (Lb, bot + 7.0), (Lb - 4.0, bot),
            (La + 4.0, bot), (La, bot + 7.0), (La - 0.8, top - depth * 0.4)]
    slab(b, body, half=W, bevel=6.0, res=2, mat="pouch")
    slab(b, [(La - 0.2, top - 4.5), (La - 0.2, top + 1.0), (Lb + 0.2, top + 1.0), (Lb + 0.2, top - 4.5)], half=W + 0.6,
         bevel=1.5, res=1, mat="web")                       # the taped rim
    slab(b, [(La + 2.0, bot + 4.0), (Lb - 2.0, bot + 4.0), (Lb - 3.0, bot - 2.5), (La + 3.0, bot - 2.5)], half=W - 1.0,
         bevel=2.5, res=1, mat="pouch")                     # the folded bottom panel
    slab(b, [(La + 6.0, top - 1.0), (La + 6.0, top + 1.8), (Lb - 6.0, top + 1.8), (Lb - 6.0, top - 1.0)], half=W - 5.0,
         bevel=0.8, res=1, mat="black")                     # the rigid top plate, up against the hanger
    g, f = depth / 143.0, along / 96.0
    sl = lambda L: BOX_O[0] + (L - 284.0) * f
    # the mouth in the top, under the belt: a raised black frame, and the guide plate standing outboard of it (A2)
    ma, mb = max(BELT_L[1] - 3.0, La + 7.0), min(BELT_L[0] + 3.0, Lb - 7.0)
    for x0, half in ((MOUTH_X - 9.0, 1.2), (MOUTH_X + 9.0, 1.2)):
        slab(b, [(ma, top), (ma, top + 4.0), (mb, top + 4.0), (mb, top)], half=half, bevel=0.4, res=0, mat="black",
             x0=x0)
    for Lc in (ma + 1.2, mb - 1.2):
        slab(b, [(Lc - 1.2, top), (Lc - 1.2, top + 4.0), (Lc + 1.2, top + 4.0), (Lc + 1.2, top)], half=9.0, bevel=0.4,
             res=0, mat="black", x0=MOUTH_X)
    slab(b, [(ma + 4.0, top - 2.0), (ma + 4.0, top + 16.0), (ma + 12.0, top + 22.0), (mb - 12.0, top + 22.0),
             (mb - 4.0, top + 16.0), (mb - 4.0, top - 2.0)], half=1.2, bevel=0.4, res=1, mat="black", x0=MOUTH_X + 11.4)
    # LEFT end (+x): the webbing sleeve and the spring tongue in it (A1)
    slab(b, [(sl(257.5), bot + 82.0 * g), (sl(257.5), bot + 29.0 * g), (sl(294.0), bot + 29.0 * g),
             (sl(294.0), bot + 82.0 * g)], half=1.2, bevel=0.5, res=0, mat="web", x0=W + 1.0)
    tongue = [(sl(268.0), bot + 114.0 * g), (sl(268.0), bot + 13.0), (sl(270.0), bot + 11.0), (sl(282.0), bot + 11.0),
              (sl(284.0), bot + 13.0), (sl(284.0), bot + 114.0 * g)]
    win = [(sl(270.5), bot + 15.0), (sl(270.5), bot + 23.0), (sl(281.5), bot + 23.0), (sl(281.5), bot + 15.0)]
    slab(b, tongue, holes=[win], half=0.55, bevel=0.2, res=0, mat="black", x0=W + 0.3)
    # the velcro flap with its X over the left end's front corner: on the end and onto the front face
    hf = top - depth * 0.35
    slab(b, [(La - 0.6, hf), (La - 0.6, bot + 3.0), (sl(255.0), bot + 3.0), (sl(255.0), hf)], half=1.4, bevel=0.6,
         res=0, mat="web", x0=W + 0.6)
    slab(b, [(La - 2.0, hf), (La - 2.0, bot + 3.0), (La + 0.6, bot + 3.0), (La + 0.6, hf)], half=11.0, bevel=0.6,
         res=0, mat="web", x0=W - 10.0)
    # FRONT face (L = La): the strap from a sewn loop near the right end to the flap, the snap on it
    hm = top - depth * 0.5
    slab(b, [(La - 1.6, hm - 7.0), (La - 1.6, hm + 7.0), (La + 0.4, hm + 7.0), (La + 0.4, hm - 7.0)],
         half=(W - 14.0) / 2.0 + W * 0.35, bevel=0.5, res=0, mat="web", x0=W * 0.15)
    slab(b, [(La - 2.2, hm - 16.0), (La - 2.2, hm + 16.0), (La + 0.4, hm + 16.0), (La + 0.4, hm - 16.0)], half=4.0,
         bevel=0.6, res=0, mat="web", x0=-W * 0.62)
    b.lathe("y", (W * 0.1, L0 - (La - 1.6), hm - H0), [(0.0, 0.0), (0.0, 5.2), (-1.6, 5.2), (-2.6, 3.8), (-2.8, 0.0)],
            seg=14, mat="pouch")
    # RIGHT end (-x): the carrying handle, a webbing strap from the rim down the end, sewn at both ends
    slab(b, [(BOX_O[0] - 13.0, top + 1.0), (BOX_O[0] - 13.0, bot + 6.0), (BOX_O[0] + 13.0, bot + 6.0),
             (BOX_O[0] + 13.0, top + 1.0)], half=1.6, bevel=0.6, res=0, mat="web", x0=-(W + 1.2))
    return shift(b.to_object(name), BOX_O)


# ---------------------------------------------------------------------------------------------- painting
# A1's colours a step lighter (the workbench and the game both crush dark tones): anodised coyote, the stock's and
# the grip's polymers, black parts, the barrel's phosphate
BASE = {"tan": (140, 113, 88), "poly": (132, 114, 90), "grip": (106, 77, 51), "black": (36, 36, 38),
        "steel": (62, 62, 64), "bright": (186, 187, 182), "pouch": (192, 154, 100), "brass": (178, 142, 74),
        "copper": (162, 100, 64), "pad": (64, 66, 68), "web": (170, 138, 92)}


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


def slanted(L, H, La, Lb, Ha, Hb, lean):
    """Inside a parallelogram: L from La to Lb at Ha, shifted by `lean` at Hb."""
    t = (H - Ha) / (Hb - Ha)
    return (H >= Ha) & (H <= Hb) & (L <= La + lean * t) & (L >= Lb + lean * t)


def inside(L, H, poly):
    """Inside a polygon [(L, H)] (even-odd), for arrays."""
    out = np.zeros(L.shape, bool)
    for (La, Ha), (Lb, Hb) in zip(poly, poly[1:] + poly[:1]):
        if Ha == Hb:
            continue
        cross = ((Ha > H) != (Hb > H)) & (L < La + (H - Ha) * (Lb - La) / (Hb - Ha))
        out ^= cross
    return out


def paint(maps, kind, a1):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    if kind == "stock":
        L, H = L + (STOCK_O[0] - L0), H + (STOCK_O[1] - H0)
    elif kind == "cover":
        L, H, x = L + (HINGE[0] - L0), H + (HINGE[1] - H0), x - (WR + 1.2)
    elif kind.startswith("box"):
        L, H = L + (BOX_O[0] - L0), H + (BOX_O[1] - H0)
    side = np.abs(n[..., 0]) > 0.6
    right = side & (x < 0)
    left = side & (x > 0)
    up = n[..., 2] > 0.6
    tan = mat == MATS.index("tan")
    DARK, SHADE = 14.0, 0.8
    if kind == "body":
        wall = tan & side & (np.abs(x) > WR - 3.5)
        # rivets, both sides
        for rL, rH in RIVETS_TOP + RIVETS_BOTTOM + [(55.3, 82.0)]:
            d = np.hypot(L - rL, H - rH)
            col[wall & (d < 3.9)] = 60
            col[wall & (d < 3.0)] = BASE["bright"]
        for rL in (224.0, 206.0):                           # the hinge block's two
            d = np.hypot(L - rL, H - 127.0)
            col[tan & right & (d < 4.4)] = 60
            col[tan & right & (d < 3.2)] = BASE["bright"]
        low = tan & side & (np.abs(x) > WL - 3.0) & (np.abs(x) < WL + 1.0) & (H < 50.0)
        for pL, pH, r in ((487.0, 48.7, 1.8), (452.0, 51.0, 1.8), (461.0, 34.0, 2.0), (474.0, 41.0, 1.8),
                          (484.0, 33.0, 1.8), (421.7, 32.6, 2.2), (409.7, 46.5, 2.6)):
            col[low & (np.hypot(L - pL, H - pH) < r)] = 40
        d = np.hypot(L - 390.0, H - 50.5)                   # the takedown pin's head at the housing's front
        col[wall & (d < 5.6)] = 58
        col[wall & (d < 2.6)] = BASE["bright"]
        col[wall & (L > 5.0) & (L < 45.0) & (H < 89.6) & (H > 89.6 - (45.0 - L) * 0.09)] = 40     # the nose's tab
        # the charging slot's black band along both sides, the rear plate's screws
        col[wall & (H > 67.5) & (H < 77.5) & (L > 346.0) & (L < 562.0)] = 20
        col[wall & kit.rounded_rect(L, H, 402.6, 431.0, 66.2, 78.7, 2.0)] = 20
        for sH in (126.0, 109.0):
            col[wall & (np.hypot(L - 560.0, H - sH) < 4.0)] = 30
        # the receiver's seam (A1: from the rear plate down and forward)
        seam = [(537.0, 132.0), (532.0, 103.0), (500.0, 86.0), (463.0, 85.0), (463.0, 60.0), (455.0, 58.0),
                (395.0, 55.0)]
        for (La, Ha), (Lb, Hb) in zip(seam, seam[1:]):
            t = np.clip(((L - La) * (Lb - La) + (H - Ha) * (Hb - Ha)) / ((Lb - La) ** 2 + (Hb - Ha) ** 2), 0, 1)
            col[wall & right & (np.hypot(L - La - t * (Lb - La), H - Ha - t * (Hb - Ha)) < 0.55)] *= 0.45
        # right: the ejection port over the dust cover; left: the feed mouth under the cover, the belt's way in
        col[wall & right & kit.rounded_rect(L, H, 240.0, 345.0, 81.0, 100.0, 3.0)] = DARK
        col[wall & left & kit.rounded_rect(L, H, 258.0, 337.0, 118.0, 139.5, 2.0)] = DARK
        # the deck under the feed cover (the tray)
        col[tan & up & (L > 222.0) & (L < 429.0) & (H > 138.0) & (H < 141.5)] = 26
        # forearm, lower half: three M-LOK slots at the bore's height, both sides
        if not a1:
            for La in (90.0, 50.0, 10.0):
                col[wall & kit.rounded_rect(L, H, La, La + 32.0, 97.0, 104.0, 3.0)] = DARK
        if a1:
            # T1: no M-LOK row; a notch in the top cover's lower edge
            col[wall & kit.rounded_rect(L, H, 82.0, 100.0, 96.0, 104.0, 1.0)] = DARK
            # T1: holes ahead of the side rail
            for hL, hH, r in ((57.0, 78.0, 4.0), (43.0, 75.0, 2.6), (39.0, 57.0, 2.6), (190.0, 75.0, 3.2)):
                col[wall & (np.hypot(L - hL, H - hH) < r)] = DARK
        else:
            # seven slanted cuts (H 78.5-89, L 60-200) over a long sunk panel (H 57-74, L 65-215)
            for i in range(7):
                col[wall & slanted(L, H, 86.0 + 19.5 * i, 72.0 + 19.5 * i, 78.5, 89.0, -14.0)] = DARK
            col[wall & kit.rounded_rect(L, H, 65.0, 215.0, 57.0, 74.0, 6.0)] *= SHADE
        # forearm, top cover (above the split at H 109): the window on the barrel nut, the slots
        cov = tan & side & (H > 109.0) & (L < 216.0)
        col[tan & side & (L < 216.0) & (L > 2.0) & (np.abs(H - 110.3) < 0.6)] *= 0.5
        if a1:
            col[cov & kit.rounded_rect(L, H, 150.0, 196.0, 112.0, 141.0, 3.0)] = DARK
            for La in (108.7, 68.0, 28.0):
                col[cov & kit.rounded_rect(L, H, La, La + 31.5, 113.0, 119.5, 3.0)] = DARK
        else:
            # pass 2 (p1_front): a rectangle L 131-195 up to H 123, its front edge slanting back to L 150 at H 140
            win = cov & (L < 195.0) & (H > 112.0) & (H < 140.0) & (L > 131.0 + np.clip(H - 123.0, 0, 99) * 1.12)
            col[win] = DARK
            col[win & (H < 124.0) & (L > 150.0)] = 58      # the barrel nut in the window
            for La in (102.0, 71.0, 40.0):                  # diamonds under the rail, slots under them
                col[cov & slanted(L, H, La + 22.0, La, 128.0, 138.0, 9.0)] = DARK
            for La, Lb in ((108.0, 124.0), (68.0, 100.0), (28.0, 60.0)):
                col[cov & kit.rounded_rect(L, H, La, Lb, 119.0, 125.0, 2.5)] = DARK
        # the left forearm's QD socket (a2)
        d = np.hypot(L - 130.0, H - 100.0)
        col[wall & left & (d < 6.5)] = 30
        col[wall & left & (d < 3.5)] = DARK
        # grip: chequered panels; the maker's mark is left out
        g = (mat == MATS.index("grip")) & side & (H < -5.0) & (H > -66.0)
        st = (np.mod((L + H) / 2.2, 2.0) < 1.0) ^ (np.mod((L - H) / 2.2, 2.0) < 1.0)
        col[g & st] *= 0.84
        # the bore
        steel = mat == MATS.index("steel")
        col[steel & (n[..., 1] > 0.6) & (L < -100.0) & (np.hypot(x, H - BORE) < 5.4)] = 6
        if a1:                                              # the barrel handle's ribs
            blk = mat == MATS.index("black")
            ribs = blk & (L > 60.0) & (L < 160.0) & (H > 120.0) & (np.mod(L, 4.4) < 1.6)
            col[ribs] *= 0.55
    elif kind == "cover":
        # the right flank's window on the feed pawls (A1: L 285-335, H 112-135), the hinge strip's pin
        fl = tan & side & (x < -(WR - 2.0))
        col[fl & kit.rounded_rect(L, H, 285.0, 336.0, 113.0, 134.0, 3.0)] = DARK
        col[fl & kit.rounded_rect(L, H, 292.0, 328.0, 113.0, 121.0, 1.0)] = 150          # the pawls' bright steel
        for sL in (258.0, 227.0, 398.0):
            col[fl & (np.hypot(L - sL, H - 137.0) < 2.6)] = 30
    elif kind == "stock":
        poly = mat == MATS.index("poly")
        if a1:
            col[poly & side & kit.rounded_rect(L, H, 668.0, 696.0, 106.0, 109.0, 1.0)] *= SHADE
            col[poly & side & kit.rounded_rect(L, H, 768.0, 796.0, 106.0, 109.0, 1.0)] *= SHADE
            col[poly & side & (np.abs(H - 100.0) < 0.6) & (L > 700.0) & (L < 812.0)] *= 0.6
        else:
            # the sunk frame under the cheek piece (A1: H 60-98, L 580-680), the latch's slot
            rec = inside(L, H, [(698.0, 96.0), (580.0, 96.0), (578.0, 91.0), (595.0, 80.0), (659.0, 70.0), (676.0, 55.0),
                                (690.0, 39.0), (698.0, 39.0)])
            col[poly & side & rec] *= SHADE
            col[poly & side & (np.abs(H - 99.5) < 0.6) & (L > 574.0) & (L < 700.0)] *= 0.6
        pad = mat == MATS.index("pad")
        col[pad & (np.mod(H, 5.0) < 1.4) & (n[..., 1] < -0.3)] *= 0.7       # the butt's ribs
    elif kind.startswith("box"):
        fab = (mat == MATS.index("pouch")) | (mat == MATS.index("web"))
        web = mat == MATS.index("web")
        blk = mat == MATS.index("black")
        weave = (np.mod(L, 1.4) < 0.7) ^ (np.mod(H + x, 1.4) < 0.7)
        col[fab & weave] *= 0.93
        col[web & (np.mod(H + L, 2.2) < 0.9)] *= 0.9                       # the webbing's ribs
        # stitch lines: a dashed seam 3 mm inside every edge of the body and the panels (A1, A2)
        dash = np.mod(L + H + x, 4.0) < 2.2
        col[fab & dash & (np.abs(H - (POUCH_TOP - 7.0)) < 0.45)] *= 0.62
        col[fab & dash & side & ((np.abs(L - (BOX_O[0] - 44.0)) < 0.45) | (np.abs(L - (BOX_O[0] + 44.0)) < 0.45))] *= 0.62
        along, depth, across = POUCHES[kind]
        La = BOX_O[0] - along / 2.0
        fa, fb = La, La + along * 0.2                       # the belt end's flap: its X, corner to corner
        ha, hb = POUCH_TOP - depth * 0.35, POUCH_TOP - depth + 3.0
        u, v = (L - fa) / (fb - fa), (H - ha) / (hb - ha)
        inflap = web & (n[..., 0] > 0.6) & (u > 0.06) & (u < 0.94) & (v > 0.06) & (v < 0.94)
        col[inflap & ((np.abs(u - v) < 0.025) | (np.abs(u + v - 1.0) < 0.025))] *= 0.55
        col[inflap & ((np.abs(u - 0.06) < 0.02) | (np.abs(u - 0.94) < 0.02) | (np.abs(v - 0.06) < 0.02)
                      | (np.abs(v - 0.94) < 0.02))] *= 0.6
        # the snap's cap, the screws round the top plate
        col[blk & up & (np.mod(np.round((L - BOX_O[0] + 38.0) / 15.2), 1) == 0)
            & (np.hypot(np.abs(x) - 33.5, np.mod(L - BOX_O[0] + 38.0 + 7.6, 15.2) - 7.6) < 1.8)] = 70
        col[blk & up & (np.abs(np.abs(L - BOX_O[0]) - 40.0) < 1.8) & (np.mod(x + 30.0, 20.0) < 3.6)] = 70
    col = common(maps, col)
    return np.clip(col, 0, 255)


def texture(objects, kinds, size, path, a1=False):
    bake = max(size * 2, kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, kind in zip(objects, kinds):
        maps = kit.bake_maps(ob, [ob], bake)
        c = paint(maps, kind, a1)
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


def gun_points(name):
    g = GUNS[name]
    a1 = name == "M250A1"
    so = gp(*STOCK_O)
    out_mm = g["stock_travel"] - g["stock_photo"]            # from the photo's place to fully out
    in_mm = -g["stock_photo"]
    pts = {
        "muzzle": {"offset": gp(g["muzzle"], BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(g["canon"], BORE), "rotate": ZERO},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        "box": {"offset": gp(*BOX_O), "rotate": ZERO},
        "cover": {"offset": gp(HINGE[0], HINGE[1], -(WR + 1.2)), "rotate": ZERO},
        "cover_open": {"offset": gp(HINGE[0], HINGE[1], -(WR + 1.2)), "rotate": [0.0, -COVER_OPEN, 0.0]},
        "bipod_folded": {"offset": ZERO, "rotate": ZERO},
        "bipod_deployed": {"offset": ZERO, "rotate": ZERO},
        "belt": {"offset": ZERO, "rotate": ZERO},
        # GoM's optics on the feed cover's rail (A1's XM157 stands there) and on the rear rail: 4.5 mm over the
        # mounting face, as the Mk 14's and the SCARs' points
        "scope": {"offset": gp(325.0, RAIL_FACE + 4.5), "rotate": ZERO},
        "rail_up": {"offset": gp(330.0, RAIL_FACE + 4.5), "rotate": ZERO},
        "rail_rear": {"offset": gp(482.0, RAIL_FACE + 4.5), "rotate": ZERO},
        "rail_front": {"offset": gp(140.0, RAIL_FACE + 4.5), "rotate": ZERO},
        # under the forearm: no rail on the M250 (flat, M-LOK); the M250A1's lug block is in the way from L 137
        "foregrip": {"offset": gp(170.0 if a1 else 150.0, 45.5), "rotate": ZERO},
        # the forearm's sides at the bore's height (M-LOK row): left light, right laser, the Mk 14's offsets
        "light_left": {"offset": [round(WR * K + 0.0033, 4), gp(66.0, 0)[1], gp(0, 100.5)[2]], "rotate": ZERO},
        "laser_right": {"offset": [round(-WR * K - 0.0036, 4), gp(66.0, 0)[1], round(gp(0, 100.5)[2] - 0.0008, 4)],
                        "rotate": ZERO},
        "stock": {"offset": [so[0], round(so[1] - out_mm * K, 4), so[2]], "rotate": ZERO},
        "stock_folded": {"offset": [so[0], round(so[1] - in_mm * K, 4), so[2]], "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }
    if a1:
        pts["carry_handle"] = {"offset": gp(110.0, 137.0, -23.0), "rotate": ZERO}
    return pts


def points(bounds):
    out = {name: gun_points(name) for name in GUNS}
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "canon": "the flash hider's rear shoulder on the bore: the SLX can's rear face sits 3 mm behind it and the "
                 "can is drawn over the hider from here",
        "cover": "<GUN>_COVER, origin on its hinge rod along the gun's right side; `cover_open` turns it %.0f "
                 "degrees about the gun's long axis, up and over to the right" % COVER_OPEN,
        "stock": "<GUN>_STOCK, origin at the receiver's rear face on the tube's axis; `stock` fully out, "
                 "`stock_folded` fully in (M250: photographed in, travel a guess; M250A1: photographed out)",
        "box": "68x51Box100_M250 / 68x51Box50_M250, origin at the top's middle under the hanger",
        "belt": "68x51_M250_1..9 and both bipods are modelled in the gun's space (zero points); round 1 lies in "
                "the tray, 9 at the pouch's mouth",
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K, "half_width_mm": WR,
                      "stock_origin_mm": list(STOCK_O), "hinge_mm": list(HINGE), "box_origin_mm": list(BOX_O),
                      "guns": GUNS, "suppressor_mm": {"length": 183.0, "diameter": 43.6, "collar": 50.0,
                                                      "rear_face_L": -168.0, "front_face_L": -351.0},
                      "photos": {"M250": {"key": "m250", "file": "references/m250/a1_level.png", "x0": 2548.0,
                                          "y0": 609.5, "s": 3.42, "size": [3780, 1549]},
                                 "M250A1": {"key": "m250a1", "file": "references/m250/t1_rectified.png",
                                            "x0": 1800.0, "y0": 225.0, "s": 2.5, "size": [2300, 825]}}}
    out["_bounds"] = bounds
    return out


def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.seed = 0
    sc.cycles.use_denoising = False
    sc.render.bake.margin = 0
    sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0, 0, 0)


def build_gun(name):
    a1 = name == "M250A1"
    scene()
    parts = [build_body(name + "_BODY", a1), build_bolt(name + "_BOLT"), build_cover(name + "_COVER"),
             build_bipod(name + "_BIPOD_FOLDED", False, a1), build_bipod(name + "_BIPOD_DEPLOYED", True, a1),
             build_stock(name + "_STOCK", a1)]
    weighted_normals(parts)
    kit.unwrap(parts, 0.003)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(parts, ["body", "bolt", "cover", "bipod", "bipod", "stock"], 1024, os.path.join(TEX_DIR, name + ".png"), a1)
    bounds = {o.name: kit.bounds_of(o) for o in parts}
    parts += flip_sights.states(parts[0], SIGHTS[name + "_BODY"], K, L0, H0)[1:]      # <GUN>_BODY_RD / _FD
    kit.export(parts, FBX % name)
    return bounds


def build_box():
    scene()
    a1, d1, w1 = POUCHES["box100"]
    a5, d5, w5 = POUCHES["box50"]
    parts = [build_pouch("68x51Box100_M250", d1, a1, w1), build_pouch("68x51Box50_M250", d5, a5, w5)]
    parts += [build_round(i) for i in range(9)]
    weighted_normals(parts)
    kit.unwrap(parts, 0.004)
    texture(parts, ["box100", "box50"] + ["round"] * 9, 512, os.path.join(TEX_DIR, "68x51Box_M250.png"))
    bounds = {o.name: kit.bounds_of(o) for o in parts}
    kit.export(parts, FBX % "M250_box")
    return bounds


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    only = argv[argv.index("--only") + 1] if "--only" in argv else ""
    old = json.load(open(POINTS_JSON)).get("_bounds", {}) if os.path.exists(POINTS_JSON) else {}
    bounds = dict(old)
    if only in ("", "m250"):
        bounds.update(build_gun("M250"))
    if only in ("", "m250a1"):
        bounds.update(build_gun("M250A1"))
    if only in ("", "box"):
        bounds.update(build_box())
    with open(POINTS_JSON, "w") as fh:
        json.dump(points(bounds), fh, indent=2)
        fh.write("\n")
    for name, bd in bounds.items():
        print("%-28s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
