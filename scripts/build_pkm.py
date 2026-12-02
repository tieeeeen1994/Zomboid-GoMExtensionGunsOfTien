"""PKM general-purpose machine gun model and textures for GoM Extension: Guns of Tien (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_pkm.py -- [--size 1024] [--samples 48] [--debug DIR]

Writes (M = Contents/mods/GoMExtensionGunsOfTien/42/media):
    M/models_X/weapons/firearms/GunsOfTien_PKM.fbx        PKM_BODY, PKM_BIPOD_FOLDED, PKM_BIPOD_DEPLOYED
    M/models_X/weapons/magazines/GunsOfTien_PKM_box.fbx   762x54Box100_PKM
    M/textures/weapons/GunsOfTien/PKM.png                 512
    M/textures/weapons/GunsOfTien/762x54Box100_PKM.png    128
    scripts/pkm_points.json                               attachment points (game space)

Kalashnikov's general-purpose machine gun in its 1969 PKM form (user, 2026-12-02: "Can we add Kiparis, PKM, Galil
ARM and Galil SAR?"), main mod: 7.62x54mmR from a non-disintegrating belt in the 100-round box hung under the
receiver, the barrel with its folding wooden carrying handle and the flash hider, the front sight tower, the gas
cylinder under the barrel and the folding bipod on its gas block, the stamped receiver with the feed cover and its
rear sight, the charging handle in its slot on the right (it does not move with the bolt), the orange grip and the
skeleton stock of laminated birch with the recoil spring tube showing through it.

Measured on Rock Island Auction's photo of a Wise Lite Arms PKM (lot 4098/1513, references/pkm/raw/ria_000.jpg, the
right side, 4800 px): level within a pixel (the barrel's middle at row 254.5 from x 3800 to 4780), 3.98 px a mm from
1192 mm butt to muzzle (the barrel then reads 18.8 mm across). Frame (L, H) mm: L back from the flash hider's tip, the
bore at H 100, read off 5 mm grid crops (`photo_grid.py references/pkm/raw/ria_000.jpg 4792 254.5 3.98 ... --flip`).
Widths are the real gun's: receiver and feed cover 44, stock 38, grip 30, the box 58.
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
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_PKM.fbx")
FBX_BOX = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_PKM_box.fbx")
POINTS_JSON = os.path.join(HERE, "pkm_points.json")
BOX = "762x54Box100_PKM"

K = 0.000603
K_OLD = 0.00065
kit.K = K
MATS = ["steel", "metal", "dark", "wood", "grip", "box"]
kit.MATS[:] = MATS

BORE = 100.0
L0, H0 = 864.0, 50.0                 # the grip's rear-top (the SCAR's, RPD's and Galil's origin rule)
BOX_TOP = (652.5, 32.0)              # the middle of the box's top, on its bracket under the feed
BOX_X = -6.0                         # the box hangs a little to the right, under the feed opening
BIPOD_HINGE = (290.0, 40.0)         # in the yoke under the gas block
BIPOD_FOLDED = (268.0, 566.0, 33.0)  # the folded legs lie level from L 268 to their spade feet at 566, H 33
BIPOD_LEG = 300.0


def P(L, H):
    return L0 - L, H - H0


def PL(points):
    return [P(L, H) for L, H in points]


def G(L, H, x=0.0):
    y, z = P(L, H)
    return (x, y, z)


def slab(b, outline, holes=(), half=10.0, bevel=1.0, res=0, mat="steel", x0=0.0):
    return kit.slab(b, PL(outline), [PL(h) for h in holes], half, bevel, res, mat, x0)


def lathe_y(b, H, profile, seg=20, mat="steel", x=0.0):
    """Revolved about a line along the barrel at height H: profile [(L, radius)], either end first."""
    if profile[0][0] < profile[-1][0]:
        profile = profile[::-1]
    b.lathe("y", (x, 0, H - H0), [(L0 - L, r) for L, r in profile], seg=seg, mat=mat, phase=0.5)


def rod(b, a, c, r, seg=10, mat="steel", over=0.0):
    a, c = Vector(a), Vector(c)
    d = c - a
    n = d.length
    rot = Vector((0, 1, 0)).rotation_difference(d / n).to_matrix().to_4x4()
    b.lathe("y", (0, 0, 0), [(-over, 0.0), (-over, r), (n + over, r), (n + over, 0.0)], seg=seg, mat=mat,
            xf=Matrix.Translation(a) @ rot)


def stadium(L0_, L1, H0_, H1, n=8):
    """A slot with round ends, L0_ < L1, H0_ < H1."""
    r = (H1 - H0_) / 2.0
    c = (H0_ + H1) / 2.0
    pts = []
    for k in range(n + 1):
        a = -math.pi / 2 + math.pi * k / n
        pts.append((L1 - r + r * math.cos(a), c + r * math.sin(a)))
    for k in range(n + 1):
        a = math.pi / 2 + math.pi * k / n
        pts.append((L0_ + r + r * math.cos(a), c + r * math.sin(a)))
    return pts


# ---------------------------------------------------------------------------------------------- the profiles
SIGHT_TOWER = [(52.0, 108.0), (52.0, 158.0), (55.0, 162.0), (75.0, 162.0), (78.0, 155.0), (90.0, 110.0)]
SIGHT_WINDOW = [(62.0, 120.0), (72.0, 120.0), (72.0, 133.0), (62.0, 133.0)]
GAS_BLOCK = [(280.0, 58.0), (280.0, 88.0), (315.0, 88.0), (315.0, 58.0)]
CYL_BLOCK = [(462.0, 60.0), (462.0, 90.0), (514.0, 90.0), (514.0, 60.0)]
HANDLE_ARM = [(488.0, 110.0), (498.0, 110.0), (534.0, 134.0), (528.0, 140.0)]
# the grip rises to the rear (the photo's: its front end H 133-145, its rear 146-158)
HANDLE_GRIP = [(526.0, 138.0), (530.0, 132.0), (600.0, 145.5), (606.0, 151.5), (602.0, 157.5), (530.0, 145.0)]
BIPOD_YOKE = [(278.0, 58.0), (304.0, 58.0), (302.0, 42.0), (280.0, 42.0)]
REG_LUG = [(212.0, 62.0), (212.0, 90.0), (245.0, 90.0), (245.0, 62.0)]
RECEIVER = [(514.0, 52.0), (514.0, 114.0), (588.0, 116.0), (588.0, 136.0), (870.0, 136.0), (878.0, 132.0),
            (886.0, 108.0), (886.0, 50.0)]
TOP_COVER = [(556.0, 128.0), (556.0, 147.0), (560.0, 150.5), (700.0, 150.5), (806.0, 149.5), (810.0, 139.0),
             (868.0, 136.5), (868.0, 128.0)]
REAR_SIGHT = [(716.0, 149.0), (752.0, 149.0), (750.0, 155.0), (745.0, 156.0), (741.0, 163.0), (725.0, 163.0),
              (722.0, 155.0)]
TRIGGER_HOUSING = [(719.0, 52.0), (719.0, 31.0), (799.0, 31.0), (800.0, 52.0)]
GUARD_OUT = [(724.0, 33.0), (745.0, 6.0), (775.0, 2.5), (793.0, 2.5), (797.0, 10.0), (796.0, 33.0)]
GUARD_IN = [(729.0, 33.0), (748.0, 9.5), (775.0, 6.0), (790.0, 6.0), (793.0, 11.0), (792.0, 33.0)]
TRIGGER = [(770.0, 32.0), (776.0, 32.0), (773.0, 20.0), (771.5, 10.0), (768.0, 11.0), (767.0, 20.0)]
GRIP = [(800.0, 51.0), (801.0, 26.0), (812.0, 10.0), (820.0, -4.0), (826.0, -30.0), (830.0, -58.0),
        (845.0, -60.0), (876.0, -50.0), (874.0, -15.0), (866.0, 30.0), (864.0, 51.0)]
HANDLE = [(691.0, 74.0), (691.0, 90.0), (709.0, 90.0), (709.0, 74.0)]
BRACKET_OUT = [(585.0, 51.0), (587.0, 32.0), (660.0, 32.0), (662.0, 51.0)]
BRACKET_IN = [(590.0, 51.0), (591.0, 36.0), (656.0, 36.0), (658.0, 51.0)]
STOCK = [(886.0, 101.0), (935.0, 101.0), (958.0, 113.0), (965.0, 115.5), (1150.0, 115.5), (1186.0, 118.0),
         (1188.0, -17.0), (1168.0, -14.0), (1137.0, 5.0), (1053.0, 6.8), (1028.0, 2.6), (1005.0, -14.0),
         (992.0, -6.0), (990.0, 0.5), (944.6, 49.7), (886.0, 51.0)]
STOCK_HOLE = stadium(990.0, 1145.0, 42.4, 89.5)
BUTT_PLATE = [(1186.0, -17.5), (1186.0, 121.0), (1198.0, 121.0), (1198.0, -17.5)]


def build_body():
    b = kit.Builder()
    # the flash hider, the barrel with its collar and the front sight base, up to the receiver
    lathe_y(b, BORE, [(0.0, 0.0), (0.0, 9.5), (2.0, 10.6), (24.0, 10.6), (28.0, 8.6), (32.0, 8.6), (34.0, 10.0),
                      (48.0, 10.0), (49.0, 0.0)], seg=18, mat="metal")
    lathe_y(b, BORE, [(48.0, 0.0), (48.0, 9.2), (205.0, 9.2), (205.0, 12.3), (236.0, 12.3), (236.0, 10.7),
                      (476.0, 11.6), (476.0, 13.0), (481.0, 13.0), (481.0, 12.0), (514.0, 12.0), (514.0, 0.0)],
            seg=18, mat="metal")
    lathe_y(b, BORE, [(52.0, 0.0), (52.0, 11.2), (90.0, 11.2), (90.0, 0.0)], seg=18)
    slab(b, SIGHT_TOWER, [SIGHT_WINDOW], half=7.5, bevel=1.0, res=1)
    # the gas cylinder under the barrel: the block with the bipod's hinge, the thin tube, the cylinder, its rear block
    slab(b, GAS_BLOCK, half=12.0, bevel=1.5, res=1)
    slab(b, BIPOD_YOKE, half=14.0, bevel=1.2, res=1)
    # the gas regulator forward of the block, up to the port's lug under the barrel's collar
    lathe_y(b, 74.0, [(240.0, 0.0), (240.0, 7.0), (280.0, 7.0), (280.0, 0.0)], seg=14)
    slab(b, REG_LUG, half=9.0, bevel=1.2, res=1)
    lathe_y(b, 74.0, [(315.0, 0.0), (315.0, 6.0), (412.0, 6.0), (412.0, 8.0), (495.0, 8.0), (495.0, 0.0)], seg=16)
    slab(b, CYL_BLOCK, half=16.0, bevel=1.5, res=1)
    # the barrel's carrying handle, standing up (the PKM's sits upright beside the feed cover)
    slab(b, HANDLE_ARM, half=3.0, bevel=0.8, res=1)
    slab(b, HANDLE_GRIP, half=10.0, bevel=3.0, res=2, mat="wood")
    # the receiver, the feed cover and its rear sight, the trigger group, the grip
    slab(b, RECEIVER, half=21.0, bevel=1.5, res=1)
    slab(b, TOP_COVER, half=22.0, bevel=2.5, res=2)
    slab(b, REAR_SIGHT, half=9.0, bevel=0.8, res=1)
    slab(b, TRIGGER_HOUSING, half=12.0, bevel=1.2, res=1)
    slab(b, GUARD_OUT, [GUARD_IN], half=3.0, bevel=0.6, res=1, mat="metal")
    slab(b, TRIGGER, half=3.0, bevel=0.6, res=1, mat="metal")
    slab(b, GRIP, half=15.0, bevel=4.0, res=2, mat="grip")
    # the charging handle in its slot on the right, the box's bracket under the feed
    slab(b, HANDLE, half=6.0, bevel=1.2, res=1, mat="metal", x0=-26.0)
    slab(b, BRACKET_OUT, [BRACKET_IN], half=13.0, bevel=0.6, res=1, mat="metal", x0=BOX_X)
    # the skeleton stock, the recoil spring tube through its opening, the butt plate
    slab(b, STOCK, [STOCK_HOLE], half=19.0, bevel=3.0, res=2, mat="wood")
    lathe_y(b, 66.5, [(985.0, 0.0), (985.0, 5.5), (1150.0, 5.5), (1150.0, 0.0)], seg=12)
    slab(b, BUTT_PLATE, half=19.5, bevel=1.5, res=1)
    return b.to_object("PKM_BODY")


def build_bipod(deployed):
    """The bipod in the gun's space (drawn at the origin, as the RPD's): two legs from the hinge in the yoke under the
    gas block, folded back level under the gas cylinder (their tops past the hinge) or swung down and splayed, each
    ending in its spade foot."""
    b = kit.Builder()
    hL, hH = BIPOD_HINGE
    f0, f1, fH = BIPOD_FOLDED
    for s in (1, -1):
        if deployed:
            a = Vector(G(hL, hH, s * 10.0))
            ang, spread = math.radians(78.0), math.radians(16.0)
            d = Vector((s * math.sin(spread), math.cos(ang), -math.sin(ang))).normalized()
            a = a - d * (hL - f0)                       # the leg's top stands past the hinge, as folded
            c = a + d * (BIPOD_LEG + hL - f0)
        else:
            a, c = Vector(G(f0, fH, s * 11.0)), Vector(G(f1, fH, s * 11.0))
            d = (c - a).normalized()
        rod(b, a, c, 4.2, seg=10, over=1.0)
        # the spade foot: a plate across the leg's end, standing along the gun when folded
        side = Vector((s, 0.0, 0.0))
        up = d.cross(side).normalized()
        xf = Matrix((side.to_4d(), d.to_4d(), up.to_4d(), Vector((0, 0, 0, 1)))).transposed()
        xf.translation = c
        b.box(-12.0, 11.0, -5.0, 4.0, -40.0, 12.0, mat="dark", bevel=1.0, xf=xf)       # x along `side`
    rod(b, G(hL, hH, 14.0), G(hL, hH, -14.0), 4.5, seg=10, over=1.0)
    return b.to_object("PKM_BIPOD_DEPLOYED" if deployed else "PKM_BIPOD_FOLDED")


def build_box():
    """The 100-round box, origin at the middle of its top (BOX_TOP, BOX_X): its lid, the feed flap on the right, the
    carrying handle folded on the lid."""
    b = kit.Builder()
    bL, bH = BOX_TOP
    w = 29.0
    def loc(L, H):
        return (bL - L, H - bH)
    kit.slab(b, [loc(L, H) for L, H in [(580.0, 32.0), (725.0, 32.0), (725.0, -88.0), (580.0, -88.0)]], [], w, 2.0, 1,
             "box", 0.0)
    kit.slab(b, [loc(L, H) for L, H in [(578.0, 32.0), (727.0, 32.0), (727.0, 24.0), (578.0, 24.0)]], [], w + 1.2,
             1.0, 1, "box", 0.0)
    kit.slab(b, [loc(L, H) for L, H in [(610.0, 32.0), (695.0, 32.0), (695.0, 36.0), (610.0, 36.0)]], [], 4.0, 1.0, 1,
             "dark", 0.0)
    return b.to_object(BOX)


BASE = {"steel": (46, 47, 49), "metal": (56, 57, 60), "dark": (24, 24, 25), "wood": (168, 74, 30),
        "grip": (178, 66, 30), "box": (40, 46, 36)}     # the box: dark green-grey steel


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
    right = n[..., 0] < -0.6
    wood = mat == MATS.index("wood")
    # laminated birch: the grain along the stock with the plies' bands, lacquered
    grain = kit.vnoise(p * np.array([3.0, 0.12, 3.0]), 1.0, 11) * 0.6 + kit.vnoise(p * np.array([2.0, 0.3, 2.0]),
                                                                                  0.6, 12) * 0.4
    col[wood] *= (0.74 + 0.48 * grain[wood])[..., None]
    col[wood & (np.mod(p[..., 0] + 0.3 * p[..., 2], 3.2) < 0.5) & ~side] *= 0.82
    grip = mat == MATS.index("grip")
    col[grip & side & (H < 22.0) & (H > -50.0) & (np.mod(H + L * 0.4, 2.4) < 0.9)] *= 0.72        # the checkering
    steel = (mat == MATS.index("steel")) | (mat == MATS.index("metal"))
    if kind == "body":
        # the flash hider's slots, the charging handle's slot, the feed opening, the receiver's rivets and ribs
        col[steel & side & (np.abs(H - BORE) < 6.0) & (L > 3.0) & (L < 22.0) & (np.mod(np.degrees(np.arctan2(
            p[..., 0], H - BORE)), 60.0) < 20.0)] = 8
        col[steel & right & (L > 679.0) & (L < 850.0) & (np.abs(H - 82.0) < 3.2)] = 12
        col[steel & right & (L > 592.0) & (L < 648.0) & (H > 96.0) & (H < 118.0)] = 14
        for rL in (540.0, 600.0, 650.0, 720.0, 760.0, 800.0, 845.0, 875.0):
            for rH in (64.0, 92.0):
                col[steel & side & (np.hypot(L - rL, H - rH) < 3.0)] += 18
        col[steel & side & (np.abs(H - 122.0) < 0.7) & (L > 600.0) & (L < 860.0)] *= 0.55
    if kind == "box":
        bx = mat == MATS.index("box")
        col[bx & side & ((np.abs(H + 28.0) < 1.0) | (np.abs(H - 4.0) < 1.0))] *= 0.7        # pressed ribs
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
    return [round(x * K, 4) + 0.0, round((L0 - L) * K, 4) + 0.0, round((H - H0) * K, 4) + 0.0]


ZERO = [0.0, 0.0, 0.0]


def points(bounds):
    pts = {
        "muzzle": {"offset": gp(0.0, BORE), "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": gp(48.0, BORE), "rotate": ZERO},
        "magazine": {"offset": gp(BOX_TOP[0], BOX_TOP[1], BOX_X), "rotate": ZERO},
        "world": {"offset": [round(0.02 * K / K_OLD, 4), round(0.13 * K / K_OLD, 4), 0.0],
                  "rotate": [180.0, 0.0, 180.0]},
    }
    pts["_notes"] = {
        "units": "game units (0.603 of real size); +Y muzzle, +Z top, +X the gun's left; origin = the rear-top of the "
                 "pistol grip (photo L %.0f, H %.0f)" % (L0, H0),
        "magazine": "%s, origin at the middle of its top, hung on the bracket under the feed" % BOX,
        "bipod": "PKM_BIPOD_FOLDED / _DEPLOYED in the gun's space, drawn at the origin (as the RPD's)",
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
    body = build_body()
    bip_f, bip_d = build_bipod(False), build_bipod(True)
    box = build_box()
    parts = [body, bip_f, bip_d]
    kit.unwrap(parts, 0.003)
    kit.unwrap([box], 0.01)
    os.makedirs(TEX_DIR, exist_ok=True)
    texture(parts, ["body", "bipod", "bipod"], 512, os.path.join(TEX_DIR, "PKM.png"))
    texture([box], ["box"], 128, os.path.join(TEX_DIR, BOX + ".png"))
    bounds = {o.name: kit.bounds_of(o) for o in parts + [box]}
    pts = points(bounds)
    with open(POINTS_JSON, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    kit.export(parts, FBX_GUN)
    kit.export([box], FBX_BOX)
    for name, bd in bounds.items():
        print("%-24s tris %5d  min %s  max %s" % (name, bd["tris"], bd["min"], bd["max"]))


if __name__ == "__main__":
    main()
