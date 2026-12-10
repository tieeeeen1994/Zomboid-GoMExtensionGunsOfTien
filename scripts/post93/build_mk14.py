"""Mk 14 Mod 0 Enhanced Battle Rifle: model and textures for GoM Extension: Guns of Tien's Post-93 add-on (Blender 5.2,
headless).

    blender -b --factory-startup -P scripts/post93/build_mk14.py [-- --samples 8]

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_MK14.fbx   MK14_BODY, MK14_BOLT (bolt, operating rod and its handle),
                                                            MK14_STOCK (rods, butt and cheek rest, origin at the
                                                            chassis' rear face)
    M/textures/weapons/GunsOfTienPost93/MK14.png            512
    scripts/post93/mk14_points.json                         attachment points (game space)

The US Navy's Mk 14 Mod 0 (2004): an M14 with an 18 in barrel in Sage International's aluminium chassis with a
telescoping stock (user, 2026-12-10: "MK 14 EBR"). Coverage of every part by photo: docs/mk14_coverage.md.

Measured on N1 = references/mk14/n1_navy_right.jpg (the Navy's photo of a Mk 14 Mod 0, the RIGHT side, muzzle on the
right, 2269 x 660, a halftone scan; a suppressor over the muzzle and a scope on the rail): 2.111 px a mm from the
bottom rail's 19 crossbar pitches of 10.0 mm (380 px); the magazine then reads 76.7 mm front to back. Frame (L, H)
mm: L back from the handguard's front (the top rail's front end, column 1610), H up with the bore at H 100 (row 256,
the suppressor's axis at the muzzle). The photo is level (the stock's rods keep their rows over 330 px). Outline by
column and by row: `python -I scripts/post93/mk14_edges.py`. The 5 mm grid crops in references/mk14/grids/n1_*.png
were made at 2.13 px a mm, before the rail was counted: points read on them go through `q()`.

N1's suppressor hides everything ahead of the gas cylinder's plug (L -33). The front end's arrangement is the 18 in
gun's on references/mk14/search/mk_14_ebr_flash_hider_front_sight_muzzle/01.jpg (front sight on the barrel ahead of
the gas cylinder, a four-prong flash hider); its lengths are ESTIMATES from published numbers: the 457 mm barrel from
a breech about 35 mm behind the magazine's front (GoM's M14 and the M14's 679 mm sight radius both put a 22 in gun's
muzzle about 560 mm ahead of that point), so the barrel's mouth at about L -150 and the hider's tip at L -172.
Still guesses, named: every width (handguard 50, across the side rails 60, receiver 38, grip 30, butt 40, cheek rest
56: read off an airsoft replica's top view, references/mk14/t1_airsoft_views.jpg, at 0.87 px a mm); the selector's knob; the left side of the receiver.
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_MK14.fbx")
POINTS_JSON = os.path.join(HERE, "mk14_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "park", "poly", "grip", "bright", "dark"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 503.0, 41.0                 # the pistol grip's rear-top (GoM's rifle origin rule)
W = 24.5                             # the chassis' half width
WH = 25.0                            # the handguard's half width (the side rails stand on it)
WR = 19.0                            # the receiver's half width
MUZZLE = -172.0                      # the flash hider's tip (estimate, see the docstring)
CANON = -108.0                       # the hider's rear face: muzzle parts go over the hider from here
BOLT_TRAVEL = 85.0                   # GoM's M14: 0.0571 at 0.611 = 93 mm; the M14's bolt travels about 3.3 in
STOCK_O = (526.5, 69.0)              # the stock's origin: the chassis' rear face between the rods
STOCK_OUT, STOCK_IN = 70.0, -35.0    # deployed / collapsed, from N1's position (N1 sits in a middle notch: the gun
                                     # is 913 mm there, the published 889 mm is "at the shortest setting"); a guess
# GoM's 762x51Magazine20_M14 drawn smaller than 0.603 / 0.611: its mesh is 85 mm front to back at our size, N1's
# magazine 76.7
MAG_SCALE = 0.945          # pass 2: by row the photo's magazine is 75.3-77.2 mm deep, the mesh at 0.90 came to 72
# pass 1: the photo's magazine ends 9-11 mm lower and leans more (bottom H -54 at its front, -64 at its rear; front
# edge 4.2 degrees off upright against the mesh's own 2.1): origin 10 mm down, pitched 3 degrees, foot forward
MAG_ORIGIN = (309.8, 70.0)
MAG_PITCH = 3.0


def q(points):
    """Points read on the 2.13 px a mm grids -> the 2.111 frame."""
    f = 2.13 / 2.111
    return [(L * f, 100.0 + (H - 100.0) * f) for L, H in points]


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
    if a1 > a2:                                    # the other way round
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


def rail_top(b, La, Lb, H, width=21.2):
    """A Picatinny rail on top, its mounting face at H (crossbar tops 5 mm over it)."""
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((u, y, H - H0 + h)), base_w=width - 4.0,
                  base_h=2.5, tooth_w=width, tooth_h=3.5, mat="steel")


def rail_side(b, La, Lb, Ha, Hb, side):
    hc = (Ha + Hb) / 2.0 - H0
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((side * (WH + h), y, hc + u)),
                  base_w=Hb - Ha - 4.0, base_h=2.5, tooth_w=Hb - Ha, tooth_h=3.5, mat="steel")


def rail_bottom(b, La, Lb, H, width=21.2):
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])), lambda u, h, y: Vector((u, y, H - H0 - h)), base_w=width - 4.0,
                  base_h=3.5, tooth_w=width, tooth_h=4.3, mat="steel")


def cut(ob, cutters):
    for c in cutters:
        mod = ob.modifiers.new("cut", 'BOOLEAN')
        mod.operation, mod.solver, mod.object = 'DIFFERENCE', 'EXACT', c
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(c)
    return ob


# ---------------------------------------------------------------------------------------------- the profiles (N1)
# the chassis' lower body, one piece from the forend's front to the block the stock's rods leave (mk14_edges.py):
# forend H 60.1-89.5, its belly deepening to the magazine well (H 45 at L 262), the well's lip H 39.5, the magazine
# catch's housing (L 339-357 down to H 27.5), the flat over the trigger guard H 35.6, the rear block to L 526.5
# pass 1 (mk14_edges.py --diff): the rear block's top falls to the rear (H 86.5 at L 490, 84 at 505, 80.6 at 525);
# a shallow bulge under the frame behind the magazine catch (L 360-385, down to H 30.8)
CHASSIS = [(-4.5, 89.5), (258.0, 89.5), (258.0, 87.0), (464.0, 87.0), (505.0, 86.7), (522.0, 86.5), (526.5, 81.0),
           (526.5, 41.7), (505.0, 41.7),
           (503.0, 40.0), (500.0, 36.0), (455.0, 35.6), (386.0, 35.6), (380.0, 34.6), (375.0, 33.2), (370.0, 31.3),
           (365.0, 30.8), (359.5, 32.5), (357.0, 28.0), (339.0, 27.5), (338.0, 39.5),
           (274.0, 39.8), (268.0, 44.0), (262.0, 45.0), (256.0, 46.0), (250.0, 47.4), (244.0, 50.7), (232.0, 52.2),
           (226.0, 53.6), (220.0, 57.8), (214.0, 60.1), (-4.5, 60.1)]
# the handguard's upper half over the barrel, its front slanting back to the rail (n1_nose)
# pass 1: it runs back over the receiver's ring to L 298 at H 120 and slopes down to the receiver's top at L 316 (rows
# H 116 / 120 of N1); behind it the open wedge under the rail's bridge
UPPER = [(-4.5, 87.0), (-4.5, 110.0), (-1.0, 119.4), (298.0, 119.4), (316.0, 114.0), (316.0, 87.0)]
RAIL = (0.0, 366.0, 127.4)            # the top rail: front, rear end over the receiver, mounting face (bars to 132.4)
# the M14's receiver (parkerised): ring, the open top between the rails, bridge and heel (n1_receiver through q)
RECEIVER = [(258.0, 85.0), (258.0, 113.0), (300.0, 113.0), (300.0, 103.0), (352.0, 103.0), (352.0, 115.2),
            (420.0, 115.2), (425.0, 110.0), (452.0, 108.5), (460.0, 107.6), (462.5, 104.0), (462.5, 85.0)]
SIGHT_EAR = q([(398.0, 118.0), (397.0, 130.0), (400.0, 137.5), (408.0, 137.5), (411.0, 130.0), (412.0, 118.0)])
SIGHT_KNOB = q([(404.0, 114.0)])[0]   # the windage knob on the right (r 9.6)
# the pistol grip, by row (mk14_edges.py --rows): one finger hook under the guard, swept back, a heel at the rear
GRIP = [(454.3, 44.0), (454.3, 34.0), (453.8, 4.0), (456.7, -2.0), (464.7, -8.0), (467.1, -14.0), (468.5, -20.0),
        (472.8, -26.0), (477.5, -32.0), (478.4, -38.0), (479.9, -44.0), (485.1, -50.0), (488.4, -56.0), (488.9, -62.0),
        (488.5, -68.0), (494.0, -71.5), (508.0, -71.3), (520.1, -68.0), (533.9, -62.0), (540.0, -56.0), (538.6, -50.0),
        (537.2, -44.0), (535.3, -38.0), (532.9, -32.0), (529.6, -26.0), (525.8, -20.0), (522.5, -14.0), (517.8, -8.0),
        (512.6, -2.0), (508.3, 4.0), (503.1, 10.0), (499.8, 16.0), (498.3, 22.0), (498.3, 28.0), (501.7, 34.0),
        (503.5, 44.0)]
# the M14's trigger guard: a thin stamped band (2 mm on N1), its centre line by row and by column
GUARD_LINE = [(448.6, 38.5), (448.4, 34.0), (448.2, 28.0), (447.4, 22.0), (444.9, 16.0), (439.8, 10.0), (432.0, 6.2),
              (424.0, 5.0), (416.0, 5.8), (408.3, 10.0), (404.3, 16.0), (402.2, 22.0), (401.8, 28.0), (401.0, 34.0),
              (401.0, 38.5)]
# the safety: the tab with its hole inside the guard's front (n1_grip through q)
# pass 2 (the 6x overlay tmp ov_guard on N1): the safety is a ring round its hole (4.7 mm, centre L 406.5 / H 28.6)
# joined to the guard's front leg, with a pointed tab to the lower rear; passes 0-1 had a solid block from the frame
SAFETY_HOLE = (406.5, 28.6)
SAFETY_TAB = [(412.0, 26.5), (413.8, 23.2), (412.2, 20.2), (407.0, 21.6), (404.5, 19.0), (402.0, 20.5), (402.5, 26.0)]
# the trigger: an even 2 mm crescent on one arc, its top at L 430.3, its middle bowed back to L 434.7 at H 24.5,
# its tip forward again at L 432.0 / H 13.7 (passes 0-1: a straight wedge 4.4 mm wide at the root)
TRIGGER = ribbon(arc3((430.0, 39.5), (434.7, 24.5), (432.0, 13.7)), 2.4, 1.5)
MAG_CATCH = [(349.0, 30.0), (351.5, 24.0), (353.0, 19.5), (355.0, 20.0), (355.5, 30.0)]
# the operating rod's handle on the right (n1_mid: the leaning block ahead of the port)
OP_HANDLE = q([(262.0, 94.0), (266.0, 111.0), (284.0, 112.0), (292.0, 103.0), (290.0, 94.0)])
# the stock (n1_rear through q): rods, the notched bar under the lower one, the clamp block, the butt plate and its
# rubber pad, the cheek rest on its post, the knob on the plate's front
# The rods (user, 2026-12-10, on pass 0's stock: "Don't be fooled from the reference. The stock uses a bar on each
# side (so two bars) for retractability"): one rod on each side of the gun at ONE height, as Sage's stock module
# shows from the front (references/mk14/search/sage_ebr_m14_collapsible_stock_cheek_rest_butt_pad/04.jpg). N1 shows
# two bars one above the other (H 70-77.5 and 59.5-70) because its camera looks a little down: the far rod reads
# higher, the near one lower. Passes 0-1 built that as an upper and a lower rod. Both now at the mean, H 69, r 4.5,
# 18 mm either side; the notched bar under each (3.5 mm under the near rod on N1).
ROD_H, ROD_R, ROD_X = 69.0, 5.0, 18.0
# pass 1: re-read by row and column in the photo's own frame (the grid crops had been read 5-9 mm off): the cheek
# rest's front at L 569, the butt's top rising to the rear (H 78.7 at L 720, 84 at 740), its rear face bowed to
# L 745, the plate's front L 707-708 down to H -22 with only the pad below, the clamp's lower front edge running
# down and back to the plate (L 686 at H 62, 695 at 52, 708 at 40), the knob about (694.5, 17)
CHEEK = [(569.0, 90.5), (569.0, 105.0), (718.0, 107.0), (718.0, 92.5)]
BUTT_PLATE = [(707.0, -22.0), (705.0, -8.0), (707.5, 4.0), (708.0, 42.0), (708.0, 76.0), (710.0, 79.5), (724.0, 80.5),
              (724.0, -47.0), (714.0, -47.0), (714.0, -24.0)]
BUTT_PAD = [(720.0, 78.5), (728.0, 81.5), (736.0, 84.0), (741.0, 83.0), (744.5, 76.0), (745.5, 50.0), (745.5, 16.0),
            (744.0, -8.0), (742.5, -32.0), (741.0, -44.0), (738.0, -47.5), (720.0, -47.5)]
CLAMP = [(686.0, 62.0), (686.0, 80.5), (711.0, 80.5), (711.0, 40.0), (708.0, 40.0), (695.0, 52.0)]
KNOB = (694.5, 17.0)


def build_body():
    b = kit.Builder()
    # chassis, handguard, rails
    slab(b, CHASSIS, half=W, bevel=2.5, res=2, mat="steel")
    slab(b, UPPER, half=22.0, bevel=4.0, res=2, mat="steel")
    La, Lb, face = RAIL
    slab(b, [(La, 117.0), (La, face), (250.0, face), (250.0, 117.0)], half=9.0, bevel=1.0, res=1, mat="steel")
    slab(b, [(248.0, face - 4.0), (248.0, face), (Lb, face), (Lb, face - 4.0)], half=9.0, bevel=0.8, res=1, mat="steel")
    # the bridge's rear leg down onto the clip guide (pass 2: N1 has it at L 357-366, not from 352)
    slab(b, [(357.0, 113.0), (357.0, face), (Lb, face), (Lb, 113.0)], half=7.0, bevel=0.8, res=1, mat="steel")
    rail_top(b, La, Lb, face)
    for side in (1, -1):
        rail_side(b, 6.0, 110.0, 68.0, 86.0, side)
        # the smooth cover panel over the operating rod's channel (both sides on the photos)
        slab(b, [(122.0, 61.5), (118.0, 65.5), (118.0, 94.0), (122.0, 98.0), (248.0, 98.0), (252.0, 94.0),
                 (252.0, 65.5), (248.0, 61.5)], half=1.3, bevel=0.6, res=1, mat="poly", x0=side * (WH + 0.4))
    rail_bottom(b, 6.5, 221.0, 60.1)          # bars down to H 53.3 (pass 1: N1's reach 53.1-53.6)
    # barrel, gas cylinder with its band and plug, front sight, flash hider
    lathe_y(b, BORE, [(262.0, 0.0), (262.0, 9.5), (-20.0, 8.2), (CANON, 8.0), (CANON, 0.0)], seg=20, mat="park")
    # pass 1: the gas cylinder reads H 63.5-89.7 on N1 (r 13 about H 76.6), the band over the barrel to H 108.5
    gh = 76.6
    # pass 5: the band that ties cylinder and barrel sits at the cylinder's front (N1's daylight between barrel and
    # cylinder runs L -8 to -26, the band L -26 to -33); passes 1-4 had it at L -15 to -28
    lathe_y(b, gh, [(40.0, 0.0), (40.0, 12.6), (-25.0, 12.6), (-25.0, 13.1), (-32.0, 13.1), (-32.0, 6.5), (-36.0, 6.0),
                    (-36.0, 0.0)], seg=20, mat="park")
    slab(b, [(-25.0, 72.0), (-25.0, 108.8), (-33.0, 108.8), (-33.0, 72.0)], half=9.0, bevel=2.0, res=1, mat="park")
    lathe_y(b, BORE, [(-94.0, 0.0), (-94.0, 11.0), (CANON - 1.0, 11.0), (CANON - 1.0, 0.0)], seg=20, mat="park")
    for side in (1, -1):
        slab(b, [(-95.5, 108.0), (-95.0, 124.0), (-97.0, 128.5), (-104.0, 128.5), (-106.0, 124.0), (-106.5, 108.0)],
             half=1.3, bevel=0.4, res=0, mat="park", x0=side * 6.0)
    slab(b, [(-96.5, 106.0), (-96.5, 112.0), (-105.5, 112.0), (-105.5, 106.0)], half=7.2, bevel=0.6, res=0, mat="park")
    slab(b, [(-99.5, 110.0), (-99.5, 125.0), (-102.5, 125.0), (-102.5, 110.0)], half=1.0, bevel=0.3, res=0, mat="park")
    # the receiver, rear sight, bolt stop, selector
    slab(b, RECEIVER, half=WR, bevel=3.0, res=2, mat="park")       # pass 4: the M14's rounded heel and ring
    slab(b, q([(396.0, 114.0), (396.0, 120.0), (414.0, 120.0), (414.0, 114.0)]), half=15.0, bevel=1.0, res=1, mat="park")
    # pass 1: the stripper clip guide on the bridge ahead of the rear sight (N1: L 366-396, its top H 123-125), which
    # the rail's rear leg stands against
    slab(b, [(366.0, 113.0), (366.0, 123.5), (394.0, 124.5), (398.0, 121.0), (402.0, 119.0), (402.0, 113.0)],
         half=11.0, bevel=1.2, res=1, mat="park")       # pass 5: 2 mm into the sight's base (a slit at L 397-399)
    for side in (1, -1):
        slab(b, SIGHT_EAR, half=1.6, bevel=0.5, res=0, mat="park", x0=side * 9.5)
    disc_x(b, SIGHT_KNOB[0], 128.0, 5.5, -3.0, 3.0, seg=16, mat="park")
    disc_x(b, SIGHT_KNOB[0], SIGHT_KNOB[1], 9.6, -WR, -WR - 8.0, seg=24, mat="park")
    disc_x(b, SIGHT_KNOB[0], SIGHT_KNOB[1], 8.0, WR, WR + 6.0, seg=24, mat="park")
    slab(b, [(326.0, 94.0), (326.0, 103.0), (346.0, 103.0), (346.0, 94.0)], half=1.5, bevel=0.5, res=0, mat="park",
         x0=WR + 1.0)
    disc_x(b, 440.0, 96.0, 4.5, -WR, -WR - 4.0, seg=14, mat="park")
    # grip, guard, safety, trigger, magazine catch
    slab(b, GRIP, half=15.0, bevel=6.5, res=4, mat="grip")
    outer, inner = band(smooth(GUARD_LINE), 2.4)
    b.strip(outer, inner, -6.5, 6.5, mat="park")
    slab(b, circle(SAFETY_HOLE[0], SAFETY_HOLE[1], 6.3, 20), holes=[circle(SAFETY_HOLE[0], SAFETY_HOLE[1], 4.6, 20)],
         half=1.6, bevel=0.4, res=0, mat="park")
    slab(b, SAFETY_TAB, half=1.6, bevel=0.4, res=0, mat="park")
    slab(b, TRIGGER, half=3.3, bevel=0.5, res=1, mat="park")
    slab(b, MAG_CATCH, half=4.5, bevel=0.6, res=0, mat="park")
    ob = b.to_object("MK14_BODY")
    # the flash hider: a tube with four slots, cut through
    h = kit.Builder()
    h.lathe("y", (0.0, 0.0, BORE - H0), [(L0 - L, r) for L, r in
                                         ((CANON, 0.0), (CANON, 10.5), (CANON - 10.0, 10.5), (CANON - 11.0, 11.5),
                                          (MUZZLE + 2.0, 11.5), (MUZZLE, 10.0), (MUZZLE, 6.5), (CANON - 44.0, 6.5),
                                          (CANON - 44.0, 0.0))][::-1], seg=24, mat="park", phase=0.5)
    hob = h.to_object("hider")
    c = kit.Builder()
    # pass 4: four prongs open at the front, the slots as wide as on .../flash_hider_front_sight_muzzle/01.jpg
    # (passes 0-3: four narrow slits in a tube closed at its mouth)
    y0, y1 = L0 - (CANON - 22.0), L0 - (MUZZLE - 5.0)
    c.box(-3.4, 3.4, y0, y1, BORE - H0 - 20.0, BORE - H0 + 20.0, mat="park")
    c2 = kit.Builder()
    c2.box(-20.0, 20.0, y0, y1, BORE - H0 - 3.4, BORE - H0 + 3.4, mat="park")
    cut(hob, [c.to_object("slots"), c2.to_object("slots2")])
    assert len(hob.data.polygons) > 40, "the flash hider's cut left nothing"
    with bpy.context.temp_override(active_object=ob, selected_editable_objects=[ob, hob]):
        bpy.ops.object.join()
    return ob


def build_bolt():
    b = kit.Builder()
    lathe_y(b, 108.0, [(298.0, 0.0), (298.0, 7.5), (354.0, 7.5), (354.0, 0.0)], seg=16, mat="park")   # into ring and bridge
    slab(b, [(215.0, 92.5), (215.0, 99.0), (300.0, 99.0), (300.0, 92.5)], half=2.0, bevel=0.6, res=0, mat="park",
         x0=-(WR + 2.2))
    slab(b, OP_HANDLE, half=7.0, bevel=1.5, res=1, mat="park", x0=-(WR + 9.0))
    return b.to_object("MK14_BOLT")


def build_stock():
    """Modelled where N1 has it, then moved so its origin is STOCK_O."""
    b = kit.Builder()
    for side in (1, -1):
        lathe_y(b, ROD_H, [(405.0, 0.0), (405.0, ROD_R), (700.0, ROD_R), (700.0, 0.0)], seg=14, mat="bright",
                x=side * ROD_X)
        slab(b, [(540.0, ROD_H - ROD_R - 3.4), (540.0, ROD_H - ROD_R + 1.0), (692.0, ROD_H - ROD_R + 1.0),
                 (692.0, ROD_H - ROD_R - 3.4)], half=2.2, bevel=0.5, res=0, mat="steel", x0=side * ROD_X)
    # pass 3 (Sage's stock module from the front and the side, .../cheek_rest_butt_pad/04.jpg and 01.jpg): the butt
    # end is a sleeve round each rod with a web between them and a triangular plate with holes down each side to
    # the butt plate, not the solid box of passes 0-2 (CLAMP is N1's outline of the pair)
    for side in (1, -1):
        lathe_y(b, ROD_H, [(684.0, 0.0), (684.0, 8.6), (713.0, 8.6), (713.0, 0.0)], seg=16, mat="steel",
                x=side * ROD_X)
        slab(b, [(687.0, 63.0), (712.0, 63.0), (712.0, 40.0), (708.0, 40.0), (695.0, 52.0)], half=2.0, bevel=0.6,
             res=0, mat="steel", x0=side * 16.0)
    slab(b, [(688.0, 61.5), (688.0, 77.0), (713.0, 80.5), (713.0, 61.5)], half=ROD_X, bevel=1.0, res=0, mat="steel")
    slab(b, BUTT_PLATE, half=18.0, bevel=1.5, res=1, mat="steel")
    slab(b, BUTT_PAD, half=20.0, bevel=4.0, res=2, mat="grip")
    slab(b, [(706.8, 76.0), (706.8, 99.5), (714.4, 99.5), (714.4, 76.0)], half=9.0, bevel=1.0, res=0, mat="steel")
    # the cheek rest: a moulded saddle, round across its top with its sides hanging down (the stock photos), on the
    # riser at its rear; passes 0-2 had a flat board with two skirts. N1's side outline: H 90.5-105 at the front,
    # 92.5-107 at the rear
    zb, zt = 91.5 - H0, 106.0 - H0
    arch = [(-28.0, zb), (-28.0, zt - 7.0), (-25.0, zt - 2.6), (-18.0, zt - 0.5), (-8.0, zt), (8.0, zt),
            (18.0, zt - 0.5), (25.0, zt - 2.6), (28.0, zt - 7.0), (28.0, zb), (24.6, zb), (24.6, zt - 7.5),
            (21.0, zt - 4.6), (10.0, zt - 3.6), (-10.0, zt - 3.6), (-21.0, zt - 4.6), (-24.6, zt - 7.5), (-24.6, zb)]
    tilt = kit.rot_x(-0.77, (0.0, L0 - 640.0, zt))
    b.prism("y", arch, L0 - CHEEK[2][0], L0 - CHEEK[0][0], mat="poly", bevel=0.8, xf=tilt)
    lathe_y(b, KNOB[1], [(KNOB[0] - 7.0, 0.0), (KNOB[0] - 7.0, 15.0), (KNOB[0] + 7.0, 15.0), (KNOB[0] + 7.0, 3.0),
                         (KNOB[0] + 14.5, 3.0), (KNOB[0] + 14.5, 0.0)], seg=16, mat="steel")
    ob = b.to_object("MK14_STOCK")
    oy, oz = P(*STOCK_O)
    for v in ob.data.vertices:
        v.co.y -= oy * K
        v.co.z += oz * K            # mesh data z is game -z
    return ob


# ---------------------------------------------------------------------------------------------- painting
# pass 4: a step lighter (the workbench and the game both crush near-black into a silhouette)
BASE = {"steel": (80, 81, 85), "park": (112, 115, 111), "poly": (66, 66, 68), "grip": (56, 56, 57),
        "bright": (168, 170, 172), "dark": (20, 20, 22)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.86 + 0.3 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 40.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    if kind == "stock":
        L, H = L + (STOCK_O[0] - L0), H + (STOCK_O[1] - H0)
    side = np.abs(n[..., 0]) > 0.6
    steel = mat == MATS.index("steel")
    park = mat == MATS.index("park")
    grip = mat == MATS.index("grip")
    if kind == "body":
        col = paint_body(col, p, n, L, H, side, steel, park, grip)
    elif kind == "stock":
        col = paint_stock(col, p, n, L, H, side, steel, grip)
    col = common(maps, col)
    return np.clip(col, 0, 255)


def paint_body(col, p, n, L, H, side, steel, park, grip):
    # the upper handguard's slots, two pairs a side
    for a, z in ((25.0, 60.0), (70.0, 105.0), (135.0, 170.0), (180.0, 215.0)):
        col[steel & side & (kit.rounded_rect(L, H, a, z, 104.5, 111.5, 3.0))] = 12
    # the row of lightening holes over the magazine well, the seam behind it, the slot the stock's rod shows in
    for hL in (296.0, 307.0, 318.0, 329.0, 340.0):
        col[steel & side & (np.hypot(L - hL, H - 72.0) < 3.2)] = 10
    col[steel & side & (np.abs(L - 368.0) < 0.5) & (H > 37.0) & (H < 86.0)] = 22
    # pass 4: each stock rod runs forward in a groove along the frame's side (Sage's module photo 01.jpg; N1's
    # bright line at L 473-522): the groove dark, the rod bright in it, both sides
    groove = steel & side & (L > 440.0) & (L < 524.0)
    col[groove & (np.abs(H - ROD_H) < ROD_R + 0.6)] = 18
    col[groove & (L > 473.0) & (np.abs(H - ROD_H) < ROD_R - 2.2)] = 140
    # the upper handguard's screws between its slots, the cover panels' four screws
    for sL in (15.0, 65.0, 120.0, 175.0, 225.0):
        col[steel & side & (np.hypot(L - sL, H - 108.0) < 2.2)] = 30
    poly = np.abs(p[..., 0]) > WH + 1.0
    for sL, sH in ((128.0, 68.0), (128.0, 91.0), (242.0, 68.0), (242.0, 91.0)):
        col[side & poly & (np.hypot(L - sL, H - sH) < 2.4)] = 30
    # the rear sight's aperture, the bore
    col[park & (np.abs(n[..., 1]) > 0.6) & (L > 395.0) & (L < 420.0) & (np.hypot(p[..., 0], H - 128.0) < 2.0)] = 6
    col[park & (n[..., 1] > 0.6) & (L < CANON - 40.0) & (np.hypot(p[..., 0], H - BORE) < 6.4)] = 6
    # the open top of the receiver between the rails (the bolt's track), dark
    col[park & (n[..., 2] > 0.6) & (L > 301.0) & (L < 351.0) & (np.abs(p[..., 0]) < WR - 4.0)] = 30
    # the grip's chequered panels
    gp_ = grip & side & (H < 20.0) & (H > -55.0)
    st = (np.mod((L + H) / 2.4, 2.0) < 1.0) ^ (np.mod((L - H) / 2.4, 2.0) < 1.0)
    col[gp_ & st] *= 0.82
    return col


def paint_stock(col, p, n, L, H, side, steel, grip):
    # the butt plate's lightening holes (two rows down the plate on the stock photos), the notches of the bar
    for i in range(7):
        col[steel & side & (np.hypot(L - 716.0, H - (60.0 - 13.0 * i)) < 2.6)] = 10
    for i in range(3):
        col[steel & side & (np.hypot(L - 709.0, H - (30.0 - 16.0 * i)) < 3.4)] = 10
    notch = (np.mod(L - 560.0, 22.0) < 9.0) & (L > 558.0) & (L < 680.0) & (H < ROD_H - ROD_R - 1.2)
    col[steel & side & notch] = 24
    return col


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
    face = RAIL[2]
    so = gp(*STOCK_O)
    out = {"MK14": {
        "muzzle": {"offset": gp(MUZZLE, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(CANON, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_ORIGIN), "rotate": [MAG_PITCH, 0.0, 0.0]},
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        # GoM's optics on the top rail over the receiver's front (N1's scope stands on L 40-250): 4.5 mm over the
        # mounting face, as the ASh-12's and SCARs' points
        "rail_up": {"offset": gp(235.0, face + 4.5), "rotate": ZERO},
        "scope": {"offset": gp(230.0, face + 4.5), "rotate": ZERO},
        # GoM's foregrips and bipods on the bottom rail (its face H 60.1, bars down to H 55.1): 5 mm over the bars'
        # bottom, as the HK416's points
        "foregrip": {"offset": gp(120.0, 60.1), "rotate": ZERO},
        "bipod": {"offset": gp(35.0, 60.1), "rotate": ZERO},
        # GoM's lights (left, +X) and lasers (right) on the short side rails (L 6-110, H 68-86, bar faces at WH + 5),
        # mid-rail; the HK417's offsets from the crossbar face
        "light_left": {"offset": [round((WH + 5.0) * K + 0.0007, 4), gp(58.0, 0)[1], gp(0, 77.0)[2]], "rotate": ZERO},
        "laser_right": {"offset": [round(-(WH + 5.0) * K - 0.0018, 4), gp(58.0, 0)[1],
                                   round(gp(0, 77.0)[2] - 0.0008, 4)], "rotate": ZERO},
        "stock": {"offset": [so[0], round(so[1] - STOCK_OUT * K, 4), so[2]], "rotate": ZERO},
        "stock_folded": {"offset": [so[0], round(so[1] - STOCK_IN * K, 4), so[2]], "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }}
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "GoM's 762x51Magazine20_M14 at %.2f (its own origin, at its lips)" % MAG_SCALE,
        "canon": "the flash hider's rear face on the bore: muzzle parts are drawn over the hider from here",
        "stock": "MK14_STOCK, origin at the chassis' rear face; `stock` %.0f mm out and `stock_folded` %.0f mm in "
                 "from where the measuring photo has it" % (STOCK_OUT, -STOCK_IN),
    }
    out["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K, "half_width_mm": W,
                      "mag_scale": MAG_SCALE, "stock_origin_mm": list(STOCK_O), "stock_out_mm": STOCK_OUT,
                      "stock_in_mm": STOCK_IN, "muzzle_mm": MUZZLE,
                      "photo": {"file": "references/mk14/n1_navy_right.jpg", "x0": 1610.0, "y0": 256.0, "s": 2.111,
                                "size": [2269, 660]}}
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
    parts = [build_body(), build_bolt(), build_stock()]
    weighted_normals(parts)
    kit.unwrap(parts, 0.003)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(parts, ["body", "bolt", "stock"], 512, os.path.join(TEX_DIR, "MK14.png"))
    bounds = {o.name: kit.bounds_of(o) for o in parts}
    with open(POINTS_JSON, "w") as fh:
        json.dump(points(bounds), fh, indent=2)
        fh.write("\n")
    kit.export(parts, FBX_GUN)
    for name, bd in bounds.items():
        print("%-28s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
