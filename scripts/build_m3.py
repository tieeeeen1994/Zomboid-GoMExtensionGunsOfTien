"""M3 submachine gun ("Grease Gun") model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_m3.py -- [--size 1024] [--samples 48] [--debug DIR]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_M3.fbx            M3_BODY, M3_STOCK
    M/models_X/weapons/magazines/GunsOfTien_M3_magazines.fbx 45Magazine30_M3, 45Magazine40_M3 (GoM's MAC-10
                                                             magazines drawn as M3 magazines on this gun),
                                                             45Magazine30_M3_GoM (ours on GoM's MAC-10)
    M/textures/weapons/GunsOfTien/M3.png                      256
    M/textures/weapons/GunsOfTien/45Magazine30_M3.png         128 (both magazines)
    scripts/m3_points.json                                   attachment points (game space)

The US Army's stamped-steel .45 submachine gun of 1942 (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt
635"), main mod: a war-surplus and police gun by 1993. The first model, with its cocking crank on the right (the M3A1
of 1944 dropped it for a finger hole in the bolt): the receiver tube, the knurled barrel collar and the 8" barrel, the
hinged ejection cover, the fixed peep and front blade, the trigger housing with its welded grip and wire guard, the
magazine housing, the sliding two-rod wire stock with its butt piece. Its magazine is the single-feed 30-round box the
MAC-10 .45 also takes (Ingram built the MAC-10 for it): GoM's MAC-10 magazines (30 and its extended 40) are the M3's,
drawn here by our own magazine models.

Measured on Wikimedia Commons "M3 submachine gun.jpg" (a museum M3 from its right side, 3840 px; references/m3): the
receiver's rear to the muzzle read as 535 mm (Springfield's 579 mm overall with the stock in, its butt standing out
behind), 1.663 crop px a mm (crop x 300-3800, y 1000-2300 at 0.4); the 203 mm barrel then shows 174 mm out of its
collar, as it should. Profiles in (L, H) mm: L back from the muzzle, H up with the bore at 100. Widths: the receiver
tube 48 across (Springfield's 2"), the trigger housing 34, the grip 30, the magazine 22 by 44.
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

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_M3.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_M3_magazines.fbx")
POINTS_JSON = os.path.join(HERE, "m3_points.json")
MAGS = {"45Magazine30_M3": 30, "45Magazine40_M3": 40}

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "dark", "mag", "brass"]
kit.MATS[:] = MATS

BORE = 100.0
R_TUBE, R_COLLAR, R_BARREL = 24.0, 29.0, 9.0
TRIGGER_L = 454.0
L0, H0 = TRIGGER_L + 57.5, BORE - 16.0      # GoM's M24 rule for a straight stock (build_ppsh41.py)
MAG_POINT = (250.5, 95.0)                   # the middle of the magazine's top, up in the housing
MAG_DEPTH, MAG_HALF = 44.0, 11.0
MAG_LEN = {30: 245.0, 40: 245.0 + 10 * 4.4}
# Our 30 on GoM's MAC-10 (user, 2026-12-02): GoM draws its MAC-10 magazines in the gun's own space (neither model has a
# "magazine" attachment), and GoM's MAC-10 is modelled upside down (the pistol rule: +z down, the magazine hanging
# along +z). GoM's 30 there (smgs.fbx, game frame): x -0.0106..0.0106, y 0.0254..0.0567, z -0.0433 (its top) ..0.1261.
# So ours is turned 180 degrees about y, scaled to GoM's length (0.1694 / 0.1477: GoM's MAC-10 at about 0.00069 a mm)
# and its top's middle put on GoM's.
GOM_MAC10_TOP = (0.0, (0.0254 + 0.0567) / 2, -0.0433)
GOM_MAC10_SCALE = round((0.1261 + 0.0433) / (MAG_LEN[30] * K), 4)
STOCK_TRAVEL = 178.0                        # 757 mm out, 579 in


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)] from the rear forward."""
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def crop(x, y):
    """The reference crop's px -> photo (L, H) mm."""
    return round((1315.0 - x) / 1.663, 1), round(BORE + (67.0 - y) / 1.663, 1)


GRIP = [crop(x, y) for x, y in ((430, 172), (545, 178), (540, 240), (522, 318), (506, 330), (432, 327), (418, 304),
                                 (424, 240))]
HOUSING = [crop(x, y) for x, y in ((430, 100), (985, 100), (985, 110), (945, 112), (855, 112), (760, 140),
                                    (748, 190), (560, 192), (545, 178), (430, 172))]
GUARD_OUT = [crop(x, y) for x, y in ((545, 188), (548, 215), (560, 236), (600, 241), (642, 238), (656, 212),
                                      (660, 190))]
GUARD_IN = [crop(x, y) for x, y in ((553, 188), (556, 212), (566, 229), (600, 234), (638, 231), (648, 210),
                                     (652, 190))]
TRIGGER = [crop(x, y) for x, y in ((550, 176), (575, 176), (574, 205), (566, 224), (558, 226), (556, 200))]
MAG_HOUSING = [crop(x, y) for x, y in ((853, 105), (947, 105), (945, 242), (857, 242))]
FRONT_SIGHT = [crop(x, y) for x, y in ((940, 30), (966, 30), (964, 8), (946, 8))]
REAR_SIGHT = [crop(x, y) for x, y in ((448, 32), (505, 32), (500, 2), (488, -2), (462, -2), (452, 4))]
PEEP = (crop(476, 14), 2.4)
COVER = [crop(x, y) for x, y in ((785, 14), (940, 14), (940, 80), (785, 80))]
CRANK = [crop(x, y) for x, y in ((842, 86), (852, 96), (770, 188), (754, 186), (750, 176), (832, 90))]
CRANK_HUB = (crop(845, 93), 6.0)


def build_body():
    b = kit.Builder()
    # the receiver tube with its rounded rear cap, the barrel collar, the barrel
    rear = 535.0
    lathe_y(b, BORE, [(rear + 1.5, 0.0), (rear + 1.5, R_TUBE - 6.0), (rear - 1.0, R_TUBE - 1.0),
                      (rear - 4.0, R_TUBE), (198.0, R_TUBE), (198.0, 0.0)], seg=28)
    lathe_y(b, BORE, [(198.5, 0.0), (198.5, R_COLLAR - 2.0), (196.0, R_COLLAR), (176.0, R_COLLAR),
                      (174.0, R_COLLAR - 2.5), (174.0, 0.0)], seg=28)
    lathe_y(b, BORE, [(176.0, 0.0), (176.0, R_BARREL), (1.0, R_BARREL), (0.0, R_BARREL - 1.0), (0.0, 0.0)],
            seg=18, mat="metal")
    slab(b, HOUSING, half=17.0, bevel=1.6, res=1)
    slab(b, GRIP, half=15.0, bevel=3.0, res=1)
    # the wire guard: a bent rod as a thin band, the trigger in it
    band = GUARD_OUT + GUARD_IN[::-1]
    slab(b, band, half=2.0, bevel=0.6, res=1, mat="metal")
    slab(b, TRIGGER, half=2.6, bevel=0.6, res=1, mat="metal")
    slab(b, MAG_HOUSING, half=14.0, bevel=1.4, res=1)
    slab(b, FRONT_SIGHT, half=1.4, bevel=0.4, res=1)
    (pL, pH), pr = PEEP
    slab(b, REAR_SIGHT, [kit_circle(pL, pH, pr)], half=4.0, bevel=0.6, res=1)
    # the ejection cover over the right side of the tube (a curved stamping: a thin slab standing off the tube)
    slab(b, COVER, half=1.2, bevel=0.5, res=1, x0=-(R_TUBE - 4.0))
    # the cocking crank on the right, on its hub at the housing's front
    slab(b, CRANK, half=1.8, bevel=0.6, res=1, mat="metal", x0=-(17.0 + 2.0))
    (cL, cH), cr = CRANK_HUB
    b.lathe("x", (0.0, L0 - cL, cH - H0), [(-17.0 - 4.5, 0.0), (-17.0 - 4.5, cr), (-15.0, cr), (-15.0, 0.0)],
            seg=16, mat="metal")
    # the stock's guide tubes under the tube's sides
    for s in (1, -1):
        b.lathe("y", (s * 12.0, 0, 76.5 - H0), [(L0 - 538.0, 0.0), (L0 - 538.0, 4.6), (L0 - 330.0, 4.6),
                                                (L0 - 330.0, 0.0)], seg=10, mat="steel")
    return b.to_object("M3_BODY")


def kit_circle(cL, cH, r, n=16):
    return [(cL + r * math.cos(2 * math.pi * k / n), cH + r * math.sin(2 * math.pi * k / n)) for k in range(n)][::-1]


def build_stock():
    """The two-rod wire stock pulled out (757 mm overall), its butt piece; `stock_folded` slides it in."""
    b = kit.Builder()
    for s in (1, -1):
        b.lathe("y", (s * 12.0, 0, 76.5 - H0), [(L0 - 757.0, 0.0), (L0 - 757.0, 3.4), (L0 - 400.0, 3.4),
                                                (L0 - 400.0, 0.0)], seg=10, mat="steel")
    slab(b, [(747.0, 81.0), (758.0, 81.0), (758.0, 44.0), (752.0, 40.0), (747.0, 44.0)], half=13.5, bevel=1.4, res=1)
    return b.to_object("M3_STOCK")


def build_magazine(name, rounds):
    """The single-feed .45 box in its own frame: origin at the middle of its top, straight down."""
    b = kit.Builder()
    n = MAG_LEN[rounds]
    d, w = MAG_DEPTH / 2, MAG_HALF
    kit.slab(b, [(-d, 0.0), (d, 0.0), (d, -n + 4.0), (-d, -n + 4.0)], (), w, 1.2, 1, "mag", 0.0)
    kit.slab(b, [(-d - 1.2, -n + 4.5), (d + 1.2, -n + 4.5), (d + 1.2, -n), (-d - 1.2, -n)], (), w + 0.9, 0.9, 1,
             "mag", 0.0)
    b.lathe("y", (0.0, 0.0, -6.5), [(-12.0, 0.0), (-12.0, 5.9), (8.0, 5.9), (11.0, 5.4), (17.0, 3.6), (19.0, 0.0)],
            seg=10, mat="brass")
    return b.to_object(name)


BASE = {"steel": (60, 61, 63), "metal": (50, 51, 54), "dark": (20, 20, 21), "mag": (46, 47, 49),
        "brass": (156, 122, 64)}


def gom_mac10_copy(mag):
    """45Magazine30_M3 as 45Magazine30_M3_GoM, in GoM's MAC-10 space (GOM_MAC10_TOP). Mesh data is game (x, y, -z)
    (kit.Builder.to_object); the turn about y keeps the winding."""
    me = mag.data.copy()
    me.name = mag.name + "_GoM"
    s, (tx, ty, tz) = GOM_MAC10_SCALE, GOM_MAC10_TOP
    for v in me.vertices:
        x, y, z = v.co                                  # data: game z = -z
        v.co = (-x * s + tx, y * s + ty, -z * s - tz)   # game (-x, y, -z) s + t, back to data
    ob = bpy.data.objects.new(me.name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def common(maps, col, mat):
    p, n = maps["pos"], maps["nrm"]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4      # parkerised: a fine mottle
    col *= (0.9 + 0.2 * mott)[..., None]
    col *= (0.97 + 0.1 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 55.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5)))[..., None]
    return col


def paint(maps, kind):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    x = p[..., 0]
    L, H = L0 - p[..., 1], p[..., 2] + H0
    side = np.abs(n[..., 0]) > 0.6
    if kind == "body":
        steel = mat == MATS.index("steel")
        # the collar's knurling, the grip's grooves, the tube's welded seam under it, the housing's rivets
        rr = np.hypot(x, H - BORE)
        coll = steel & (L > 175.0) & (L < 197.5) & (rr > R_COLLAR - 1.0)
        col[coll & (np.mod(np.degrees(np.arctan2(H - BORE, x)), 6.0) < 2.2)] *= 0.5
        gs = steel & side & (np.abs(x) > 13.5) & (H < 60.0) & (H > 0.0)
        col[gs & (np.mod(H * 0.8 + L * 0.2, 2.0) < 0.7)] *= 0.62
        col[steel & side & (np.abs(H - 77.5) < 0.6) & (L > 230.0) & (L < 530.0)] *= 0.6
        for cL in (300.0, 380.0, 480.0):
            d = np.hypot(L - cL, H - 70.0)
            col[steel & side & (np.abs(x) > 16.0) & (d < 2.0)] += 18
            col[steel & side & (np.abs(x) > 16.0) & (np.abs(d - 2.0) < 0.4)] *= 0.5
        col[(mat == MATS.index("metal")) & (rr < 5.5) & (L < 1.0)] = 8               # the bore
    elif kind == "mag":
        ms = mat == MATS.index("mag")
        col[ms & side & (np.mod(H, 22.0) < 0.8) & (H < -20.0)] *= 0.7
    col = common(maps, col, mat)
    return np.clip(col, 0, 255)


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


def gp(L, H, x=0.0):
    return [round(x * K, 4) + 0.0, round((L0 - L) * K, 4) + 0.0, round((H - H0) * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def points(bounds):
    pts = {
        "muzzle": {"offset": gp(0.0, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(0.0, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(*MAG_POINT), "rotate": ZERO},
        "stock": {"offset": ZERO, "rotate": ZERO},
        "stock_folded": {"offset": [0.0, round(STOCK_TRAVEL * K, 4), 0.0], "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = GoM's M24 rule for a "
                 "straight stock: the trigger 57.5 mm ahead, the bore 16 mm over it (photo L %.1f, H %.0f)" % (L0, H0),
        "magazine": "45Magazine30_M3 / 45Magazine40_M3 (GoM's MAC-10 magazines drawn as the M3's), origin at the "
                    "middle of the top",
        "stock_folded": "M3_STOCK slid in %.0f mm" % STOCK_TRAVEL,
    }
    pts["_extras"] = {"photo_origin_mm": [L0, H0], "bore_mm": BORE, "k": K}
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
    body, stock = build_body(), build_stock()
    mags = [build_magazine(n, r) for n, r in MAGS.items()]
    kit.unwrap([body, stock], 0.004)
    for m in mags:
        kit.unwrap([m], 0.01)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture([body, stock], [[body], [stock]], ["body", "stock"], 256, os.path.join(TEX_DIR, "M3.png"))
    for m in mags:
        texture([m], [[m]], ["mag"], 128, os.path.join(TEX_DIR, m.name + ".png"))
    mags.append(gom_mac10_copy(mags[0]))       # after the texture: it shares the 30's UVs and texture
    bounds = {o.name: kit.bounds_of(o) for o in [body, stock] + mags}
    pts = points(bounds)
    bounds["M3_STOCK_folded"] = kit.bounds_of(stock, (0, STOCK_TRAVEL * K, 0))
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export([body, stock], FBX_GUN)
    kit.export(mags, FBX_MAGS)
    for name, bd in bounds.items():
        print("%-24s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
