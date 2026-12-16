"""RSh-12 revolvers (KBP / TsKIB SOO, 12.7x55mm): models and textures for GoM Extension: Guns of Tien's Post-93
add-on (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_rsh12.py [-- --samples 8] [--only early|late|clip]

Writes (M = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    M/models_X/weapons/firearms/GunsOfTienPost93_RSh12.fbx   RSH12_BODY, RSH12_CYLINDER_READY, RSH12_CYLINDER_FIRED,
                                                            RSH12_CYLINDER_OPEN, RSH12_HAMMER_READY, RSH12_HAMMER_FIRED
    M/models_X/weapons/firearms/GunsOfTienPost93_RSh12M.fbx  the same six nodes, RSH12M_*
    M/models_X/weapons/magazines/GunsOfTienPost93_RSh12_clip.fbx  127x55MoonClip5_RSH12 (five rounds in a moon clip)
    M/textures/weapons/GunsOfTienPost93/RSh12.png, RSh12M.png (512), 127x55MoonClip5_RSH12.png (128)
    scripts/post93/rsh12_points.json                         attachment points of both guns (game space)

User, 2026-12-15: "Let's make rsh-12 and VKS". Two real versions were built (CLAUDE.md "RSh-12 and VKS"); the late one
was then DROPPED (user: "let's keep the old rsh12. drop the new one."): its code stays, built only with --only late,
its FBX and textures deleted from the mod.
- RSH12, the early gun (KBP, early 2000s; serial "RSh-12 No 100001"): the long vented shroud with Picatinny rails on top
  and underneath, a fixed front post and rear notch, the cylinder in a faceted housing, a big smooth grip. KBP's
  placard: 357 x 53 x 159 mm, 2.2 kg.
- RSH12M, the late gun (Army-2018, serial "RSh No 130014"; no published designation: "M" is ours): a short frame with
  an open window over a fluted cylinder, a short housing with Picatinny rails on top, both sides and underneath, a
  slotted muzzle brake, a grooved grip.
Both fire from the BOTTOM chamber (the cylinder's axis 15 mm over the bore), swing the cylinder out to the left, are
double action with an exposed hammer.

Built as GoM builds its revolvers (MarzGuns.RHINO, also bottom-firing): the body, the cylinder and the hammer as
separate nodes in the body's own space (no attachment points: GoM's ModelWeaponPart "... cylinder cylinder" finds no
such point and draws them at the origin). CYLINDER_READY / _FIRED (the same: a cylinder advanced one chamber looks as before;
the early gun's housing is not round either) / _OPEN (swung out to the left about the
crane pin); HAMMER_READY (cocked) / _FIRED (down). Modelled upright and turned upside down at export, as GoM's
pistols (build_mp7.turned / handgun hold).

Measuring photos (scripts/post93/photo_edges.py keys; frame (L, H) mm: L back from the muzzle, bore at H 100):
- `rsh12`: KBP's studio photo of the early gun, left side (references/rsh12/e1_kbp_left_fix.png): 1.887 px a mm from
  the top rail's pitch (FFT over 13 teeth). The photo is stretched in height (173 mm against the placard's 159 at the
  rail's scale): the _fix copy is squeezed to 0.92 of its height and then reads 159.4. L from the barrel's crown.
- `rsh12m_r`: the late gun's right side in a hand (Kalashnikov magazine; references/rsh12/l2_kalash_right.jpg): 3.75 px
  a mm from the side rail block's pitch. L from the brake's front. The hand hides the grip and the trigger.
- `rsh12m`: the late gun's left side on yellow cloth (IMFDB RSh12-2.jpg), a little from above: its rear half (cylinder,
  frame, guard, grip, the hammer down) placed in rsh12m_r's frame by the cylinder's faces.
- The early gun's expo photo with KBP's placard (references/rsh12/RSh-12_imfdb.jpg, 3/4 from the front left) and the
  cylinder crane close-up (search/рш_12_револьвер_выставка/17.jpg) for the housing and the crane pin.

Cylinder length: the late cylinder reads 73 mm (rsh12m_r, 275 px at 3.75), 54 mm across; the early housing 67 mm
between its faces (rsh12: L 191.5-258), the cylinder inside it reaching into the frame's front post (to about 75).
A 97 mm STs-130 round cannot fit either: they take the 73 mm PS-12 family.

Estimates, named: every width (no top or front photo of either gun: the placard's 53 mm is the widest part, the
cylinder; frame 30, grip 38, shroud 42 / 38, late housing 42), the early housing's section (vertical sides under the
axis, a roof above: E1's light upper face ends exactly at the axis' height), the crane pin's place (the close-up's
circled pin, at the cylinder's lower left front), the hammer's pivot and travel, the early hammer's cocked pose (no
photo; the late gun's is in rsh12m_r), the moon clip (MTs-569 photo: a five-armed plate, its size a guess), the rounds'
case diameter (17.5 mm).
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

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
FBX_DIR = os.path.join(MEDIA, "models_X/weapons/firearms")
FBX_CLIP = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_RSh12_clip.fbx")
FBX_STOCK = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_RSh12_stock.fbx")
POINTS_JSON = os.path.join(HERE, "rsh12_points.json")

K = 0.000603
K_OLD = 0.00072                       # GoM's pistols: the `world` floor point is scaled from them
kit.K = K
MATS = ["frame", "dark", "steel", "grip", "black", "bright", "brass", "copper", "red"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 0.0, 0.0                     # set per gun (set_origin): the web of the grip under the hammer


def set_origin(L, H):
    global L0, H0
    L0, H0 = L, H
    sg.L0, sg.H0 = L, H


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="frame", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the bore at height H: profile [(L, radius)]."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def disc_x(b, L, H, r, x0, x1, seg=16, mat="black"):
    x0, x1 = sorted((x0, x1))
    b.lathe("x", G(L, H), [(x0, 0.0), (x0, r), (x1, r), (x1, 0.0)], seg=seg, mat=mat)


def circle(L, H, r, n=16):
    return [(L + r * math.cos(2 * math.pi * i / n), H + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def oval(La, Lb, H, r, n=6):
    """A slot from La to Lb, r high either side of H (rounded ends)."""
    pts = [(Lb - r + r * math.cos(-math.pi / 2 + math.pi * i / n), H + r * math.sin(-math.pi / 2 + math.pi * i / n))
           for i in range(n + 1)]
    pts += [(La + r + r * math.cos(math.pi / 2 + math.pi * i / n), H + r * math.sin(math.pi / 2 + math.pi * i / n))
            for i in range(n + 1)]
    return pts


def rail(b, La, Lb, face, mat="black", teeth=2.6, base=2.0, width=21.2, base_w=16.0, down=False):
    """A Picatinny rail along the top (or the bottom, down=True) from La to Lb, its mounting face at H `face`."""
    s = -1.0 if down else 1.0
    kit.picatinny(b, *sorted((P(La, 0)[0], P(Lb, 0)[0])),
                  lambda u, h, y: Vector((u, y, face - H0 + s * h)), base_w=base_w, base_h=base, tooth_w=width,
                  tooth_h=teeth, mat=mat)


def side_rail(b, La, Lb, Hc, xface, side, mat="black"):
    """The late gun's side rail block (rsh12m_r: a plate held by two screws, its crossbars seen end-on as a row of
    teeth along its top and its bottom edge with a plain band between them): the plate on x = side * xface, the band
    and the teeth 2 mm proud of it, crossbars 5 mm long every 10 mm (Picatinny)."""
    slab(b, [(La, Hc - 12.0), (La, Hc + 12.0), (Lb, Hc + 12.0), (Lb, Hc - 12.0)], half=1.4, bevel=0.5, res=0,
         mat=mat, x0=side * (xface + 1.2))
    slab(b, [(La + 1.0, Hc - 5.2), (La + 1.0, Hc + 5.2), (Lb - 1.0, Hc + 5.2), (Lb - 1.0, Hc - 5.2)], half=1.2,
         bevel=0.4, res=0, mat=mat, x0=side * (xface + 3.2))
    L = La + 3.0
    while L + 5.0 <= Lb - 1.0:
        for h0, h1 in ((Hc + 4.8, Hc + 11.6), (Hc - 11.6, Hc - 4.8)):
            slab(b, [(L, h0), (L, h1), (L + 5.0, h1), (L + 5.0, h0)], half=1.2, bevel=0.3, res=0, mat=mat,
                 x0=side * (xface + 3.2))
        L += 10.0


def rotated(ob, axis, pivot, deg):
    """A copy of a finished node turned `deg` about an axis ('x' or 'y', game space) through pivot (game mm)."""
    c = ob.copy()
    c.data = ob.data.copy()
    bpy.context.scene.collection.objects.link(c)
    p = Vector(pivot) * K
    m = Matrix.Rotation(math.radians(deg), 3, axis.upper())
    for v in c.data.vertices:
        g = Vector((v.co.x, v.co.y, -v.co.z)) - p          # mesh data z is game -z
        g = m @ g + p
        v.co = Vector((g.x, g.y, -g.z))
    return c


# ================================================================================================ the early RSh-12
# rsh12 (E1, squeezed): L from the crown, bore H 100. Column and row scans: photo_edges.py rsh12 ...
E = {"name": "RSH12", "tex": "RSh12.png", "fbx": "GunsOfTienPost93_RSh12.fbx",
     "origin": (303.5, 108.0),        # 11 mm behind the back edge's deepest point under the hammer (L 292.5, H 108)
     "cyl_axis": 114.5, "cyl_L": (191.5, 262.0), "cyl_r": 25.0, "crane": (16.0, 88.0)}

E_SHROUD_LOW = [(5.0, 84.0), (5.0, 120.8), (134.6, 120.8), (134.6, 84.0)]
E_SHROUD_UP = [(5.0, 120.0), (5.0, 133.0), (8.0, 136.6), (178.5, 136.6), (178.5, 118.0), (134.0, 118.0),
               (134.0, 120.0)]
E_SLOTS = [(13.0, 43.0), (55.0, 85.0), (97.5, 128.0), (140.0, 169.0)]          # H 123.5-132
E_FRONT_SIGHT = [(10.5, 136.0), (10.5, 143.0), (12.6, 146.8), (25.0, 146.8), (31.0, 140.5), (34.0, 138.6),
                 (38.0, 138.6), (38.0, 136.0)]
# the frame: the bar under the ejector rod, the front post, the bottom under the cylinder, the rear tower and its
# sloping top with the rear sight, the back down to the grip
E_FRAME = [(134.0, 84.0), (134.0, 120.0), (141.0, 120.0), (141.0, 100.0), (177.5, 100.0), (177.5, 110.0), (177.5, 140.0), (235.0, 140.8), (256.0, 142.8),
           (271.0, 146.5), (283.2, 147.2), (284.3, 140.5), (284.8, 116.0), (291.5, 111.0), (294.0, 108.0),
           (298.0, 104.0), (300.0, 96.0), (283.0, 76.0), (281.0, 46.0), (276.0, 50.0), (273.0, 54.0),
           (272.5, 58.0), (273.4, 62.5), (271.8, 67.5), (266.0, 71.4), (255.0, 72.3), (247.5, 72.3), (245.5, 75.0),
           (243.0, 77.6), (222.0, 77.6), (219.0, 78.7), (162.0, 78.7), (158.0, 80.0), (155.0, 82.0), (153.5, 84.0)]
# the top strap over the housing (narrower than the frame's sides)
E_STRAP = [(177.5, 136.0), (177.5, 140.8), (235.0, 140.8), (235.0, 136.0)]
E_REAR_SIGHT = [(235.0, 140.0), (235.0, 143.2), (256.5, 143.2), (256.5, 140.0)]
# pass 1: the front 1 mm forward (L 282 reads 41.7 deep), the bottom at -14.5, the rear 1.2 mm back over H 0-40
E_GRIP = [(281.0, 74.0), (281.3, 44.0), (283.6, 30.0), (284.4, 20.0), (285.0, 6.0), (285.3, -4.0), (286.0, -10.0),
          (287.2, -12.5), (291.0, -14.5), (336.0, -14.5), (341.0, -12.5), (348.2, -10.3), (351.6, -8.0),
          (352.0, -5.0), (351.6, 0.0), (350.4, 8.0), (349.3, 14.0), (347.8, 20.0), (346.3, 28.0), (345.2, 32.0),
          (343.6, 40.0), (342.0, 44.0), (340.4, 48.0), (338.3, 52.0), (336.6, 56.0), (334.5, 60.0), (332.3, 64.0),
          (330.7, 68.0), (329.1, 72.0), (328.3, 75.0), (329.1, 78.0), (330.7, 80.0), (332.3, 82.0), (334.5, 84.0),
          (336.0, 87.0), (336.5, 90.0), (335.5, 92.5), (333.3, 94.0), (328.6, 96.0), (325.0, 99.0), (320.0, 100.5),
          (309.5, 102.0), (298.4, 104.0), (292.0, 104.5), (286.0, 100.0)]
# second rework (user, 2026-12-15: "trigger and trigger guard of rsh 12 is terrible"): the Mk 14's way. Each part's
# CENTRE LINE from the photo's outline scan (trace at 4x, thr 450: the band is 25-90 sum, the studio shadow 600+),
# smoothed (Catmull-Rom) and swept at an even width (sg.ribbon), one band a part, its ends 2+ mm into frame and grip.
# The guard (E1): its outer edge by row (front leg) and by column (bottom, rear) moved in by half the band's 2.6 mm
# (the dark band reads 1.9-3.4 mm: highlights eat its edges), the front leg a soft "(" at L 215-216, the bottom's
# lowest point H 44.6 at L 248, the rear rising into the grip at L 270. The frame's bottom ahead of it is H 75.1 (the
# lit bevel under it reads grey: the 78.7 read before was the bevel), the opening's top 77.6; behind the trigger the
# frame's web slopes from H 69.5 at L 258 down to the guard's rear. Read again over the photo at 16 px a mm (outline
# overlay): the front leg's top sweeps FORWARD into the frame (its outer edge from L 214.4 at H 69.5 to 203.8 at H 78.6:
# the "(" the user describes; the "spur" of the first try was this), the frame's bottom ahead of it H 78.7 (the 75.1 of
# the threshold scan was the grey studio shadow), the rear rises past L 273 and curves forward along under the frame to
# the trigger's slot (the opening's top behind the trigger H 69.5)
E_GUARD_LINE = sg.smooth([(205.5, 80.5), (207.4, 77.6), (211.1, 74.4), (213.9, 71.8), (215.3, 69.8), (215.7, 68.1),
                          (215.89, 65.01), (215.6, 61.77), (215.0, 58.85),
                          (215.26, 56.63), (216.22, 55.43), (217.9, 54.07), (220.06, 52.73), (222.33, 51.55),
                          (224.46, 50.59), (226.46, 49.8), (228.42, 49.1), (230.38, 48.46), (232.34, 47.89),
                          (234.28, 47.41), (236.23, 47.02), (238.18, 46.71), (240.14, 46.46), (242.1, 46.28),
                          (244.07, 46.15), (246.04, 46.06), (247.99, 46.02), (249.93, 46.08), (251.87, 46.23),
                          (253.81, 46.46), (255.73, 46.8), (257.64, 47.27), (259.53, 47.9), (261.41, 48.74),
                          (263.31, 49.83), (265.25, 51.16), (267.24, 52.61), (269.25, 54.03), (271.6, 56.3),
                          (273.1, 59.0), (273.4, 62.0), (272.3, 65.3), (269.9, 67.9), (266.0, 70.0), (261.0, 71.0),
                          (255.0, 71.3), (250.5, 71.9), (247.8, 73.8)], 3)


def ribbon_corner(line, w, corner):
    """sg.ribbon at an even width w, but with the inner (left) edge's first points replaced by `corner` (top first):
    the guard's front leg is one band whose top widens into the frame, its inner edge curving back to the opening's top
    (E1 at 16 px a mm: L 217.6 at H 67.5 to 224.2 at H 75.8) while its outer edge sweeps forward to L 204 at H 78.6."""
    out = sg.ribbon(line, w, w)
    n = len(line)
    left, right = out[:n], out[n:][::-1]
    keep = [pt for pt in left if pt[1] < corner[-1][1]]
    i0 = left.index(keep[0])
    return corner + left[i0:] + right[::-1]


# the guard's outline: ONE band; the top of the front leg widened on its inner side (the photo's dark corner)
E_GUARD = ribbon_corner(E_GUARD_LINE, 2.6, [(226.5, 80.5), (224.2, 75.8), (221.8, 73.9), (219.3, 70.8), (217.6, 67.5)])
# the trigger (E1 at 24 px a mm): a thin blade, its front edge's highlight from (240.9, 78.1) round to the tip pointing
# forward and down at (236.8, 52.4); centre line between its edges, 2.8 mm at the root to 1.9 at the tip, the root in the
# frame's slot (to H 80)
E_TRIGGER_LINE = sg.smooth([(242.2, 80.0), (242.4, 78.4), (244.6, 74.8), (246.6, 71.6), (248.3, 68.2), (249.3, 65.0),
                            (249.4, 62.5), (248.2, 59.8), (246.2, 57.4), (243.6, 55.3), (240.6, 53.6), (238.4, 52.8),
                            (236.9, 52.5)], 3)
# fourth pass (user, 2026-12-15: "thicker on the upper side and thinner on the lower", then a crop of the photo's
# trigger top: "it's thicker..."): no even band any more but the photo's own two edges (photo_edges.py rsh12 --rows,
# 1 mm rows; the bright front face is a gap in the mask, so the front edge is that highlight's front). The blade is
# 4.3-4.8 mm across from H 59 to 67 and ~2.8 at the tip; above H 67 the dark runs back without a break to the frame's
# web and the guard's rear (247.5..261 at H 67-78), so the back edge flares back to L 251 and goes up into the frame
ET_FRONT = sg.smooth([(240.6, 80.5), (241.1, 77.5), (242.4, 75.5), (243.8, 74.0), (244.6, 72.0), (245.6, 70.0),
                      (246.2, 68.0), (246.0, 66.0), (245.5, 63.5), (244.8, 61.5), (243.8, 59.5), (242.4, 57.8),
                      (240.8, 56.4), (239.0, 55.2), (237.4, 54.3), (236.5, 53.4)], 3)
ET_BACK = sg.smooth([(237.6, 52.6), (239.3, 53.1), (241.2, 54.0), (243.0, 55.0), (244.7, 56.0), (246.0, 57.0),
                     (247.1, 58.3), (248.1, 59.6), (248.7, 61.0), (249.2, 62.5), (249.7, 64.0), (250.2, 65.5),
                     (250.6, 67.0), (251.0, 69.0), (251.3, 71.0), (251.3, 74.0), (251.0, 80.5)], 3)
E_TRIGGER = ET_FRONT + [(236.5, 52.8)] + ET_BACK
def fillet(pts, r, n=3, only=None, skip=()):
    """A closed outline with its corners rounded (smoothing pass, user 2026-12-16: "Rsh-12 looks blocky"): each
    corner replaced by a quadratic curve from r / tan(half the angle) before it to as far after it (so about radius r),
    never more than 0.45 of either edge; `only` / `skip` pick corners by index (parts meeting another part keep theirs,
    so no gap opens at the joint). Nearly straight corners stay."""
    out = []
    m = len(pts)
    for i in range(m):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % m]
        ax, ay, bx, by = p0[0] - p1[0], p0[1] - p1[1], p2[0] - p1[0], p2[1] - p1[1]
        la, lb = math.hypot(ax, ay), math.hypot(bx, by)
        th = math.acos(max(-1.0, min(1.0, (ax * bx + ay * by) / (la * lb))))
        if (only is not None and i not in only) or i in skip or th > math.radians(170.0):
            out.append(p1)
            continue
        t = min(r / math.tan(th / 2.0), 0.45 * la, 0.45 * lb)
        a = (p1[0] + ax / la * t, p1[1] + ay / la * t)
        c = (p1[0] + bx / lb * t, p1[1] + by / lb * t)
        for j in range(n + 1):
            u = j / n
            out.append(tuple((1 - u) ** 2 * a[k] + 2 * (1 - u) * u * p1[k] + u * u * c[k] for k in (0, 1)))
    return out


E_HAMMER = [(284.5, 112.0), (289.0, 107.5), (293.0, 108.0), (296.0, 110.5), (299.0, 116.2), (304.0, 119.8), (308.8, 122.8),
            (308.6, 124.4), (302.0, 122.4), (297.0, 120.2), (291.0, 118.2), (284.5, 117.0)]
E_HAMMER_PIVOT = (282.0, 108.0)


def early_body():
    v = E
    b = kit.Builder()
    # the barrel's crown standing out of the shroud's face, the bore in it
    lathe_y(b, BORE, [(-0.3, 0.0), (-0.3, 6.6), (0.3, 7.2), (2.2, 7.2), (2.6, 6.4), (3.4, 6.4), (3.8, 7.2),
                      (10.0, 7.2), (10.0, 0.0)], seg=32, mat="steel")
    # smoothing pass (2026-12-16): every big part's edges rounded in 4 steps (a 1-step bevel is two 45 degree facets,
    # both past build_mp7's 35 degree sharp angle, so they read as hard chamfers) and its exposed outline corners
    # rounded (fillet); corners where it meets another part kept
    slab(b, fillet(E_SHROUD_LOW, 5.0, only=(0,)), half=21.0, bevel=3.0, res=3, mat="frame")
    slab(b, fillet(E_SHROUD_UP, 3.0, only=(1, 2)), half=19.0, bevel=2.6, res=3, mat="frame")
    rail(b, 36.0, 163.0, 136.6, mat="black", teeth=2.6, base=1.8)
    rail(b, 10.5, 150.0, 84.0, mat="black", teeth=3.4, base=1.5, down=True)   # behind the rounded front corner
    slab(b, fillet(E_FRONT_SIGHT, 1.2, only=(1, 2, 3, 4)), half=6.0, bevel=1.0, res=2, mat="black")
    # the ejector rod in the open stretch ahead of the frame's post, its knurled head
    lathe_y(b, 114.0, [(140.0, 0.0), (140.0, 5.4), (141.0, 6.2), (148.5, 6.2), (149.5, 4.6), (180.0, 4.6),
                       (180.0, 0.0)], seg=24, mat="steel")
    slab(b, fillet(E_FRAME, 2.5, skip=(0, 1, 8, 17, 18, 34)), half=15.0, bevel=2.4, res=3, mat="frame")
    # the barrel shows between the frame's bar and the ejector rod ahead of the housing (E1 at 8 px a mm, L 150-190,
    # H 100-107), the shroud's dark inside behind both
    lathe_y(b, BORE, [(134.0, 0.0), (134.0, 7.0), (190.0, 7.0), (190.0, 0.0)], seg=18, mat="black")
    slab(b, [(140.0, 99.0), (140.0, 121.0), (178.0, 121.0), (178.0, 99.0)], half=9.0, bevel=0.5, res=0, mat="dark")
    slab(b, fillet(E_STRAP, 2.0, only=(1,)), half=13.0, bevel=2.0, res=3, mat="frame")
    slab(b, fillet(E_REAR_SIGHT, 1.2, only=(1,)), half=8.0, bevel=0.8, res=2, mat="black")
    # the frame's post ahead of the housing: its upper part (the crane's yoke stands under it, E1 L 179-190)
    slab(b, fillet([(176.0, 121.0), (176.0, 138.0), (188.6, 138.0), (188.6, 121.0)], 3.0, only=(1, 2)), half=22.0,
         bevel=3.0, res=3, mat="frame")
    # the recoil shield behind the housing (a thin gap line between them, E1 / expo)
    slab(b, fillet([(262.6, 88.0), (262.6, 136.0), (284.0, 136.0), (284.0, 88.0)], 3.0), half=22.0, bevel=3.5, res=3,
         mat="frame")
    slab(b, E_GRIP, half=19.0, bevel=8.5, res=5, mat="grip")
    # the guard 6 mm across the gun, the trigger 5 (guesses: no top or front photo), edges rounded
    slab(b, E_GUARD, half=3.0, bevel=0.9, res=2, mat="frame")
    slab(b, E_TRIGGER, half=2.5, bevel=0.7, res=2, mat="black")
    for side in (1, -1):
        disc_x(b, 275.0, 93.2, 3.6, side * 21.0, side * 23.2, seg=16, mat="black")      # the latch screw (E1)
        disc_x(b, 331.0, 39.6, 2.6, side * 18.2, side * 19.8, seg=12, mat="steel")     # the grip screw (E1)
        disc_x(b, 282.0, 108.0, 2.6, side * 14.0, side * 15.8, seg=12, mat="steel")    # the hammer pin
    return b.to_object(v["name"] + "_BODY")


# rework (user, 2026-12-15: "fix ... the cylinder housing"; E1 at 10 px a mm, the expo photo and E4 from the front
# left): an octagon-like block, L 191.5-262 (the rear corners rounded in the side view), its upper faces bevelled steeply
# from the side's top edge at H 114.5, the axis' height (a screw head under it, L 225.5 H 106.5) to a top flat 24 wide at H 134 under the
# strap, with a small raised rib along it; upright sides down to H 94 and a small bottom chamfer to H 91. A flat end plate
# ahead of it (L 188.8-191, a gap line between), the crane's yoke in front of the plate (E1: the lighter block L 179-190)
# and the crane's axis rod with its knob low on the left (E3's circled pin, E1 L 168-180 H 86-94).
# What swings out: no photo of the early gun open. MTs-569's (the late frame) shows a plain round cylinder on the crane;
# on the early gun the housing has gap lines at both ends and a closed left face, so it can only come out with the
# cylinder: the housing is taken for a sleeve on the crane (a guess), and the whole unit swings out to the left.
E_SECTION = [(-12.0, 134.0), (12.0, 134.0), (25.0, 114.5), (25.0, 94.0), (22.0, 91.0), (-22.0, 91.0), (-25.0, 94.0),
             (-25.0, 114.5)]
E_SECTION = fillet(E_SECTION, 3.0)            # smoothing pass (2026-12-16): its eight edges rounded
E_CHAMBER_R, E_CHAMBER_C = 8.2, 14.5          # the chambers: case mouths 8.2 mm round, on a 14.5 mm circle (bottom at the bore)


def scaled(sec, k, centre=112.5):
    return [(x * k, centre + (h - centre) * k) for x, h in sec]


def early_cylinder():
    v = E
    La, Lb = v["cyl_L"]
    ax = v["cyl_axis"]
    b = kit.Builder()
    sg.loft(b, [(La, scaled(E_SECTION, 0.965)), (La + 1.2, E_SECTION), (Lb - 4.0, E_SECTION),
                (Lb - 1.6, scaled(E_SECTION, 0.97)), (Lb, scaled(E_SECTION, 0.9))], mat="dark")
    sleeve = b.to_object(v["name"] + "_CYLINDER_READY")
    # the cylinder's chambers open in both end faces (the cylinder inside the sleeve; its disc painted steel)
    def chambers(spans):
        out = []
        for i in range(5):
            a = math.radians(-90.0 + 72.0 * i)
            cx_, ch_ = E_CHAMBER_C * math.cos(a), ax + E_CHAMBER_C * math.sin(a)
            for L1, L2 in spans:
                c = kit.Builder()
                c.lathe("y", (cx_, 0.0, ch_ - H0), [(L0 - L1, 0.0), (L0 - L1, E_CHAMBER_R), (L0 - L2, E_CHAMBER_R),
                                                   (L0 - L2, 0.0)], seg=16, mat="dark", phase=0.5)
                out.append(c.to_object("ch"))
        return out
    sg.cut(sleeve, chambers(((La - 1.0, La + 6.0), (Lb - 6.0, Lb + 1.0))))
    # the end plate ahead of it, the chambers through it (the bottom one lines up with the barrel)
    pb = kit.Builder()
    sg.loft(pb, [(188.8, scaled(E_SECTION, 0.955)), (189.4, scaled(E_SECTION, 0.985)),
                 (191.0, scaled(E_SECTION, 0.985))], mat="dark")
    plate = sg.cut(pb.to_object("plate"), chambers(((187.8, 192.0),)))
    e = kit.Builder()
    slab(e, [(200.0, 133.0), (200.0, 135.8), (255.0, 135.8), (255.0, 133.0)], half=2.4, bevel=0.5, res=0,
         mat="dark")                                                                         # the rib on the top flat
    for side in (1, -1):
        disc_x(e, 225.5, 106.5, 3.0, side * 24.2, side * 26.0, seg=16, mat="steel")         # the screw head
    cx, cH = v["crane"]
    slab(e, [(179.5, cH - 3.0), (179.5, 121.0), (189.0, 121.0), (189.0, cH - 3.0)], half=6.0, bevel=1.2, res=2,
         mat="dark", x0=cx + 2.0)                                                            # the crane's yoke
    lathe_y(e, ax, [(178.0, 0.0), (178.0, 5.0), (189.0, 5.0), (189.0, 0.0)], seg=14, mat="steel")
    lathe_y(e, cH, [(171.5, 0.0), (171.5, 5.2), (172.5, 5.6), (180.0, 5.6), (180.5, 3.6), (192.0, 3.6),
                    (192.0, 0.0)], seg=16, mat="steel", x=cx)                                 # the crane's rod and knob
    return sg.join(sleeve, [plate, e.to_object("extras")])


def early_hammer():
    b = kit.Builder()
    slab(b, E_HAMMER, half=3.4, bevel=0.8, res=2, mat="black")
    slab(b, [(279.0, 103.0), (279.0, 116.5), (287.0, 116.5), (287.0, 103.0)], half=5.0, bevel=1.0, res=2,
         mat="black")
    return b.to_object(E["name"] + "_HAMMER_FIRED")


# ================================================================================================ the late RSh-12
# rsh12m_r (L2, right side, 3.75 px a mm): L from the brake's front, bore H 100; rsh12m (L1) for the grip, the
# trigger and the hammer down
M = {"name": "RSH12M", "tex": "RSh12M.png", "fbx": "GunsOfTienPost93_RSh12M.fbx",
     "origin": (264.0, 95.0),         # under the hammer, where the grip's hump meets the frame (L1)
     "cyl_axis": 115.0, "cyl_L": (142.5, 216.0), "cyl_r": 27.0, "crane": (16.0, 92.0)}

M_HOUSING = [(38.5, 88.0), (38.5, 124.0), (45.0, 133.0), (57.0, 146.0), (134.0, 146.0), (134.0, 88.0)]
M_WINDOW = [(84.0, 135.0), (88.5, 141.5), (115.0, 141.5), (115.0, 128.5), (90.5, 128.5)]
M_WINDOW_F = [(62.0, 140.5), (64.5, 143.0), (80.0, 143.0), (80.0, 138.5), (66.0, 138.5)]
M_FRONT_SIGHT = [(58.0, 145.0), (58.0, 150.5), (60.0, 152.5), (70.0, 152.5), (72.0, 150.5), (72.0, 145.0)]
M_LOWER_BAR = [(95.0, 82.0), (95.0, 88.5), (145.0, 88.5), (145.0, 73.5), (103.0, 73.5)]
# pass 1 (rsh12m rows): the frame's rear edge upright at L 240.5 from H 95 to 143 (the hammer's spur out behind it),
# the rear sight's blade L 229.6-232.2 to H 152.5, the frame's bottom H 74.5 over the guard
M_FRAME = [(133.0, 73.5), (133.0, 89.0), (218.0, 89.0), (218.0, 141.0), (133.0, 141.0), (133.0, 146.5),
           (229.0, 146.5), (229.6, 152.5), (232.2, 152.5), (232.8, 146.0), (240.5, 143.0), (240.5, 95.0),
           (247.0, 94.0), (250.0, 86.0), (240.0, 80.0), (228.0, 68.0), (147.0, 68.0), (145.0, 73.5)]
M_STRAP = [(133.0, 140.0), (133.0, 146.5), (229.0, 146.5), (229.0, 140.0)]
# pass 1 (rsh12m rows: the grip was 5.5 mm short at the front and 4 at the rear): its edges by row, the finger
# bulge at its top front down to the guard's rear (L 220, H 47), the hump under the hammer out to L 285
M_GRIP = [(224.0, 76.5), (219.5, 76.5), (219.5, 68.0), (218.0, 60.0), (218.5, 52.0), (217.0, 46.0), (218.0, 42.0),
          (221.0, 40.2), (226.0, 40.0), (231.0, 40.0),
          (233.4, 38.0), (234.7, 35.0), (235.5, 30.0), (236.6, 23.0), (237.9, 14.0), (239.1, 5.0), (240.1, -1.0),
          (240.7, -10.0), (242.0, -16.0), (243.0, -22.0), (244.0, -28.0), (245.5, -31.5), (249.0, -33.0),
          (304.0, -33.0), (307.5, -31.0), (306.8, -25.0), (305.2, -19.0), (303.6, -13.0), (301.7, -7.0),
          (300.1, -1.0), (298.5, 5.0), (296.6, 11.0), (294.4, 17.0), (292.5, 23.0), (290.5, 28.0), (288.7, 32.0),
          (286.0, 37.0), (284.2, 41.0), (281.0, 47.0), (279.8, 50.0), (277.9, 53.0), (276.9, 56.0), (276.2, 60.0),
          (276.6, 65.0), (277.6, 68.0), (278.8, 71.0), (280.7, 74.0), (283.6, 77.0), (284.9, 80.0), (284.9, 83.0),
          (283.5, 87.0), (281.0, 90.5), (277.0, 92.6), (270.0, 93.6), (247.0, 94.0), (240.0, 92.0), (232.0, 85.0)]
# second rework (the Mk 14's way, as the early gun's): centre lines from the outline scans, smoothed, swept at an even
# width. The guard (4.0 mm, rsh12m_r reads 3.6-4.4): its front leg and the long bottom from rsh12m_r (the flat view:
# front leg centre L 157.1-157.6 from H 52 to 66, the bottom from H 44.0 at L 167 down to 38.7 at L 200), the short rise
# into the grip from rsh12m (the hand hides it on rsh12m_r; rsh12m reads 1.8 mm higher there, from above: moved down),
# the pin's head at the front leg's top (rsh12m_r: L 158.4, H 65). The leg runs 2.5 mm into the frame (bottom H 68),
# the rear 3.5 into the grip
M_GUARD_LINE = sg.smooth([(157.3, 70.5), (157.4, 66.0), (157.3, 62.0), (157.1, 58.0), (157.3, 55.0), (157.9, 52.2),
                          (159.3, 50.0), (161.0, 48.1), (163.0, 46.4), (165.5, 45.0), (168.0, 43.9), (176.0, 42.1),
                          (185.0, 40.6), (194.0, 39.3), (200.0, 38.8), (203.5, 38.9), (206.5, 39.4), (209.5, 40.6),
                          (212.5, 41.9), (215.5, 43.4), (218.2, 45.7), (220.4, 48.4), (222.0, 50.6)], 3)
M_GUARD = sg.ribbon(M_GUARD_LINE, 4.0, 4.0)
# the trigger (rsh12m rows 50-70: an even blade 1.7-2.1 mm in that view, its centre L 196.8-197.2 from H 58 to 68, then
# forward and down to the rounded tip at (186, 48) that rsh12m at 10 px a mm shows), 2.2 mm, its root into the frame
M_TRIGGER_LINE = sg.smooth([(197.0, 71.0), (196.9, 68.0), (197.0, 64.0), (197.2, 60.0), (196.9, 58.0), (196.1, 56.0),
                            (195.2, 54.0), (193.4, 52.0), (191.4, 50.2), (188.8, 48.8), (186.2, 48.1)], 3)
# third pass (user, 2026-12-15: "thicker on the upper side and thinner on the lower"): 3.6 at the root to 1.6 at the tip
M_TRIGGER = sg.ribbon(M_TRIGGER_LINE, 3.6, 1.6)
# pass 1 (rsh12m rows 110-119): the spur leaves the frame's rear at H 108 and reaches L 261 at H 119-120.5
M_HAMMER = [(234.0, 100.0), (234.0, 114.0), (240.0, 118.5), (247.0, 120.3), (254.0, 120.8), (261.0, 120.6),
            (261.5, 118.3), (253.0, 116.0), (246.0, 113.2), (242.0, 110.0), (241.5, 100.0)]
M_HAMMER_PIVOT = (237.0, 104.0)


def late_body():
    v = M
    b = kit.Builder()
    # pass 5: the brake as its own piece, its port a slot cut down from the top through both sides (rsh12m_r: daylight
    # over H 102 between the front ring and the middle, the brake's lower half whole)
    bb = kit.Builder()
    lathe_y(bb, BORE, [(0.0, 0.0), (0.0, 9.8), (0.8, 10.6), (6.5, 10.6), (6.5, 9.6), (24.0, 9.6), (24.0, 12.2),
                       (30.5, 12.2), (31.0, 8.4), (40.0, 8.4), (40.0, 0.0)], seg=24, mat="black")
    brake = bb.to_object("brake")
    cb = kit.Builder()
    cb.box(-14.0, 14.0, *sorted((P(6.6, 0)[0], P(14.4, 0)[0])), 97.0 - H0, 115.0 - H0, mat="black")
    sg.cut(brake, [cb.to_object("port")])
    slab(b, M_HOUSING, holes=[M_WINDOW, M_WINDOW_F, oval(50.0, 80.0, 111.0, 3.0)], half=21.0, bevel=1.8, res=1,
         mat="frame")
    rail(b, 70.0, 172.0, 146.0, mat="black", teeth=2.6, base=1.8)
    rail(b, 42.0, 100.0, 88.0, mat="black", teeth=2.5, base=1.0, down=True)
    for side in (1, -1):
        side_rail(b, 46.0, 93.0, 125.0, 21.0, side)
        for sL in (54.0, 86.0):
            disc_x(b, sL, 125.0, 2.4, side * 24.0, side * 25.0, seg=12, mat="steel")
    slab(b, M_FRONT_SIGHT, half=5.5, bevel=0.6, res=0, mat="black")
    # the rod seen through the slot under the side rail
    lathe_y(b, 111.0, [(44.0, 0.0), (44.0, 2.6), (130.0, 2.6), (130.0, 0.0)], seg=12, mat="steel")
    slab(b, M_LOWER_BAR, half=15.0, bevel=1.4, res=1, mat="frame")
    slab(b, M_FRAME, holes=[], half=15.0, bevel=1.4, res=1, mat="frame")
    slab(b, M_STRAP, half=13.0, bevel=1.5, res=1, mat="frame")
    # the window's walls: the frame's front post and its rear (recoil shield) as wide as the cylinder
    slab(b, [(133.0, 86.0), (133.0, 141.0), (143.0, 141.0), (143.0, 86.0)], half=24.0, bevel=2.0, res=1, mat="frame")
    slab(b, [(216.0, 86.0), (216.0, 141.0), (229.0, 141.0), (229.0, 86.0)], half=24.0, bevel=2.5, res=1, mat="frame")
    slab(b, M_GRIP, half=17.0, bevel=7.5, res=5, mat="grip")
    # the guard 6 mm across, the trigger 5 (guesses), edges rounded; the trigger's tip rounded off
    slab(b, M_GUARD, half=3.0, bevel=0.9, res=2, mat="frame")
    slab(b, M_TRIGGER, half=2.5, bevel=0.7, res=2, mat="black")
    slab(b, circle(186.2, 48.1, 1.1, 12), half=2.5, bevel=0.5, res=1, mat="black")
    for side in (1, -1):
        for sL, sH in ((115.0, 82.0), (125.0, 82.0)):
            disc_x(b, sL, sH, 2.6, side * 15.0, side * 16.2, seg=12, mat="steel")
        disc_x(b, 158.4, 65.0, 2.2, side * 2.6, side * 3.7, seg=14, mat="steel")         # the guard's pin head
        disc_x(b, 263.0, 51.0, 2.6, side * 16.2, side * 17.8, seg=12, mat="steel")       # grip screws (L1)
        disc_x(b, 271.0, 3.0, 2.6, side * 16.2, side * 17.8, seg=12, mat="steel")
        disc_x(b, M_HAMMER_PIVOT[0], M_HAMMER_PIVOT[1], 2.4, side * 14.0, side * 15.6, seg=12, mat="steel")
    return sg.join(b.to_object(v["name"] + "_BODY"), [brake])


def late_cylinder():
    v = M
    La, Lb = v["cyl_L"]
    ax, r = v["cyl_axis"], v["cyl_r"]
    b = kit.Builder()
    lathe_y(b, ax, [(La, 0.0), (La, r - 2.0), (La + 2.0, r), (Lb - 1.5, r), (Lb, r - 1.5), (Lb, 0.0)], seg=40,
            mat="steel")
    ob = b.to_object(v["name"] + "_CYLINDER_READY")
    # five flutes (L2: L 146-213), cut along the cylinder between the chambers (one chamber straight down)
    cutters = []
    for i in range(5):
        a = math.radians(-90.0 + 36.0 + 72.0 * i)
        c = kit.Builder()
        c.lathe("y", ((r + 2.2) * math.cos(a), 0.0, ax - H0 + (r + 2.2) * math.sin(a)),
                [(L0 - 146.5, 0.0), (L0 - 146.5, 4.6), (L0 - 212.5, 4.6), (L0 - 212.5, 0.0)], seg=12, mat="steel",
                phase=0.5)
        cutters.append(c.to_object("flute%d" % i))
    sg.cut(ob, cutters)
    # the crane's arm in front of the cylinder down to its pin, the cylinder's front axle
    cx, cH = v["crane"]
    b = kit.Builder()
    slab(b, [(137.5, cH - 4.0), (137.5, ax + 4.0), (142.8, ax + 4.0), (142.8, cH - 4.0)], half=4.0, bevel=0.8,
         res=0, mat="dark", x0=cx - 3.0)
    lathe_y(b, ax, [(134.5, 0.0), (134.5, 6.0), (143.5, 6.0), (143.5, 0.0)], seg=14, mat="steel")
    lathe_y(b, cH, [(135.0, 0.0), (135.0, 4.5), (143.0, 4.5), (143.0, 0.0)], seg=14, mat="steel", x=cx + 6.0)
    return sg.join(ob, [b.to_object("crane")])


def late_hammer():
    b = kit.Builder()
    slab(b, M_HAMMER, half=3.4, bevel=0.6, res=1, mat="black")
    return b.to_object(M["name"] + "_HAMMER_FIRED")


# ================================================================================================ the moon clip
def build_clip():
    """Five rounds in a moon clip (MTs-569 photo: a thin five-armed plate under the case heads), drawn in its own
    space: origin at the plate's centre, the rounds along +Y (bullets forward), as GoM's speed loaders. The rounds are
    the 73 mm PS-12 (case 55 x 17.5 mm a guess, the heavy bullet's round nose)."""
    b = kit.Builder()
    rc = 15.0                                              # the chambers' circle (the cylinder's)
    pts = []
    for i in range(20):
        a = 2 * math.pi * i / 20
        rr = 21.5 if i % 4 in (0,) else (17.5 if i % 4 in (1, 3) else 12.0)
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    b.prism("y", pts, -1.0, 0.6, mat="steel", bevel=0.2)
    for i in range(5):
        a = 2 * math.pi * i / 5
        x, z = rc * math.cos(a), rc * math.sin(a)
        b.lathe("y", (x, 0.0, z), [(-1.2, 0.0), (-1.2, 8.75), (55.0, 8.75), (55.0, 0.0)], seg=14, mat="brass",
                phase=0.5)
        b.lathe("y", (x, 0.0, z), [(54.0, 0.0), (54.0, 6.35), (62.0, 6.35), (68.0, 5.0), (71.5, 2.6), (73.0, 0.0)],
                seg=14, mat="copper", phase=0.5)
    return b.to_object("127x55MoonClip5_RSH12")


# ================================================================================================ painting
BASE = {"frame": (64, 66, 70), "dark": (46, 47, 50), "steel": (120, 118, 114), "grip": (38, 38, 40),
        "black": (30, 30, 32), "bright": (170, 170, 168), "brass": (178, 142, 72), "copper": (176, 104, 66),
        "red": (210, 40, 30)}
BASE_M = dict(BASE, frame=(52, 53, 56), dark=(40, 41, 43), steel=(108, 104, 98), grip=(30, 30, 32))


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.93 + 0.14 * mott)[..., None]
    col *= (0.86 + 0.3 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 34.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def paint(maps, kind, v):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    base = BASE_M if v is M else BASE
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = base[name]
    x, L, H = p[..., 0], L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    frame = mat == MATS.index("frame")
    blk = mat == MATS.index("black")
    if kind == "body" and v is E:
        sw = frame & side & (np.abs(x) > 17.5)
        for a, c in E_SLOTS:                                  # the shroud's slots (dark, the far wall lit inside)
            m = sw & (L > a) & (L < c) & (H > 123.5) & (H < 132.0) & kit.rounded_rect(L, H, a, c, 123.5, 132.0, 4.2)
            col[m] = 16
            col[m & (H < 128.0) & (L > a + 7.0)] = (92, 92, 94)
        m = sw & kit.rounded_rect(L, H, 35.0, 56.0, 108.0, 113.2, 2.6)
        col[m] = 14
        col[m & (L > 47.0)] = (100, 100, 102)
        col[frame & side & (np.abs(H - 120.6) < 0.5) & (L < 134.0)] = (140, 140, 144)      # the ledge's lit edge
        col[blk & (H > 145.5) & (L > 14.0) & (L < 22.0) & (np.abs(x) < 2.0)] = (210, 40, 30)  # the red insert
        col[blk & (L > 235.0) & (L < 256.5) & (H > 140.5) & (np.mod(L, 2.6) < 1.0)] *= 0.55   # rear sight knurl
        # markings on the left side over the guard: "RSh-12 No 100001", a white line under the housing
        mk = frame & (n[..., 0] > 0.6) & (np.abs(x) > 14.0)
        col[mk & (L > 197.0) & (L < 258.0) & (np.abs(H - 82.5) < 0.6)] = (200, 200, 196)
        col[mk & (L > 222.0) & (L < 258.0) & (H > 76.5) & (H < 80.5) & (kit.vnoise(p, 0.7, 9) > 0.5)] = (170, 170, 166)
        col[blk & (n[..., 1] > 0.6) & (np.hypot(x, H - BORE) < 5.4) & (L < 1.0)] = 6       # the bore
    if kind == "body" and v is M:
        # the serial on the left, "RSh N130014" in white (L1), the screws' bright dots
        mk = frame & (n[..., 0] > 0.6) & (np.abs(x) > 14.0)
        col[mk & (L > 177.0) & (L < 211.0) & (H > 80.5) & (H < 85.5) & (kit.vnoise(p, 0.6, 9) > 0.45)] = (210, 210, 206)
        col[blk & (n[..., 1] > 0.6) & (np.hypot(x, H - BORE) < 5.4) & (L < 1.0)] = 6
        col[blk & (L > 6.5) & (L < 14.0) & (np.hypot(x, H - BORE) < 6.2)] = 20
        grip = (mat == MATS.index("grip")) & side & (H < 70.0) & (H > -28.0) & (L > 250.0) & (L < 298.0)
        # the grip's diagonal grooves (L1)
        col[grip & (np.mod((L - 240.0) * 0.85 + (H - 0.0) * 0.5, 4.2) < 1.6)] *= 0.62
    if kind == "body":
        grip = (mat == MATS.index("grip")) & side
        col[grip & (kit.vnoise(p, 0.8, 4) > 0.58)] *= 0.9
    if kind == "cyl" and v is E:
        dk = mat == MATS.index("dark")
        ax = E["cyl_axis"]
        col[dk & (n[..., 2] > 0.3) & (H > 114.0)] = (84, 86, 90)                   # the bevelled upper faces, lit (E1)
        ends = dk & (np.abs(n[..., 1]) > 0.7) & (L > 188.5) & (np.hypot(x, H - ax) < 22.5)
        col[ends] = (112, 110, 106)                                                 # the cylinder's faces, steel
        col[ends & (np.abs(np.hypot(x, H - ax) - 22.5) < 0.6)] = 20                 # the gap round it
        col[dk & (np.abs(n[..., 1]) < 0.7) & (L > 190.0) & (np.hypot(x, H - ax) < 23.0)
            & ((L < 191.5 + 6.0) | (L > 262.0 - 6.0))] = 14                         # inside the chambers
        col[dk & (n[..., 2] > 0.3) & (H > 128.0) & (np.abs(L - 225.5) < 2.6) & (np.abs(np.abs(x) - 15.0) < 1.6)] = 22
        col[(mat == MATS.index("steel")) & side & (np.abs(L - 225.5) < 2.4) & (np.abs(H - 106.5) < 0.45)] = 30  # slot
    if kind == "cyl" and v is M:
        st = mat == MATS.index("steel")
        ax = M["cyl_axis"]
        ang = np.arctan2(H - ax, x)
        col[st & (np.abs(n[..., 1]) > 0.6) & (np.hypot(x, H - ax) < 6.0)] = 40
        for i in range(5):                                    # the chambers' mouths on the front face
            a = math.radians(-90.0 + 72.0 * i)
            cx_, ch_ = 15.0 * math.cos(a), ax + 15.0 * math.sin(a)
            m = st & (np.abs(n[..., 1]) > 0.6) & (np.hypot(x - cx_, H - ch_) < 8.2)
            col[m] = 22
        brushed = 0.92 + 0.16 * kit.vnoise(p * np.array([4.0, 0.2, 4.0]), 1.0, 7)
        sel = st & (np.abs(n[..., 1]) < 0.5)
        col[sel] *= brushed[sel][:, None]
    if kind == "stock":
        rub = mat == MATS.index("grip")
        for ha, hb in ((33.0, 43.0), (55.0, 67.0), (77.0, 91.0), (113.0, 121.0)):   # the butt plate's side recesses
            La, Ha = _sh(289.6, ha)
            Lb, Hb = _sh(294.5, hb)
            col[rub & side & kit.rounded_rect(L, H, La, Lb, Ha, Hb, 2.4)] = 14
        Lk, Hk = _sh(221.0, 94.0)                                                        # the knob's knurl
        rim = (mat == MATS.index("black")) & (np.abs(n[..., 0]) < 0.5)
        col[rim & (np.mod(np.degrees(np.arctan2(H - Hk, L - Lk)), 15.0) < 6.0)] *= 0.5
        col[(mat == MATS.index("dark")) & (kit.vnoise(p, 0.9, 6) > 0.62)] *= 0.92       # anodizing's mottle
    if kind == "clip":
        pass
    col = common(maps, col)
    return np.clip(col, 0, 255)


def texture(objects, kinds, size, path, v):
    bake = max(size * 4, kit.BAKE)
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


# ================================================================================================ the stock
# User, 2026-12-16: KBP's own stock (on its 2014 placard: 462 folded, 679 open) was never photographed, so the gun takes
# the real skeleton stock of the MTs-569 carbine (the same frame family; it slides into the grip's base, as the early
# gun's slotted grip plate allows), fixed, sized so the gun reaches the placard's 679 mm open. Measured on
# references/rsh12/search/mts_569_carbine/02.jpg (the carbine's right side, flat, 1200 px) at 1.350 px a mm from the
# handguard's side rail (13.50 px a pitch, zero-padded FFT of the crossbars): stock frame (s, h) mm, s back from where
# the arm leaves the grip's rear edge (photo x 430), h up from the arm's bottom row (photo y 322); read on 6x crops with
# a 5 mm grid (references/rsh12/grids/stock_g_arm / _mid / _rear.png). The real stock reaches 298.5 mm behind
# the grip (the butt plate's rear); the RSh-12 needs 327 (679 - its 352): the arm's straight run is 28.5 mm longer
# (STRETCH), the frame, comb and plate keep the photo's sizes. Guesses, named: every width (no top or rear photo: arm 22, frame
# 18, comb 36, plate 40 mm), the arm's length inside the grip (22 mm), the comb's lug.
STOCK_O = (352.0, -13.0)                # the arm's bottom where it leaves the grip's rear edge (1.5 over its base)
STRETCH = 28.5


def _sh(s, h):
    """MTs-569 stock (s, h) -> the early gun's (L, H), the arm's straight run lengthened by STRETCH."""
    return (STOCK_O[0] + s + (STRETCH if s >= 36.0 else 0.0), STOCK_O[1] + h - 1.0)


def _sl(pts):
    return [_sh(s, h) for s, h in pts]


def build_stock():
    b = kit.Builder()
    # the plate: the arm (from inside the grip), its bend, the lower bar, the diagonal strut, the top bar, the inner and
    # rear posts; the two windows and the lower bar's four slots go through
    frame = [(-22.0, 1.0), (37.0, 1.0), (75.0, 17.5), (279.0, 17.5), (280.5, 14.0), (280.5, 104.0), (167.0, 104.0),
             (116.5, 56.0), (116.5, 42.0), (112.0, 36.5), (81.0, 36.5), (40.0, 17.0), (-22.0, 17.0)]
    big = [(131.5, 37.5), (131.5, 59.0), (166.5, 93.0), (200.0, 93.0), (200.0, 37.5)]
    rear = [(217.5, 37.5), (217.5, 92.6), (254.0, 92.6), (254.0, 37.5)]
    slots = [oval(a, c, 26.0, 3.5) for a, c in ((83.0, 110.5), (124.0, 148.0), (160.0, 187.0), (196.4, 224.6))]
    holes = [_sl(fillet(big, 3.0)), _sl(fillet(rear, 3.0))] + [_sl(sl) for sl in slots]
    slab(b, _sl(fillet(frame, 3.0, skip=(0, 12))), holes, half=9.0, bevel=1.6, res=2, mat="dark")
    # the arm is wider than the plate (the photo from behind the grip: about two thirds of the grip's width)
    slab(b, _sl([(-22.0, 1.0), (37.0, 1.0), (75.0, 17.5), (90.0, 17.5), (90.0, 30.0), (81.0, 36.0), (40.0, 17.0),
                 (-22.0, 17.0)]), half=11.0, bevel=1.6, res=2, mat="dark")
    # the butt plate (rubber, a hole a side for its screws read as four recesses) and the comb on two posts
    slab(b, _sl(fillet([(278.0, 12.7), (278.0, 126.3), (298.5, 126.3), (298.5, 12.7)], 7.0)), half=20.0, bevel=4.0,
         res=3, mat="grip")
    slab(b, _sl(fillet([(146.0, 126.0), (146.0, 134.0), (152.0, 140.0), (279.0, 140.0), (279.0, 126.0)], 4.0,
                       skip=(4,))), half=18.0, bevel=3.0, res=3, mat="grip")
    slab(b, _sl([(205.0, 117.0), (205.0, 127.0), (233.0, 127.0), (233.0, 117.0)]), half=8.0, bevel=1.0, res=1,
         mat="dark")
    for s in (191.0, 266.0):            # the comb's posts, from inside the top bar into the comb
        L, Ha = _sh(s, 101.0)
        Hb = _sh(s, 128.0)[1]
        b.lathe("z", G(L, 0.0), [(Ha, 0.0), (Ha, 2.6), (Hb, 2.6), (Hb, 0.0)], seg=12, mat="steel")
    # the comb's locking knob (knurled, on the right) and the stud behind the rear window (right)
    for (s, h), r, a, c, mat in (((221.0, 94.0), 12.5, 9.0, 17.0, "black"), ((255.0, 65.0), 7.0, 9.0, 16.5, "steel")):
        L, H = _sh(s, h)
        disc_x(b, L, H, r, -a + 1.0, -c, seg=24 if r > 10 else 16, mat=mat)
    ob = b.to_object("RSH12_STOCK")
    return ob


# ================================================================================================ points
def g(L, H, x=0.0):
    y, z = P(L, H)
    return [round(x * K, 4) + 0.0, round(y * K, 4) + 0.0, round(z * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def gun_points(v):
    """Upright points (turned for the handgun hold by kit.turned). GoM's revolver set (muzzle, world, rail_up, scope,
    scope_large as its SW629) plus our rails: the MP7A2's relations for an integral rail (rail_up 5.5 mm and scope
    3.2 mm game under the crossbar tops' game height, i.e. GoM's Picatinny_Rail_Up and its MP5 scope)."""
    early = v is E
    top = (136.6 if early else 146.0) + 1.8 + 2.6 - 1.0     # crossbar tops: face + base + teeth - 1 (picatinny())
    bottom = (84.0 if early else 88.0) - 1.0 - 2.5 + 1.0    # crossbar bottoms of the bottom rail
    oL = 120.0 if early else 115.0                          # optics over the shroud / housing's rear half
    fL = 60.0 if early else 70.0                            # where a vertical grip or a light sits underneath
    tz = (top - H0) * K
    bz = (bottom - H0) * K
    pts = {
        "muzzle": {"offset": g(0.0, BORE), "rotate": [-90.0, 0.0, -180.0]},
        # the ASh-12's mount and cans (user, 2026-12-16): 4 mm ahead of the crown (9 of the shroud's face), so the
        # compact can's shoulder cone (9 mm deep, built for the ASh-12's wide handguard) stands clear of the narrow
        # shroud instead of poking out of its sides; the long can's flat rear then leaves 8 mm of the mount's
        # collar showing, as a can on a thread adapter
        "canon": {"offset": g(-4.0 if early else 0.0, BORE), "rotate": ZERO},
        "rail_up": {"offset": [0.0, round((L0 - oL) * K, 4), round(tz - 0.0055, 4)]},
        "scope": {"offset": [0.0, round((L0 - oL) * K, 4), round(tz - 0.0032, 4)]},
        "scope_large": {"offset": [0.0, round((L0 - oL) * K, 4), round(tz - 0.0044, 4)]},
        "rail_down": {"offset": [0.0, round((L0 - fL) * K, 4), round(bz + 0.0055, 4)]},
        "foregrip": {"offset": [0.0, round((L0 - fL) * K, 4), round(bz + 0.003, 4)]},
        "underbarrel": {"offset": [0.0, round((L0 - fL) * K, 4), round(bz, 4)]},
        "cylinder": {"offset": ZERO},
        "hammer": {"offset": ZERO},
    }
    if not early:
        side = 21.0 + 4.4                                    # side rail crossbar faces (side_rail)
        ry = round((L0 - 69.5) * K, 4)
        rz = round((125.0 - H0) * K, 4)
        pts["rail_left"] = {"offset": [round(side * K - 0.0055, 4), ry, rz]}
        pts["rail_right"] = {"offset": [round(-(side * K - 0.0055), 4), ry, rz]}
        pts["light_left"] = {"offset": [round(side * K - 0.0055 + 0.0062, 4), ry, rz]}
        pts["laser_right"] = {"offset": [round(-(side * K - 0.0055 + 0.0073), 4), ry, round(rz - 0.0008, 4)]}
    if early:                            # the MTs-569 stock (RSH12_STOCK is drawn about this point, turned with the gun)
        pts["stock"] = {"offset": g(*STOCK_O)}
    pts = {k: kit.turned(p_, part=k not in ("cylinder", "hammer")) for k, p_ in pts.items()}
    for k in ("cylinder", "hammer", "canon", "stock"):
        if k not in pts:
            continue
        pts[k]["rotate"] = ZERO
    pts["world"] = {"offset": [round(-0.009 * K / K_OLD, 4), round(0.062 * K / K_OLD, 4), 0.0], "rotate": ZERO}
    return pts


def points(bounds, origins):
    out = {}
    for v in (E, M):
        set_origin(*v["origin"])
        out[v["name"]] = gun_points(v)
    out["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle; modelled upside down as GoM's pistols are: +Z the gun's "
                 "BOTTOM, +X its RIGHT; origin = the web of the grip under the hammer (photo (L, H) mm in _extras)",
        "parts": "<GUN>_CYLINDER_READY / _FIRED / _OPEN and _HAMMER_READY / _FIRED are drawn at the gun's origin "
                 "(GoM's revolver parts: ModelWeaponPart ... cylinder cylinder, MarzGuns.Cylinder_Close / _Open / "
                 "_Reload, Hammer_Close / _Open); `cylinder` and `hammer` are zero points for that",
        "canon": "the muzzle: the early gun's crown, the late gun's brake front (its brake is part of the body)",
        "rails": "rail_up / scope / scope_large on the top rail; rail_down / foregrip / underbarrel on the bottom rail; "
                 "the late gun also rail_left / rail_right / light_left / laser_right on its side rails",
    }
    out["_extras"] = {"k": K, "origins_mm": origins, "bore_mm": BORE,
                      "cylinders": {v["name"]: {"axis_H": v["cyl_axis"], "L": list(v["cyl_L"]), "r": v["cyl_r"],
                                                "crane_x_H": list(v["crane"])} for v in (E, M)}}
    out["_bounds"] = bounds
    return out


# ================================================================================================ main
def build_gun(v, body_fn, cyl_fn, hammer_fn, pivot, cocked):
    set_origin(*v["origin"])
    body, cyl, ham = body_fn(), cyl_fn(), hammer_fn()
    parts = [body, cyl, ham]
    weighted_normals(parts)
    kit.unwrap(parts, 0.004)
    texture(parts, ["body", "cyl", "hammer"], 512, os.path.join(TEX_DIR, v["tex"]), v)
    name = v["name"]
    ax = v["cyl_axis"]
    # fired: the cylinder advanced one chamber (72 degrees) looks as it did, so the node is a copy (GoM names both)
    fired = rotated(cyl, "y", G(0.0, ax), 0.0)
    fired.name = fired.data.name = name + "_CYLINDER_FIRED"
    cx, cH = v["crane"]
    opened = rotated(cyl, "y", G(0.0, cH, cx), 80.0)        # swung out to the left (+X) about the crane pin
    opened.name = opened.data.name = name + "_CYLINDER_OPEN"
    ready = rotated(ham, "x", G(*pivot), cocked)
    ready.name = ready.data.name = name + "_HAMMER_READY"
    nodes = [body, cyl, fired, opened, ready, ham]
    for o in nodes:                                         # upside down, as GoM's pistols
        o.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))
    bounds = {o.name: kit.bounds_of(o) for o in nodes}
    kit.export(nodes, os.path.join(FBX_DIR, v["fbx"]))
    return bounds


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
    if only in ("", "early"):
        bounds.update(build_gun(E, early_body, early_cylinder, early_hammer, E_HAMMER_PIVOT, 28.0))
    if only == "late":      # dropped (user, 2026-12-15): built only when asked, never shipped
        bounds.update(build_gun(M, late_body, late_cylinder, late_hammer, M_HAMMER_PIVOT, 42.0))
    if only in ("", "stock"):
        set_origin(*STOCK_O)
        stock = build_stock()
        weighted_normals([stock])
        kit.unwrap([stock], 0.006)
        texture([stock], ["stock"], 512, os.path.join(TEX_DIR, "RSh12_Stock.png"), E)
        stock.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))     # upside down, as the gun
        bounds[stock.name] = kit.bounds_of(stock)
        kit.export([stock], FBX_STOCK)
    if only in ("", "clip"):
        set_origin(0.0, 0.0)
        clip = build_clip()
        weighted_normals([clip])
        kit.unwrap([clip], 0.01)
        texture([clip], ["clip"], 128, os.path.join(TEX_DIR, "127x55MoonClip5_RSH12.png"), E)
        bounds[clip.name] = kit.bounds_of(clip)
        kit.export([clip], FBX_CLIP)
    old = {}
    if os.path.exists(POINTS_JSON) and only:
        old = json.load(open(POINTS_JSON)).get("_bounds", {})
    old.update(bounds)
    out = points(old, {E["name"]: list(E["origin"]), M["name"]: list(M["origin"])})
    with open(POINTS_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
        fh.write("\n")
    for nm, bd in bounds.items():
        print("%-30s tris %5d  min %s  max %s" % (nm, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
