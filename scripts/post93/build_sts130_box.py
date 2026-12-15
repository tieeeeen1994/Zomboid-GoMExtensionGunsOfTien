"""The 12.7x55mm STs-130 case of five (Blender 5.2, headless).

    python -I scripts/post93/make_sts130_art.py            first: the lid stickers (box_art/sts130_<load>_sticker.png)
    blender -b --factory-startup -P scripts/post93/build_sts130_box.py -- [--samples 48]
    python -I scripts/post93/make_sts130_art.py --icons    then: the icons from this model

Writes (P = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    P/models_X/weapons/parts/GunsOfTienPost93_STs130_Box.fbx          GunsOfTienPost93_STs130_Box
    P/textures/worlditems/GunsOfTienPost93/Boxes/GunsOfTienPost93_127x55STs_Box_<load>.png   256 px, one per load
    scripts/post93/sts130_box_bounds.json                              bounds (gen_post93_ammo.py rests it on the floor)

The real case (Kalashnikov magazine's VKS review, 2018: references/vks/search/вкс_выхлоп_вид_сверху/18.jpg open,
/26.jpg closed): a black hinged plastic case, five rounds lying side by side in ribbed slots, the lid as deep again
(white on some cases, black on others), a latch tab on each end, a white warning sticker on the lid. Sizes read off
18.jpg against the 97 mm round: a guess within a few mm (the tray about 92 x 104, 12 deep; slots 17 mm a round, the
case 15.6 across: no published drawing). Ours stands just open: the tray with its five rounds, the lid raised 25 degrees on its hinge at the
tray's rim (user, 2026-12-16: "make the ammo box open just slightly and not nearly all the way"; it lay open flat
beside the tray until then), our sticker on its outside, as the real one's (make_sts130_art.py). Built with height along
+x, the rounds along y, the slots across z, at Post-93's gun scale (build_mp7.K), so it sits true to size beside the
VKS and its magazines.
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
sys.path.insert(0, HERE)
import build_mp7 as kit  # noqa: E402
import build_127x55_box as B  # noqa: E402  (canvas, sample)

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
FBX = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_STs130_Box.fbx")
TEX_DIR = os.path.join(MEDIA, "textures/worlditems/GunsOfTienPost93/Boxes")
BOX_ART = os.path.join(HERE, "box_art")
BOUNDS_JSON = os.path.join(HERE, "sts130_box_bounds.json")
NODE = "GunsOfTienPost93_STs130_Box"
TEX_NAME = "GunsOfTienPost93_127x55STs_Box_%s.png"
LOADS = ["STs130", "PT", "PT2", "VPS"]
SIZE = 256

MATS = ["plastic", "inside", "sticker", "brass", "copper", "ring"]
kit.MATS[:] = MATS

SLOT, N = 17.0, 5
WALL, FLOOR = 2.0, 1.5
W = N * SLOT + 2 * WALL              # 89, across the slots (z)
L = 97.0 + 3.0 + 2 * WALL            # 104, along the rounds (y)
HT, RIB = 12.0, 9.0                  # tray depth; the ribs between slots
TL = 9.0                             # the lid's depth
CASE_R, CASE_LEN, ROUND_LEN = 7.8, 55.0, 97.0
STICKER = (72.0, 56.0)               # make_sts130_art.STICKER_MM: its width along the rounds (y), height across (z)

BASE = {"plastic": (34, 34, 36), "inside": (40, 40, 43), "sticker": (238, 236, 228), "brass": (196, 156, 82),
        "copper": (176, 104, 70), "ring": (168, 30, 34)}
# (colour, from, to) as fractions of the bullet's length from the case mouth: make_sts130_art.py's paints
PAINT = {"STs130": [], "PT": [], "PT2": [((178, 150, 98), 0.05, 1.0)], "VPS": [((150, 124, 116), 0.05, 0.72)]}


LID_OPEN = 25.0                      # degrees past closed


def lid_xf():
    """The lid's hinge frame (dx, y, dz from the hinge on the rim's +z edge, closed) -> the box's, opened LID_OPEN."""
    from mathutils import Matrix
    return Matrix.Translation((HT, 0.0, W / 2)) @ Matrix.Rotation(math.radians(-LID_OPEN), 4, 'Y')


def to_lid(x, z):
    """The box's (x, z) -> the closed lid's (dx, dz) (numpy arrays): lid_xf undone."""
    c, s = math.cos(math.radians(LID_OPEN)), math.sin(math.radians(LID_OPEN))
    dx, dz = x - HT, z - W / 2
    return dx * c + dz * s, dz * c - dx * s


def build():
    b = kit.Builder()
    y0, y1, z0, z1 = -L / 2, L / 2, -W / 2, W / 2
    # the tray: floor, four walls, ribs between the slots; latch tabs on both ends
    b.box(0.0, FLOOR, y0, y1, z0, z1, mat="plastic")
    b.box(0.0, HT, y0, y1, z1 - WALL, z1, mat="plastic")
    b.box(0.0, HT, y0, y1, z0, z0 + WALL, mat="plastic")
    b.box(0.0, HT, y0, y0 + WALL, z0 + WALL, z1 - WALL, mat="plastic")
    b.box(0.0, HT, y1 - WALL, y1, z0 + WALL, z1 - WALL, mat="plastic")
    for k in range(1, N):
        zc = z0 + WALL + k * SLOT
        b.box(FLOOR - 0.5, RIB, y0 + WALL - 0.5, y1 - WALL + 0.5, zc - 0.6, zc + 0.6, mat="inside")
    for yy, s in ((y0, -1.0), (y1, 1.0)):
        b.box(HT - 6.0, HT - 1.0, min(yy, yy + s * 3.0), max(yy, yy + s * 3.0), -9.0, 9.0, mat="plastic")
    # the lid, opened LID_OPEN degrees on its hinge at the tray's rim (user, 2026-12-16: "make the ammo box open just
    # slightly and not nearly all the way"; it lay open flat beside the tray until then). Drawn closed in the hinge's
    # frame (dx up from the rim, dz from the hinge edge across the tray, both <= 0 ... -W), then turned by lid_xf();
    # the sticker on the lid's outside, as the real case's (26.jpg; it was inside while the lid lay flat): the
    # icons, which see the lid's top, tell the loads apart by it
    xf = lid_xf()
    b.box(TL - FLOOR, TL, y0, y1, -W, 0.0, mat="plastic", xf=xf)
    b.box(0.0, TL, y0, y1, -WALL, 0.0, mat="plastic", xf=xf)
    b.box(0.0, TL, y0, y1, -W, -W + WALL, mat="plastic", xf=xf)
    b.box(0.0, TL, y0, y0 + WALL, -W + WALL, -WALL, mat="plastic", xf=xf)
    b.box(0.0, TL, y1 - WALL, y1, -W + WALL, -WALL, mat="plastic", xf=xf)
    b.box(TL - 0.3, TL + 0.2, -STICKER[0] / 2, STICKER[0] / 2, -W / 2 - STICKER[1] / 2,
          -W / 2 + STICKER[1] / 2, mat="sticker", xf=xf)
    # the hinge knuckles on the rim's edge, through the tray's wall and the lid's
    for yh in (-30.0, 30.0):
        b.lathe("y", (HT, 0.0, z1), [(yh - 12.0, 0.0), (yh - 12.0, 2.4), (yh + 12.0, 2.4), (yh + 12.0, 0.0)],
                seg=10, mat="plastic")
    # five rounds lying in their slots, bullets to +y: the case, the sealant ring at the mouth, a long ogive
    ya = -97.0 / 2
    case = [(ya, 0.0), (ya, CASE_R), (ya + CASE_LEN, CASE_R), (ya + CASE_LEN, 0.0)]
    ring = [(ya + CASE_LEN - 0.2, 0.0), (ya + CASE_LEN - 0.2, 6.9), (ya + CASE_LEN + 2.0, 6.85),
            (ya + CASE_LEN + 2.0, 0.0)]
    bullet = [(ya + CASE_LEN + 1.8, 6.8), (ya + CASE_LEN + 12.0, 6.6), (ya + CASE_LEN + 24.0, 5.4),
              (ya + CASE_LEN + 34.0, 3.4), (ya + ROUND_LEN - 0.8, 1.0), (ya + ROUND_LEN, 0.0)]
    xc = FLOOR + CASE_R
    for i in range(N):
        zc = z0 + WALL + SLOT * (i + 0.5)
        b.lathe("y", (xc, 0.0, zc), case, seg=12, mat="brass")
        b.lathe("y", (xc, 0.0, zc), ring, seg=12, mat="ring")
        b.lathe("y", (xc, 0.0, zc), bullet, seg=12, mat="copper")
    return b.to_object(NODE)


def unwrap(ob):
    """build_mp7.unwrap, with the sticker's faces made 6 times larger before packing so it gets the texels."""
    import bmesh
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.01, area_weight=0.0,
                             correct_aspect=True, scale_to_bounds=False)
    bm = bmesh.from_edit_mesh(ob.data)
    uv = bm.loops.layers.uv.active
    c, s = math.cos(math.radians(LID_OPEN)), math.sin(math.radians(LID_OPEN))
    for f in bm.faces:            # the sticker's face: +dx in the lid's frame (object z is the box's -z)
        if f.material_index == MATS.index("sticker") and f.normal.x * c - f.normal.z * s > 0.7:
            for lp in f.loops:
                lp[uv].uv *= 6.0
    bmesh.update_edit_mesh(ob.data)
    bpy.ops.uv.pack_islands(rotate=True, margin=0.005)
    bpy.ops.object.mode_set(mode='OBJECT')


def paint(maps, load):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, m in enumerate(MATS):
        col[mat == i] = BASE[m]
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    # the sticker, read from above with the tray behind it: u along the rounds towards their cases (-y), the
    # image's top towards the tray (-z); checked on make_mp7_art.py's renderer, which draws as the game does
    # (read in the closed lid's frame: the same image as when the lid lay open flat)
    c, s = math.cos(math.radians(LID_OPEN)), math.sin(math.radians(LID_OPEN))
    st = (mat == MATS.index("sticker")) & (n[..., 0] * c + n[..., 2] * s > 0.7)
    _, dz = to_lid(x, z)
    u = (STICKER[0] / 2 - y) / STICKER[0]
    v = (W / 2 + STICKER[1] / 2 - dz - W) / STICKER[1]          # its top towards the hinge (the icon reads it upright)
    img = B.canvas(os.path.join(BOX_ART, "sts130_%s_sticker.png" % load))
    col[st] = B.sample(img, u[st], v[st])
    # the bullets' paints along their own length
    f = (y - (-97.0 / 2 + CASE_LEN)) / (ROUND_LEN - CASE_LEN)
    cu = mat == MATS.index("copper")
    for colour, f0, f1 in PAINT[load]:
        col[cu & (f >= f0) & (f <= f1)] = colour
    # moulded plastic grain, ambient occlusion, shine on the metal and a little on the plastic
    noise = kit.vnoise(p, 1.5, 11)
    col *= (0.95 + 0.08 * noise)[..., None]
    ao = np.clip(maps["occ"][..., 1], 0, 1)
    metal = (mat == MATS.index("brass")) | (mat == MATS.index("copper")) | (mat == MATS.index("ring"))
    col *= np.where(metal, 0.8 + 0.2 * ao, 0.6 + 0.4 * ao)[..., None]
    e = np.clip(maps["occ"][..., 2] * 9.0, 0, 1)
    col += (e * np.where(metal, 30.0, 18.0))[..., None]
    return np.clip(col, 0, 255)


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
    ob = build()
    unwrap(ob)
    bake = SIZE * 4
    maps = kit.bake_maps(ob, [ob], bake)
    os.makedirs(TEX_DIR, exist_ok=True)
    for load in LOADS:
        col = kit.dilate(paint(maps, load), maps["cover"], 4 * (bake // SIZE))
        kit.save_png(col, SIZE, os.path.join(TEX_DIR, TEX_NAME % load))
    bounds = kit.bounds_of(ob)
    with open(BOUNDS_JSON, "w") as fh:
        json.dump({NODE: bounds}, fh, indent=2)
        fh.write("\n")
    kit.export([ob], FBX)
    print("%s tris %d min %s max %s" % (NODE, bounds["tris"], bounds["min"], bounds["max"]))


if __name__ == "__main__":
    main()
