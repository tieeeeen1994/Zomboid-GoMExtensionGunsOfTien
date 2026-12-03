"""OTs-02 Kiparis model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_kiparis.py -- [--size 1024] [--samples 48] [--debug DIR]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_KIPARIS.fbx            KIPARIS_BODY, KIPARIS_BOLT, KIPARIS_STOCK_FOLDED,
                                                                 KIPARIS_STOCK_DEPLOYED
    M/models_X/weapons/magazines/GunsOfTien_KIPARIS_magazines.fbx 9x18Magazine20_KIPARIS, 9x18Magazine30_KIPARIS
    M/textures/weapons/GunsOfTien/KIPARIS.png                     256
    M/textures/weapons/GunsOfTien/9x18Magazine20_KIPARIS.png      128 (both magazines)
    scripts/kiparis_points.json                                   attachment points (game space)

Tula's OTs-02 Kiparis (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?"), main mod: designed in
1972, made and issued to the Russian MVD from 1991 (Wikipedia), so before July 1993. A compact 9x18mm Makarov
submachine gun: the stamped receiver with the barrel standing out of its front, the magazine in its housing ahead of
the trigger guard, the long grip (an early gun's orange plastic, as the measuring photo's), the cocking knob on the
top's front left, the selector on the left over the guard, and the wire stock folding up and over the receiver so
that its butt frame hangs in front of it with the barrel through it (590 mm open, 317 folded).

Measured on modernfirearms.net's photo of the gun folded (references/kiparis/raw/mf_001.jpg, its left side, 650 px):
1.97 px a mm from its 317 mm folded length (the barrel's front at x 8, the receiver's rear at 633), the bore's
middle at row 89; frame (L, H) mm with L back from the barrel's front and the bore at H 100, read off 5 mm grid crops
(`photo_grid.py references/kiparis/raw/mf_001.jpg 8 89 1.97 ...`). The open stock and the right side are from
mf_000.jpg (open, its suppressor and laser fitted). Widths: receiver 27, grip 28, magazine 22, the stock's two
6.4 mm wire arms 20 apart. Held like a pistol as our Skorpion (GoM's MP5K way): built upright and turned half a turn
about the bore at export with its points; the magazines stay upright and get TURN at their point.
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
sys.path.insert(0, os.path.join(HERE, "post93"))
import build_mp7 as kit  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_KIPARIS.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_KIPARIS_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "kiparis_points.json")

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "dark", "grip", "mag"]
kit.MATS[:] = MATS
ZERO = [0.0, 0.0, 0.0]

BORE = 100.0
L0, H0 = 309.0, 74.0                 # the hollow under the grip's tang (the Skorpion's origin rule)
MAG_TOP = (185.0, 84.0)              # the middle of the magazine's top (its feed lips), up in the housing
MAG_LEN = {20: 120.0, 30: 168.0}     # the 20 as on the photo (down to H -36), the 30 ten rounds of 4.8 mm longer
HINGE = (310.0, 105.0)               # the stock's pin at the receiver's rear
STOCK_OPEN = 189.8                   # degrees up and over: from the folded arm (5.7 degrees over level, forward) to
                                     # the open one (16.6 degrees under level, back, mf_000.jpg): 598 mm open
ARM_X, WIRE_R = 10.0, 3.2
BOLT_TRAVEL = 55.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def G(L, H, x=0.0):
    y, z = P(L, H)
    return Vector((x, y, z))


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def rod(b, a, c, r, seg=10, mat="steel", over=0.0):
    a, c = Vector(a), Vector(c)
    d = c - a
    n = d.length
    rot = Vector((0, 1, 0)).rotation_difference(d / n).to_matrix().to_4x4()
    b.lathe("y", (0, 0, 0), [(-over, 0.0), (-over, r), (n + over, r), (n + over, 0.0)], seg=seg, mat=mat,
            xf=Matrix.Translation(a) @ rot)


# ---------------------------------------------------------------------------------------------- the profiles
# remodel pass 2 (commons_000 / 001, Tula's): the receiver's lower body to its ledge at H 120 along each side, the
# narrower upper section with round shoulders on it
RECEIVER_TOP = [(52.0, 117.0), (52.0, 129.0), (56.0, 131.5), (270.0, 131.5), (272.0, 133.6), (304.0, 133.6),
                (310.0, 130.0), (314.0, 122.0), (314.5, 117.0)]
RECEIVER = [(52.0, 91.0), (52.0, 120.0), (315.5, 120.0), (317.0, 104.0), (313.0, 95.0), (313.0, 80.0), (300.0, 80.0),
            (262.0, 77.0), (248.0, 70.0), (211.0, 68.0), (205.0, 66.0), (166.0, 66.0), (166.0, 72.0), (150.0, 78.0),
            (130.0, 83.0), (100.0, 88.0)]
FRONT_SIGHT = [(52.0, 131.0), (52.0, 137.0), (57.0, 137.0), (58.0, 131.0)]
REAR_SIGHT = [(285.0, 133.0), (285.0, 139.0), (296.0, 139.0), (298.0, 133.0)]
# remodel pass 1 (2026-12-03), off tmp/remodel/kiparis/g_trig.png (mf_001 at 7.9 px a mm): the guard a round loop
# from under the receiver into the grip's front, its little spur forward-down; the slender concave trigger; the
# long crescent selector from its knob
GUARD_LINE = [(209.3, 69.5), (207.0, 62.0), (206.5, 52.5), (207.3, 44.0), (210.0, 38.5), (214.0, 36.6),
              (226.7, 36.3), (238.0, 37.0), (243.2, 38.3), (246.0, 40.5), (250.0, 45.0)]
# the blade hooks forward (mf_001's pixels by scripts/trace_part.py, the shape off Tula's commons_001): wide where it
# leaves the receiver, its rear convex, its front concave, the tip forward and just clear of the guard
TRIGGER = [(240.0, 70.5), (239.6, 64.0), (238.8, 59.0), (237.6, 54.0), (236.3, 49.8), (234.9, 46.0), (233.4, 42.8),
           (231.8, 40.4), (230.2, 39.2), (228.8, 39.0), (228.3, 39.8), (229.6, 41.6), (231.1, 44.4), (232.3, 47.8),
           (232.9, 51.5), (233.0, 55.5), (232.7, 59.5), (232.5, 63.5), (232.5, 70.5)]
GRIP = [(244.5, 70.0), (251.6, 39.7), (261.0, 19.0), (266.7, -8.0), (266.7, -24.0), (272.0, -26.0),
        (308.7, -9.5), (313.5, 8.0), (308.7, 39.7), (310.0, 55.6), (314.0, 76.0), (313.0, 81.0), (300.0, 80.5),
        (266.0, 79.0), (262.0, 77.0)]
SELECTOR = [(240.0, 112.0), (234.0, 106.0), (230.0, 98.0), (228.5, 90.0), (229.0, 82.0), (231.5, 74.0), (235.0, 73.5),
            (233.0, 82.0), (232.5, 90.0), (233.5, 98.0), (237.0, 104.0), (243.0, 108.0), (247.0, 109.0), (247.0, 112.0)]


def band(centre, thick):
    """Outer and inner polylines `thick` apart about a centre line [(L, H)], in game (y, z) (build_m3.py's)."""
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


def build_body():
    b = kit.Builder()
    # the barrel standing out of the receiver's front (its threaded end bright), into the receiver
    b.lathe("y", G(0.0, BORE), [(-60.0, 0.0), (-60.0, 6.2), (-0.8, 6.2), (0.0, 5.4), (0.0, 0.0)], seg=16,
            mat="metal")
    slab(b, RECEIVER, half=13.5, bevel=1.6, res=1)
    slab(b, RECEIVER_TOP, half=11.5, bevel=3.0, res=2)
    slab(b, FRONT_SIGHT, half=1.4, bevel=0.4)
    slab(b, REAR_SIGHT, half=6.0, bevel=0.6, res=1)
    outer, inner = band(GUARD_LINE, 3.2)
    b.strip(outer, inner, -3.0, 3.0, mat="metal")
    rod(b, G(209.0, 39.0), G(220.0, 26.0), 1.3, seg=8, mat="metal", over=0.6)
    slab(b, TRIGGER, half=2.6, bevel=0.7, res=2, mat="metal")
    slab(b, GRIP, half=14.0, bevel=7.5, res=3, mat="grip")
    slab(b, SELECTOR, half=0.9, bevel=0.3, res=1, mat="metal", x0=14.2)
    b.lathe("x", G(244.0, 109.0), [(13.0, 0.0), (13.0, 4.5), (16.0, 4.5), (16.0, 0.0)], seg=12, mat="metal")
    # the take-down button over the grip (left)
    b.lathe("x", G(259.5, 81.5), [(13.0, 0.0), (13.0, 4.2), (15.2, 4.2), (15.2, 0.0)], seg=14, mat="metal")
    # the stock's hinge: a pin through two lugs at the receiver's rear
    b.lathe("x", G(*HINGE), [(-14.5, 0.0), (-14.5, 4.2), (14.5, 4.2), (14.5, 0.0)], seg=14, mat="metal")
    return b.to_object("KIPARIS_BODY")


def build_bolt():
    """The cocking knob on the top's front left (it rides with the bolt, `bolt_fired` BOLT_TRAVEL back)."""
    b = kit.Builder()
    b.lathe("z", G(61.0, 131.0, 6.0), [(0.0, 0.0), (0.0, 4.5), (6.5, 4.5), (7.5, 3.6), (7.5, 0.0)], seg=12,
            mat="metal")
    return b.to_object("KIPARIS_BOLT")


def stock_frame():
    """The wire stock folded, as on the photo: [(a, c)] rod ends (game mm), from the pin along the top to the butt
    frame hanging in front of the receiver."""
    rods = []
    for s in (1, -1):
        x = s * ARM_X
        pts = [G(*HINGE, x), G(300.0, 134.5, x), G(64.0, 136.0, x), G(25.0, 137.0, x), G(35.0, 71.0, x),
               G(43.0, 71.0, x), G(70.0, 127.0, x)]
        rods += list(zip(pts, pts[1:]))
        rods.append((G(32.0, 107.5, x), G(61.0, 107.5, x)))          # pass 3: the bar between the legs (g_butt.png)
    for L, H in ((24.0, 137.0), (33.0, 72.0), (42.0, 72.0)):
        rods.append((G(L, H, ARM_X), G(L, H, -ARM_X)))
    return rods


def build_stock(deployed):
    b = kit.Builder()
    pv = G(*HINGE)
    xf = (Matrix.Translation(pv) @ Matrix.Rotation(math.radians(STOCK_OPEN), 4, 'X') @ Matrix.Translation(-pv)
          if deployed else Matrix.Identity(4))
    for a, c in stock_frame():
        rod(b, xf @ a, xf @ c, WIRE_R, seg=10, over=WIRE_R * 0.6)
    # the butt's pad across the frame's lower bar, turned with the rods
    # remodel pass 3 (g_butt.png, 11.8 px a mm): the stamped butt is solid where its legs meet, below H 93, and has
    # a gusset in its top corner down to H 122 (side plates over each frame)
    pad = [(31.0, 66.0), (47.0, 66.0), (49.0, 72.0), (51.5, 94.0), (34.0, 94.0), (33.0, 76.0)]
    for v in kit.slab(b, PL(pad), [], ARM_X + 3.0, 1.2, 1, "dark", 0.0):
        v.co = xf @ v.co
    for x in (ARM_X, -ARM_X):
        for v in kit.slab(b, PL([(24.0, 138.0), (62.0, 137.5), (58.0, 122.0), (28.0, 122.0)]), [], 1.6, 0.5, 1,
                          "steel", x):
            v.co = xf @ v.co
    return b.to_object("KIPARIS_STOCK_DEPLOYED" if deployed else "KIPARIS_STOCK_FOLDED")


def build_magazine(rounds):
    b = kit.Builder()
    n = MAG_LEN[rounds]
    mL, mH = MAG_TOP
    front, back = 169.0, 201.0
    out = [(front, mH), (back, mH), (back, mH - n + 4.0), (front, mH - n + 4.0)]
    base = [(front - 1.2, mH - n + 5.0), (back + 1.2, mH - n + 5.0), (back + 1.2, mH - n), (front - 1.2, mH - n)]
    for poly, half, mat in ((out, 11.0, "mag"), (base, 11.8, "mag")):
        kit.slab(b, [(mL - L, H - mH) for L, H in poly], [], half, 1.2, 1, mat, 0.0)
    b.lathe("y", (0.0, 0.0, -4.5), [(-8.0, 0.0), (-8.0, 4.4), (6.0, 4.4), (8.5, 3.6), (12.0, 0.0)], seg=10,
            mat="metal")
    return b.to_object("9x18Magazine%d_KIPARIS" % rounds)


BASE = {"steel": (44, 45, 47), "metal": (58, 59, 62), "dark": (24, 24, 25), "grip": (196, 118, 34),
        "mag": (42, 43, 45)}


def common(maps, col):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.97 + 0.1 * np.clip(n[..., 2], -1, 1))[..., None]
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
    grip = mat == MATS.index("grip")
    # the grip's translucent orange plastic, its slanted grooves on the sides
    col[grip] *= (0.82 + 0.3 * kit.vnoise(p * np.array([1.0, 1.0, 1.0]), 0.8, 9))[grip][..., None]
    col[grip & side & (H < 52.0) & (H > -14.0) & (np.mod(H + 0.32 * L, 6.4) < 1.1)] *= 0.62
    steel = (mat == MATS.index("steel")) | (mat == MATS.index("metal"))
    if kind == "body":
        col[(mat == MATS.index("metal")) & (L < 14.0) & (np.hypot(p[..., 0], H - BORE) > 4.5)] = (150, 150, 152)
        col[(mat == MATS.index("metal")) & (L < 1.0) & (np.hypot(p[..., 0], H - BORE) < 4.6)] = 8      # the bore
        # the ejection port on the right, the receiver's pressed seam and pins
        col[steel & (n[..., 0] < -0.6) & (L > 120.0) & (L < 168.0) & (H > 110.0) & (H < 126.0)] = 14
        col[steel & side & (np.abs(H - 121.0) < 0.6) & (L > 60.0) & (L < 300.0)] *= 0.55
        # pass 2: the bolt's slot along the top, the bolt bright in it (commons_001)
        top = n[..., 2] > 0.6
        slot = steel & top & (H > 130.0) & (L > 95.0) & (L < 215.0)
        col[slot & (np.abs(p[..., 0]) < 2.6)] = 14
        col[slot & (np.abs(p[..., 0]) < 1.5) & (L > 118.0) & (L < 200.0)] = (118, 118, 120)
        for sL, sH in ((80.0, 104.0), (186.0, 92.0), (262.0, 92.0), (282.0, 112.0)):
            col[steel & side & (np.hypot(L - sL, H - sH) < 2.4)] += 18
    if kind == "mag":
        ms = mat == MATS.index("mag")
        col[ms & side & (np.abs(L - 185.0 + 0.0 * H) < 1.0)] *= 0.7
    col = common(maps, col)
    return np.clip(col, 0, 255)


def texture(objects, kinds, size, path):
    bake = max(size * 4, kit.BAKE // (256 // size) if size < 256 else kit.BAKE)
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


def gp(L, H, x=0.0):
    return {"offset": [round(x * K, 4) + 0.0, round((L0 - L) * K, 4) + 0.0, round((H - H0) * K, 4) + 0.0]}


def points(bounds):
    pts = {
        "muzzle": dict(gp(0.0, BORE), rotate=[-90.0, 0.0, -180.0]),
        "magazine": dict(gp(*MAG_TOP), rotate=ZERO),
        "bolt_fired": {"offset": [0.0, round(-BOLT_TRAVEL * K, 4), 0.0], "rotate": ZERO},
    }
    # held like a pistol: everything turned with the gun; the magazine gets TURN; GoM's MP5K floor pose
    pts = {k: kit.turned(v) for k, v in pts.items()}
    pts["magazine"]["rotate"] = list(kit.TURN)
    pts["world"] = {"offset": [round(-0.025 * K / K_OLD, 4), 0.0, 0.0], "rotate": ZERO}
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle; held like a pistol, so modelled upside down as GoM's "
                 "MP5K / MAC-10 and our Skorpion: +Z the gun's BOTTOM, +X its RIGHT; origin = the hollow under the "
                 "grip's tang (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "9x18Magazine20 / 30_KIPARIS hang straight down from here (their feed lips)",
        "bolt_fired": "KIPARIS_BOLT (the cocking knob) back %.0f mm real" % BOLT_TRAVEL,
        "stocks": "KIPARIS_STOCK_FOLDED / _DEPLOYED are drawn in place (no point): the wire stock up over the top, "
                  "or swung %.1f degrees back about its pin" % STOCK_OPEN,
    }
    pts["_extras"] = {"handgun_hold": True, "photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K,
                      "hinge_mm": list(HINGE)}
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
    os.makedirs(TEX_DIR, exist_ok=True)
    body, bolt = build_body(), build_bolt()
    folded, deployed = build_stock(False), build_stock(True)
    gun = [body, bolt, folded, deployed]
    mags = [build_magazine(r) for r in MAG_LEN]
    kit.unwrap(gun, 0.005)
    kit.unwrap(mags, 0.012)
    texture(gun, ["body", "bolt", "stock", "stock"], 256, os.path.join(TEX_DIR, "KIPARIS.png"))
    texture(mags, ["mag", "mag"], 128, os.path.join(TEX_DIR, "9x18Magazine20_KIPARIS.png"))
    for o in gun:                                      # held like a pistol: turned 180 degrees about the bore
        o.data.transform(Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)))
    bounds = {o.name: kit.bounds_of(o) for o in gun + mags}
    pts = points(bounds)
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export(gun, FBX_GUN)
    kit.export(mags, FBX_MAGS)
    for name, bd in bounds.items():
        print("%-26s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
