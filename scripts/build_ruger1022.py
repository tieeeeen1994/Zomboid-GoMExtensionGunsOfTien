"""Ruger 10/22 Carbine and International (.22 LR) with their magazines, for Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_ruger1022.py -- [--samples 48] [--only carbine|intl|mags]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media, P = the Post-93 add-on's):
    M/models_X/weapons/firearms/GunsOfTien_R1022.fbx            R1022_BODY, R1022_BOLT (the walnut carbine)
    M/models_X/weapons/firearms/GunsOfTien_R1022INTL.fbx        R1022INTL_BODY, R1022INTL_BOLT (the full-length stock)
    M/models_X/weapons/magazines/GunsOfTien_R1022_magazines.fbx 22LRMagazine10_R1022 (rotary), 25, 30
    P/models_X/weapons/magazines/GunsOfTienPost93_R1022_BX25.fbx 22LRMagazine25_BX25
    textures R1022.png, R1022INTL.png (1024), 22LRMagazines_R1022.png, 22LRMagazine25_BX25.png (128)
    scripts/ruger1022_points.json                               attachment points and bounds

User, 2026-12-22: the Carbine and the International (1966-69: the same action in a walnut stock to the muzzle), the
rotary 10, the 25 (Butler Creek's), the 30 (Ram-Line's) and Ruger's BX-25 (2011: Post-93). docs/ruger1022_coverage.md.

Frame: L mm back from the carbine's muzzle, H mm up with the bore at 100, read off an auction house's right side of a
walnut carbine (references/ruger1022/c1_right.jpg, 1.982 px a mm from the published 37 in) and its receiver close-up;
the International off i1_right.jpg (5.633 px a mm). Its receiver reads 8.5 mm further forward there, so its stock is
drawn 8.5 mm back on the shared receiver, its muzzle at L 8.5. Widths are off the top and underside photos (guesses
to 2 mm: the coverage table). GoM's rifle conventions: upright, +Y muzzle, +X the gun's LEFT; origin by GoM's M24 rule
(the trigger 57.5 mm ahead, the bore 16 mm over it).
"""

import sys as _sys
_sys.dont_write_bytecode = True
import json
import math
import os
import sys

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
import build_mp7 as kit  # noqa: E402
import build_saiga12 as sg  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
MEDIA93 = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
TEX_DIR93 = os.path.join(MEDIA93, "textures/weapons/GunsOfTienPost93")
POINTS_JSON = os.path.join(HERE, "ruger1022_points.json")

K = 0.000603
kit.K = K
MATS = ["wood", "blued", "receiver", "bolt", "plastic", "dark", "alloy", "smoke", "brass"]
kit.MATS[:] = MATS
BORE = 100.0
L0, H0 = 584.0 + 57.5, BORE - 16.0
sg.L0, sg.H0 = L0, H0
slab, lathe_y, disc_x, smooth, G = sg.slab, sg.lathe_y, sg.disc_x, sg.smooth, sg.G

PORT = (486.0, 535.5, 98.0, 109.5)
BOLT_TRAVEL = 38.0
MAG_L = (467.0, 507.0)
MAG_POINT = (487.0, 90.0)

# ---------------------------------------------------------------------------------------------- the stocks
TOP_REAR = [(448, 96.5), (543, 96.5), (547, 98.5), (553, 102), (570, 102), (585, 103.5), (597, 106.6), (606, 107.6),
            (615, 105.4)]
CARBINE = {
    "bot": [(196.5, 78), (197.5, 74), (199.5, 71.6), (203, 70.6), (226, 70), (247, 66.8), (286, 63.9), (387, 62.3),
            (435, 60.6), (460, 60.3), (514, 60.05), (530, 60), (607, 58), (619, 56.6), (630, 54), (637, 51.4), (644, 48), (654, 40.5), (658, 36),
            (661, 31), (664, 26.3), (667, 21), (671, 13), (674.5, 6.9), (685, 8), (700, 10.8), (713, 13), (724, 13.8),
            (732, 12.8), (740, 11), (747, 6.9), (776, -3.5), (879, -42), (901, -49.8), (924, -57.4), (933, -58.4)],
    "top": [(196.5, 96), (197.5, 99.4), (199.5, 101.3), (203, 102), (226, 102), (300, 100.8), (400, 98.2)] + TOP_REAR
           + [(625.6, 101.2), (639.4, 92.8), (654.5, 84.7), (663, 80.8), (672, 78), (684, 76.8), (694, 78.4),
              (703, 80), (710, 80.3), (783, 72.2), (923, 58.4), (933, 57.4)],
    "w": [(196.5, 12), (197.5, 15), (199.5, 17), (203, 18.2), (226, 19), (300, 20), (440, 21.5), (540, 21.5), (600, 20.4),
          (640, 18), (672, 17.2), (700, 17.4), (760, 18.4), (900, 19.4), (933, 19.4)],
    "rear": [(57.5, 936.5), (54.5, 936.6), (48.5, 939.4), (29.2, 933.3), (11.7, 930.6), (-3.9, 930.6), (-12, 931.5),
             (-36, 937), (-41, 937.2), (-54, 933.5), (-58.6, 928.6)],
    "end": 933.0}
INTL = {
    "bot": [(27, 81.5), (33.5, 80), (168.5, 76), (230, 72.8), (300, 68.5), (387, 63.6), (435, 61), (460, 60.6), (514, 60.05), (530, 60), (607, 58),
            (619, 56.6), (630, 54), (637, 51.4), (644, 48), (654, 40.5), (661, 31), (667, 21), (671, 13.5), (676, 3),
            (680, -1), (690, 2), (710, 8), (731, 13.8), (736, 12.4), (800, -9.6), (880, -37.0), (943, -58)],
    "top": [(27, 101), (300, 99.4), (400, 97.6)] + TOP_REAR
           + [(625.6, 101.2), (640, 93.4), (654.5, 85.8), (668, 78.6), (680, 74.6), (688.5, 74), (696, 76.8), (704, 81),
              (709, 82), (943, 68)],
    "w": [(27, 13.4), (33.5, 14), (168.5, 16.6), (300, 19), (440, 21.5), (540, 21.5), (600, 20.4), (640, 18), (672, 17.2),
          (700, 17.4), (760, 18.8), (900, 20), (943, 20)],
    "rear": [(70, 946.0), (-60, 946.0)],
    "end": 941.5}
# how the section's corners round: the bottom's and the top's height of curve, the top's flat half
HB = [(196, 14), (226, 20), (430, 17), (470, 11), (530, 11), (600, 15), (640, 18), (674, 7), (716, 7), (745, 20), (900, 26),
      (945, 22)]
HT = [(196, 6), (440, 4.5), (545, 4.5), (585, 7), (606, 14), (626, 24), (654, 30), (684, 26), (710, 24), (900, 24), (945, 18)]
FT = [(196, 6), (226, 12), (440, 15), (580, 14), (606, 5), (626, 0), (945, 0)]


def at(table, v):
    return float(np.interp(v, [a for a, _ in table], [b for _, b in table]))


def section(bot, top, w, hb, ht, ft, nb=7, nt=6, e=2.25, ns=0):
    """A stock's section, its right half's points from the bottom's middle over the side to the top's, mirrored."""
    room = top - bot
    s = min(1.0, (room - 3.0) / (hb + ht))
    hb, ht = hb * s, ht * s
    ft = max(ft, 0.2)
    half = []
    for i in range(nb + 1):
        a = math.pi / 2 * i / nb
        half.append((w * math.sin(a) ** (2 / e), bot + hb * (1 - math.cos(a) ** (2 / e) if i < nb else 1)))
    ha, hz = bot + hb, top - ht
    half += [(w + 0.3 * math.sin(math.pi * i / (ns + 1)), ha + (hz - ha) * i / (ns + 1)) for i in range(1, ns + 1)]
    for i in range(nt + 1):
        a = math.pi / 2 * i / nt
        c = math.cos(a) ** (2 / e) if i < nt else 0.0
        half.append((ft + (w - ft) * c, top - ht + ht * math.sin(a) ** (2 / e)))
    return half + [(-x, h) for x, h in half[:0:-1]]


def rear_at(s, H):
    pts = sorted(s["rear"])
    return float(np.interp(H, [h for h, _ in pts], [l for _, l in pts]))


def stock_ring(s, L, grow=0.0):
    ring = section(at(s["bot"], L) - grow, at(s["top"], L) + grow, at(s["w"], L) + grow, at(HB, L), at(HT, L), at(FT, L), nt=5, ns=3)
    f = max(0.0, (L - (s["end"] - 70.0)) / 70.0) ** 2
    return [(x, L + f * (rear_at(s, h) - 4.5 - s["end"]), h) for x, h in ring]


def stations(s):
    ls = sorted({l for k in ("bot", "top") for l, _ in s[k] if l <= s["end"]} | {s["end"]})
    # a 1 mm strip between long ones (606 / 607) creased the wrist under the area-weighted normals
    return [l for i, l in enumerate(ls) if i == 0 or l == ls[-1] or l - ls[i - 1] >= (3.5 if 300 < l < 665 else 0.9)]


def cutter(fn):
    c = kit.Builder()
    fn(c)
    return c.to_object("cutter")


def box(b, La, Lb, Ha, Hb, half, mat, bevel=0.0, x0=0.0):
    slab(b, [(La, Ha), (Lb, Ha), (Lb, Hb), (La, Hb)], half=half, bevel=bevel, res=0, mat=mat, x0=x0)


def build_stock(s):
    b = kit.Builder()
    sg.loft3(b, [stock_ring(s, L) for L in stations(s)], mat="wood")
    ob = b.to_object("stock")
    # the magazine's well, open below
    sg.cut(ob, [cutter(lambda c: box(c, MAG_L[0] - 0.37, MAG_L[1] + 0.41, 44.3, 93.77, 15.47, "dark"))])
    return ob


GUARD = [(602, 63), (600.6, 57), (598.5, 48), (597.5, 40), (595.4, 36.4), (592, 33.5), (587, 30.9), (582, 30.1), (578.5, 29.9),
         (567.5, 30.6), (563.4, 32.1), (560, 34.5), (556, 38.6), (552, 42.6), (548.7, 44.3), (542.8, 45.7),
         (540.2, 47.2), (538.6, 49.2), (536.4, 53.6), (535, 57), (535, 63)]
WINDOW = [(572.7, 56.4), (563.7, 56.2), (560.4, 54.3), (557.9, 51), (556.9, 48.4), (556.8, 45.5), (557.8, 42.2),
          (559.7, 38.4), (561.3, 36.4), (563.3, 34.9), (566, 33.5), (569.1, 32.8), (577, 32.4), (585.2, 32.9),
          (589.2, 34.2), (592.4, 36.5), (594.2, 39.6), (595.3, 42.7), (595.2, 46.4), (594.6, 51), (594.2, 56.4)]
TRIGGER = ([(592.0, 60)] + smooth([(591.4, 57), (590.2, 50.5), (588.6, 44.5), (586.0, 38.8), (582.6, 34.0)], 3)
           + [(581.6, 33.3), (580.6, 34.0)]
           + smooth([(580.9, 35.4), (582.8, 39.6), (584.4, 44.6), (585.0, 50.0), (584.6, 57)], 3) + [(584.2, 60)])
LEVER = [(539, 60), (537.2, 55), (535.8, 52), (533, 49), (530, 47.6), (528.2, 47.9), (528, 49.3), (529.6, 50.6), (530.4, 53),
         (529.6, 60)]


def barrel(b, m):
    lathe_y(b, BORE, [(470, 0.0), (470, 11.4), (450, 11.4), (446, 10.6), (400, 9.2), (300, 7.9), (180, 7.0), (m + 24, 6.4),
                      (m + 1.0, 6.3), (m, 5.3), (m, 2.9), (m + 6, 2.8), (m + 6, 0.0)], seg=18, mat="blued")


def build_body(name):
    carbine = name == "R1022"
    s = CARBINE if carbine else INTL
    stock = build_stock(s)
    r = kit.Builder()
    # the receiver: slab sides, a rounded top running down into the wrist
    ring = lambda top: section(86.0, top, 14.8, 2.0, 8.0, 5.0, nb=1, nt=6, e=2.4)
    sg.loft(r, [(447.4, ring(111.6)), (448.6, ring(112.5)), (566, ring(112.5)), (578, ring(112.0)), (589, ring(111.0)),
                (598, ring(109.6)), (605, ring(108.4)), (612, ring(106.6))], mat="receiver")
    rec = r.to_object("receiver")
    # the ejection port, on the right, with the bolt handle's slot
    sg.cut(rec, [cutter(lambda c: slab(c, [(PORT[0], PORT[2]), (PORT[0], PORT[3]), (PORT[1] - 1.4, PORT[3]),
                                           (PORT[1], PORT[3] - 1.4), (PORT[1], PORT[2])], half=7.3, bevel=0.0, res=0,
                                       mat="dark", x0=-9.33))])
    b = kit.Builder()
    m = 0.0 if carbine else 8.5
    barrel(b, m)
    # the tip-off scope base, screwed on (on both photographed rifles)
    slab(b, [(449.0, 111.0), (449.0, 117.2), (450.0, 118.0), (566.0, 118.0), (567.0, 117.2), (567.0, 111.0)], half=6.4,
         bevel=0.9, res=0, mat="blued")
    # the folding leaf rear sight in the barrel
    slab(b, [(396.0, 107.0), (396.6, 111.0), (399.0, 112.2), (404.4, 112.6), (407.6, 119.0), (410.0, 119.3), (411.0, 118.2),
             (410.6, 113.2), (415.6, 111.4), (418.0, 109.6), (418.0, 107.0)], half=5.2, bevel=0.5, res=0, mat="blued")
    # the guard, trigger, cross-bolt safety, magazine release
    slab(b, GUARD, [WINDOW], half=6.6, bevel=1.4, res=2, mat="receiver")
    slab(b, TRIGGER, half=3.3, bevel=0.9, res=1, mat="receiver")
    slab(b, LEVER, half=5.0, bevel=0.8, res=1, mat="receiver")
    for sx in (1, -1):
        disc_x(b, 549.7, 54.0, 3.9, sx * 5.0, sx * 8.2, seg=16, mat="blued")
    # the front sight: a ramped blade with a gold bead on a band (the International's on its muzzle cap)
    if carbine:
        lathe_y(b, BORE, [(3.0, 0.0), (3.0, 8.0), (3.8, 8.8), (24.2, 8.8), (25.0, 8.0), (25.0, 0.0)], seg=20, mat="blued")
    dl = m if carbine else m - 3.0
    slab(b, [(dl + 3.6, 105.0), (dl + 3.6, 109.0), (dl + 9.5, 116.5), (dl + 12.4, 117.7), (dl + 18.4, 117.5),
             (dl + 21.0, 116.2), (dl + 26.0, 109.0), (dl + 26.0, 105.0)], half=2.3, bevel=0.5, res=0, mat="blued")
    lathe_y(b, 116.0, [(dl + 16.0, 0.0), (dl + 16.0, 1.3), (dl + 20.4, 1.3), (dl + 20.4, 0.0)], seg=8, mat="brass")
    if carbine:
        # the barrel band: round the barrel, down the forearm's sides, its clamp screw below
        half = [(0.0, 111.0), (4.6, 110.2), (8.0, 107.8), (9.8, 104.2), (11.0, 102.9), (17.4, 102.6), (20.4, 100.2),
                (20.9, 92.0), (20.6, 82.0), (17.8, 74.6), (13.0, 69.8), (6.6, 67.4), (4.6, 66.2), (0.0, 66.0)]
        ring = half + [(-x, h) for x, h in half[::-1][1:-1]]
        inset = [(x * 0.955, 88.5 + (h - 88.5) * 0.965) for x, h in ring]
        sg.loft(b, [(226.0, inset), (226.9, ring), (240.1, ring), (241.0, inset)], mat="blued")
        slab(b, [(230.2, 69.0), (228.8, 64.6), (229.4, 60.6), (231.6, 58.2), (234.0, 57.5), (236.4, 58.2),
                 (238.6, 60.6), (239.2, 64.6), (237.8, 69.0)], half=5.4, bevel=0.9, res=1, mat="blued")
        disc_x(b, 234.0, 62.4, 3.6, -5.0, -7.4, seg=14, mat="blued")
        disc_x(b, 234.0, 62.4, 3.0, 5.0, 6.6, seg=6, mat="blued")
    else:
        # the muzzle cap over the wood's front end, rounded below
        cap = lambda bot, w, top=108.0: section(bot, top, w, 9.0, 9.0, 1.5)
        sg.loft(b, [(m, cap(88.0, 9.0, 106.6)), (m + 1.2, cap(85.6, 11.0, 107.6)), (m + 4.0, cap(83.2, 13.0)),
                    (m + 8.0, cap(82.0, 14.0)), (m + 21.0, cap(81.0, 14.6)), (m + 21.6, cap(81.6, 14.0, 107.4))],
                mat="blued")
        lathe_y(b, BORE, [(m - 0.5, 2.9), (m - 0.5, 5.4), (m + 1.0, 5.6), (m + 1.0, 2.9)], seg=18, mat="blued")
        lathe_y(b, BORE, [(m - 0.15, 0.0), (m - 0.15, 3.2), (m + 1.0, 3.2), (m + 1.0, 0.0)], seg=18, mat="dark")
        # the front sling loop's strap round the forearm, a screw in each side
        strap = lambda g: section(at(s["bot"], 199.5) - g, 92.0, at(s["w"], 199.5) + g, 20.0, 1.0, 13.0)
        sg.loft(b, [(196.6, strap(0.7)), (197.2, strap(1.3)), (201.8, strap(1.3)), (202.4, strap(0.7))], mat="blued")
        for sx in (1, -1):
            disc_x(b, 199.5, 89.0, 3.2, sx * 15.0, sx * 19.6, seg=14, mat="blued")
        swivel(b, 199.5, at(s["bot"], 199.5) - 1.0)
        swivel(b, 877.5, at(s["bot"], 877.5) + 0.4)
        slab(b, [(674.6, 5.0), (676.6, -0.6), (679.6, -4.0), (681.6, -4.2), (731.4, 10.6), (733.0, 13.0), (731.4, 16.0)],
             half=17.0, bevel=2.6, res=2, mat="plastic")
    # the butt plate, following the butt's rear edge
    e = s["end"]
    end = stock_ring(s, e, 0.25)
    sg.loft3(b, [[(x, l - 1.0, h) for x, l, h in end], [(x, l + 3.6, h) for x, l, h in end],
                 [(x * 0.95, l + 4.5, 0.0 + h * 0.975) for x, l, h in end]], mat="plastic")
    if name:
        body = sg.join(stock, [rec, b.to_object("extras")])
        body.name = body.data.name = name + "_BODY"
    return body


def swivel(b, L, H):
    """A sling swivel: a stud and a wire loop hanging from it."""
    lathe = [(H + 3.0, 2.6), (H - 4.6, 2.6)]
    slab(b, [(L - 2.6, lathe[0][0]), (L + 2.6, lathe[0][0]), (L + 2.6, lathe[1][0]), (L - 2.6, lathe[1][0])], half=2.6,
         bevel=0.8, res=0, mat="blued")
    y, z = sg.P(L, H - 3.0)
    pts = [(-13.0, z), (13.0, z), (13.0, z - 8.0), (-13.0, z - 8.0)]
    for (xa, za), (xb, zb) in zip(pts, pts[1:] + pts[:1]):
        sg.rod(b, (xa, y, za), (xb, y, zb), 1.35, seg=8, mat="blued", over=0.9)


def build_bolt(name):
    b = kit.Builder()
    slab(b, [(486.6, 98.4), (486.6, 109.1), (533.5, 109.1), (533.5, 98.4)], half=6.6, bevel=0.6, res=0, mat="bolt",
         x0=-6.4)
    # the handle: a flat arm out of the bolt's front, hooked back and up at its end
    slab(b, [(487.0, 100.6), (487.0, 106.6), (493.6, 106.6), (493.6, 100.6)], half=6.0, bevel=0.7, res=0, mat="blued",
         x0=-17.0)
    slab(b, [(485.8, 102.0), (485.0, 108.6), (486.4, 113.0), (489.8, 114.0), (493.6, 112.6), (494.6, 107.8), (494.0, 102.0),
             (490.6, 100.4)], half=2.7, bevel=1.1, res=1, mat="blued", x0=-24.0)
    return b.to_object(name + "_BOLT")


# ---------------------------------------------------------------------------------------------- the magazines
def mag_head(b, mat, lips="alloy"):
    """What goes up the well: a box with shoulders and the feed lips."""
    La, Lb = MAG_L
    prof = [(14.2, 60.0), (15.0, 61.0), (15.0, 80.0), (13.6, 82.2), (10.6, 86.0), (8.2, 89.0), (7.4, 89.4)]
    ring = prof + [(-x, h) for x, h in prof[::-1]]
    tight = [(x * 0.965, 75.0 + (h - 75.0) * 0.965) for x, h in ring]
    sg.loft(b, [(La, tight), (La + 0.8, ring), (Lb - 0.8, ring), (Lb, tight)], mat=mat)
    for sx in (1, -1):
        slab(b, [(La + 5.0, 88.0), (La + 5.0, 93.4), (Lb - 6.0, 93.4), (Lb - 6.0, 88.0)], half=1.5, bevel=0.5, res=0,
             mat=lips, x0=sx * 5.4)
    box(b, Lb - 8.6, Lb - 6.0, 87.0, 92.6, 5.0, lips, 0.4)
    box(b, La + 5.0, La + 7.0, 87.0, 91.0, 5.0, lips, 0.4)


def finish_mag(b, name):
    ob = b.to_object(name)
    y, z = sg.P(*MAG_POINT)
    for vt in ob.data.vertices:                      # node data has z mirrored: about the `magazine` point
        vt.co.y -= y * K
        vt.co.z += z * K
    return ob


def build_rotary():
    b = kit.Builder()
    mag_head(b, "plastic")
    La, Lb = MAG_L
    slab(b, [(La - 0.6, 59.2), (La - 0.6, 62.6), (Lb + 0.6, 62.6), (Lb + 0.6, 59.2)], half=15.6, bevel=1.4, res=1, mat="plastic")
    disc_y = [(La - 0.4, 0.0), (La - 0.4, 4.6), (La + 2.0, 4.6), (La + 2.0, 0.0)]
    lathe_y(b, 75.0, disc_y, seg=14, mat="blued")
    return finish_mag(b, "22LRMagazine10_R1022")


CURVED = {   # radius, start and end angle (0 = straight down, forward), half depth, half width at the middle and the edges
    "22LRMagazine25_R1022": {"R": 150.0, "a": (5.0, 56.0), "d": 18.2, "w": (9.6, 7.0), "mat": "smoke"},
    "22LRMagazine30_R1022": {"R": 152.0, "a": (5.0, 66.0), "d": 18.2, "w": (9.8, 6.6), "mat": "smoke"},
    "22LRMagazine25_BX25": {"R": 166.0, "a": (8.0, 54.0), "d": 18.4, "w": (11.0, 8.4), "mat": "plastic"}}


def build_curved(name):
    m = CURVED[name]
    b = kit.Builder()
    mag_head(b, "plastic" if name != "22LRMagazine25_R1022" else "smoke", "alloy" if "BX25" in name else m["mat"])
    d, (wc, we), R = m["d"], m["w"], m["R"]
    lip = 6.6 if "BX25" in name else 6.0
    sec = [(we - 0.8, -d), (we, -d + 0.8), (we, -d + lip), (wc, -d + lip + (3.4 if "BX25" in name else 0.9))]
    sec = sec + [(x, -t) for x, t in sec[::-1]]
    sec = sec + [(-x, t) for x, t in sec[::-1]]
    a0, a1 = (math.radians(v) for v in m["a"])
    n = 14
    rings = []

    def ring(a, k=1.0, over=0.0):
        L = 487.0 - R * (math.cos(a0) - math.cos(a)) - over * math.sin(a)
        H = 64.0 - R * (math.sin(a) - math.sin(a0)) - over * math.cos(a)
        return [(x * k, L + t * k * math.cos(a), H - t * k * math.sin(a)) for x, t in sec]

    for i in range(n + 1):
        rings.append(ring(a0 + (a1 - a0) * i / n))
    rings.append(ring(a1, 0.93, 1.4))
    sg.loft3(b, rings, mat=m["mat"])
    ca, sa = math.cos(a1), math.sin(a1)
    eL, eH = 487.0 - R * (math.cos(a0) - ca), 64.0 - R * (math.sin(a1) - math.sin(a0))
    q = lambda t, o: (eL + t * ca - o * sa, eH - t * sa - o * ca)
    if "BX25" in name:                                     # the shoulders under the head, and the end cap's joint
        box(b, 467.6, 506.4, 54.0, 62.0, 13.4, "plastic", 1.6)
    elif "30" in name:                                     # Ram-Line's collar and the winding tab at the foot
        box(b, 466.0, 508.0, 53.0, 62.0, 13.6, "plastic", 1.4)
        slab(b, [q(-9, -2), q(-9, 5), q(-6, 8), q(-2, 8), q(1, 5), q(1, -2)], [[q(-5.6, 3), q(-5.6, 5.4), q(-2.6, 5.4), q(-2.6, 3)]],
             half=1.8, bevel=0.3, res=0, mat="smoke")
    else:                                                  # Butler Creek's square block and stepped foot
        box(b, 466.4, 507.6, 52.0, 62.0, 14.4, "smoke", 1.4)
        slab(b, [q(-13, -3), q(-13, 5), q(11, 5), q(13, 3), q(13, -3)], half=6.0, bevel=1.0, res=0, mat="smoke")
    return finish_mag(b, name)


# ---------------------------------------------------------------------------------------------- painting
BASE = {"wood": (150, 84, 50), "blued": (46, 47, 53), "receiver": (38, 39, 42), "bolt": (172, 170, 164),
        "plastic": (34, 34, 37), "dark": (20, 19, 19), "alloy": (168, 168, 166), "smoke": (92, 88, 78),
        "brass": (206, 168, 84)}
WOOD = {"R1022": (146, 78, 46), "R1022INTL": (170, 100, 58)}


def paint(maps, kind, name):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, m in enumerate(MATS):
        col[mat == i] = BASE[m]
    x, L, H = p[..., 0], L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.55
    is_ = lambda m: mat == MATS.index(m)
    grain = np.ones(L.shape, np.float32)
    if kind == "gun":
        w = is_("wood")
        col[w] = WOOD[name]
        # the grain runs along the stock, bending with slow swells; a few dark growth lines, fine pores
        swell = 16.0 * (kit.vnoise(p * np.array([0.4, 0.22, 1.0]), 34.0, 7) - 0.5) + 5.0 * (kit.vnoise(p * np.array([0.4, 0.3, 1.0]), 11.0, 9) - 0.5)
        t = H + swell + 0.16 * (L - 700.0) * (L > 700.0)
        ring = np.sin(t * 2 * np.pi / 9.5) * 0.5 + np.sin(t * 2 * np.pi / 4.1 + 1.3) * 0.3
        grain = 0.95 + 0.085 * ring + 0.2 * (kit.vnoise(p * np.array([1.0, 0.06, 1.0]), 1.5, 8) - 0.5)
        pores = kit.vnoise(p * np.array([1.0, 0.09, 1.0]), 0.9, 12) > (0.76 if name == "R1022" else 0.73)
        grain = np.where(pores, grain * (0.87 if name == "R1022" else 0.85), grain)
        grain *= 0.93 + 0.14 * kit.vnoise(p, 60.0, 5)
        col[w] *= grain[w][:, None]
        col[w] += (np.clip(grain - 1.0, 0, 1)[w] * 60.0)[:, None] * np.array([1.0, 0.7, 0.4])
        base = is_("blued") & (n[..., 2] > 0.6) & (H > 117.0) & (L > 448) & (L < 568)
        for sl in (462.0, 492.0, 524.0, 554.0):
            r = np.hypot(L - sl, x)
            col[base & (np.abs(r - 3.1) < 0.45)] = (20, 20, 22)
            col[base & (r < 2.7) & (np.abs(x) < 0.55)] = (18, 18, 19)
        rec = is_("receiver") & side & (H > 96.0)
        for pl, ph in ((473.0, 100.8), (561.0, 100.8)):                               # the action's cross pins
            col[rec & (np.abs(np.hypot(L - pl, H - ph) - 2.4) < 0.4)] = (24, 24, 26)
        saf = is_("blued") & side & (np.hypot(L - 549.7, H - 54.0) < 3.9)
        col[saf & (np.abs(np.hypot(L - 549.7, H - 54.0) - 2.9) < 0.5)] = (24, 24, 26)
        pl = is_("plastic") & (L > 900.0) & (n[..., 1] < -0.6)
        col[pl & (np.mod(H, 2.4) < 0.9)] *= 0.55
    if kind == "bolt":
        b = is_("bolt")
        col[b] *= (0.92 + 0.14 * kit.vnoise(p * np.array([1.0, 0.12, 2.0]), 0.8, 6))[b][:, None]
    if kind == "mag":
        y0, z0 = sg.P(*MAG_POINT)
        Lm, Hm = L - y0, H + z0                                                       # back to the gun's frame
        if name in CURVED:
            m = CURVED[name]
            a0 = math.radians(m["a"][0])
            cL, cH = 487.0 - m["R"] * math.cos(a0), 64.0 + m["R"] * math.sin(a0)       # the arc's centre
            rr = np.hypot(Lm - cL, Hm - cH) - m["R"]
            ang = np.degrees(np.arctan2(cH - Hm, Lm - cL))
            sm = is_("smoke") & side
            if m["mat"] == "smoke":
                col[sm & (np.abs(rr) < 11.0) & (Hm < 53.0)] *= 1.22
                col[sm & (np.abs(np.abs(rr) - 11.6) < 0.5) & (Hm < 53.0)] *= 0.6
                col[sm & (np.abs(np.abs(rr) - 8.4) < 0.45) & (Hm < 50.0) & (np.abs(x) > 7)] *= 0.82
                for frac in (0.2, 0.55, 0.88):                                         # the halves' weld studs
                    ac = m["a"][0] + (m["a"][1] - m["a"][0]) * frac
                    q = np.hypot((ang - ac) * math.pi / 180.0 * m["R"], rr)
                    col[sm & (np.abs(q - 3.0) < 0.6)] *= 0.62
            else:
                pan = is_("plastic") & side & (np.abs(rr) < 8.6) & (ang > 17.0) & (ang < 47.0)
                rim = pan & ((np.abs(rr) > 7.9) | (ang < 17.4) | (ang > 46.6))
                col[pan] *= 0.86
                col[rim] *= 0.62
                col[is_("plastic") & (np.abs(ang - 49.8) < 0.18) & (Hm < 50.0)] *= 0.5  # the end cap's joint
                scr = is_("plastic") & side & (np.hypot((ang - 51.6) * math.pi / 180 * m["R"], rr - 8.0) < 1.5)
                col[scr] = (150, 150, 150)
    # shared shading
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    wood = is_("wood")
    col *= (0.95 + 0.1 * (kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4))[..., None]
    col *= (0.88 + 0.22 * np.clip(n[..., 2], -1, 1))[..., None]
    col *= ((0.62 + 0.38 * np.clip(ao_b, 0, 1) ** 1.2) * (0.68 + 0.32 * np.clip(ao_s, 0, 1)))[..., None]
    e = np.clip(edge * 9.0, 0, 1) * np.clip((ao_s - 0.55) / 0.4, 0, 1)
    col += (e * np.where(wood, 6.0, 30.0) * (0.7 + 0.6 * kit.vnoise(p, 2.5, 5)))[..., None]
    return np.clip(col, 0, 255)


def weigh_metal(objects):
    """sg.weighted_normals for all but the wood: there each short ring took its long neighbour's normal whole, and the
    highlight along the wrist broke into steps. The loft's own smooth normals carry it."""
    for ob in objects:
        me = ob.data
        wood = {v for p in me.polygons if me.materials[p.material_index].name.startswith("wood") for v in p.vertices}
        ob.vertex_groups.new(name="wood").add(list(wood), 1.0, 'REPLACE')
        mod = ob.modifiers.new("weighted", 'WEIGHTED_NORMAL')
        mod.mode, mod.weight, mod.keep_sharp = 'FACE_AREA', 100, True
        mod.vertex_group, mod.invert_vertex_group = "wood", True
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        ob.vertex_groups.clear()


def unwrap_gun(objects):
    """kit.unwrap, but the stock laid out by hand: its grain runs along the texture's rows (packed at a slant, as one
    945 mm island, it showed as staircases: the user's review, 2026-12-22) and it is cut in lengths that pack."""
    kit.unwrap(objects, 0.004)
    for o in objects:
        me = o.data
        uv = me.uv_layers.active.data
        for p in me.polygons:
            if not me.materials[p.material_index].name.startswith("wood") or abs(p.normal.y) > 0.8:
                continue
            a = 0 if abs(p.normal.x) > abs(p.normal.z) else 2                 # a side, or the top / underside
            key = (a + (p.normal[a] > 0), int((L0 - p.center.y / K) // 330))
            for li in p.loop_indices:
                c = me.vertices[me.loops[li].vertex_index].co
                uv[li].uv = (c.y / K / 100.0 + 20.0 * key[0], c[2 - a] / K / 100.0 + 20.0 * key[1])
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True, rotate_method='AXIS_ALIGNED', margin=0.003)
    bpy.ops.object.mode_set(mode='OBJECT')


def texture(objects, kinds, names, size, path):
    bake = max(min(size * 4, 2048) if kit.SAMPLES > 8 else size, kit.BAKE)
    col = np.zeros((bake, bake, 3), np.float32)
    cover = np.zeros((bake, bake), bool)
    for ob, kind, name in zip(objects, kinds, names):
        maps = kit.bake_maps(ob, [ob], bake)
        c = paint(maps, kind, name)
        m = maps["cover"]
        col[m] = c[m]
        cover |= m
    kit.save_png(kit.dilate(col, cover, 4 * (bake // size)), size, path)


# ---------------------------------------------------------------------------------------------- points and export
def g(L, H, x=0.0):
    y, z = sg.P(L, H)
    return [round(x * K, 4) + 0.0, round(y * K, 4) + 0.0, round(z * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def points(name):
    m = 0.0 if name == "R1022" else 8.5
    return {"muzzle": {"offset": g(m, BORE), "rotate": [-90.0, 0.0, -180.0]},
            "canon": {"offset": g(m, BORE), "rotate": ZERO},
            "magazine": {"offset": g(*MAG_POINT), "rotate": ZERO},
            "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
            "scope_base_top": {"offset": g(508.0, 118.0), "rotate": ZERO},
            "world": {"offset": [0.0193, 0.1002, 0.0], "rotate": [180.0, 0.0, 180.0]}}


def fresh_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.seed = 0
    scene.cycles.use_denoising = False
    scene.render.bake.margin = 0
    scene.world = bpy.data.worlds.new("w")
    scene.world.color = (0, 0, 0)


def main():
    only = kit.arg("--only", "")
    old = json.load(open(POINTS_JSON)) if os.path.exists(POINTS_JSON) else {}
    bounds = old.get("_bounds", {})

    def note(obs):
        for o in obs:
            bounds[o.name] = kit.bounds_of(o)
            print("%-24s tris %5d  min %s  max %s" % (o.name, bounds[o.name]["tris"], bounds[o.name]["min"], bounds[o.name]["max"]))

    for key, name in (("carbine", "R1022"), ("intl", "R1022INTL")):
        if only in ("", key):
            fresh_scene()
            obs = [build_body(name), build_bolt(name)]
            weigh_metal(obs)
            unwrap_gun(obs)
            texture(obs, ["gun", "bolt"], [name] * 2, 1024, os.path.join(TEX_DIR, name + ".png"))
            note(obs)
            kit.export(obs, os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_%s.fbx" % name))
    if only in ("", "mags"):
        fresh_scene()
        obs = [build_rotary(), build_curved("22LRMagazine25_R1022"), build_curved("22LRMagazine30_R1022")]
        sg.weighted_normals(obs)
        kit.unwrap(obs, 0.008)
        texture(obs, ["mag"] * 3, [o.name for o in obs], 256, os.path.join(TEX_DIR, "22LRMagazines_R1022.png"))
        note(obs)
        kit.export(obs, os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_R1022_magazines.fbx"))
        fresh_scene()
        bx = build_curved("22LRMagazine25_BX25")
        sg.weighted_normals([bx])
        kit.unwrap([bx], 0.012)
        texture([bx], ["mag"], [bx.name], 128, os.path.join(TEX_DIR93, bx.name + ".png"))
        note([bx])
        kit.export([bx], os.path.join(MEDIA93, "models_X/weapons/magazines/GunsOfTienPost93_R1022_BX25.fbx"))
    out = {n: points(n) for n in ("R1022", "R1022INTL")}
    out["_extras"] = {"k": K, "photo_origin_mm": [L0, H0], "bore_mm": BORE}
    out["_bounds"] = bounds
    with open(POINTS_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()
