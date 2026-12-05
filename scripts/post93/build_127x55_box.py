"""The 12.7x55mm box of ten (Blender 5.2, headless).

    py scripts/post93/make_127x55_art.py            first: the side and end prints (box_art/127x55_<load>_*.png)
    blender -b --factory-startup -P scripts/post93/build_127x55_box.py -- [--samples 48]
    py scripts/post93/make_127x55_art.py --icons    then: the icons from this model

Writes (P = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    P/models_X/weapons/parts/GunsOfTienPost93_127x55_Box.fbx           GunsOfTienPost93_127x55_Box
    P/textures/worlditems/GunsOfTienPost93/Boxes/GunsOfTienPost93_127x55_Box_<load>.png   256 px, one per load
    scripts/post93/127x55_box_bounds.json                               bounds (gen_post93_ammo.py rests it on the floor)

The real box (references/ash12/search/аш_12_магазин_10_патронов/24.jpg; user, 2026-12-06: "let's make our own
model" of it): a narrow upright kraft carton opening at the top with four flaps, a card divider holding ten rounds
bullet up in two rows of five, stamped in blue. Sizes are read off that photo against the rounds lying beside it
(73 mm): a guess within a few mm. Slots 17 mm square (the case 15.6 mm across: a guess, no published drawing), so
the inside is 34 x 85 mm, the card 1 mm, outer 36 x 87 x 80 mm; the rounds stand on the floor, tips 7 mm under the
rim, the divider 6 mm lower. The flaps stand open at uneven angles, as in the photo. Print: make_127x55_art.py's
canvases on both long sides and both ends (each load's own); inside, flaps and divider plain card. Built with height
along +x, length along y, width along z, at Post-93's gun scale (build_mp7.K), so it sits true to size beside the
ASh-12 and its magazines.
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
FBX = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_127x55_Box.fbx")
TEX_DIR = os.path.join(MEDIA, "textures/worlditems/GunsOfTienPost93/Boxes")
BOX_ART = os.path.join(HERE, "box_art")
BOUNDS_JSON = os.path.join(HERE, "127x55_box_bounds.json")
NODE = "GunsOfTienPost93_127x55_Box"
LOADS = ["PS12", "PS12A", "PS12B", "PD12"]
SIZE = 256
PRINT = 3.0                  # the printed faces' texel density over the rest

MATS = ["card", "inside", "brass", "copper"]
kit.MATS[:] = MATS

H, L, W, T = 80.0, 87.0, 36.0, 1.0           # outer height, length, width; card thickness
SLOT = 17.0
DIVIDER_TOP = 67.0
CASE_R, CASE_LEN, ROUND_LEN = 7.8, 55.0, 73.0
# flaps: (which, length across the hinge, open angle past upright, outward)
FLAPS = [("+z", 17.0, 28.0), ("-z", 17.0, 14.0), ("+y", 16.0, 8.0), ("-y", 16.0, 38.0)]

# (tip colour, from fraction of the bullet's visible length) as make_127x55_art.py's rounds
TIPS = {"PS12": None, "PS12A": ((150, 154, 160), 0.45), "PS12B": ((30, 30, 32), 0.75), "PD12": ((118, 120, 126), 0.0)}
BASE = {"card": (190, 160, 118), "inside": (178, 150, 110), "brass": (196, 156, 82), "copper": (176, 104, 70)}


def hinge(axis, pivot, deg):
    return (Matrix.Translation(pivot) @ Matrix.Rotation(math.radians(deg), 4, axis)
            @ Matrix.Translation(-pivot))


def build():
    b = kit.Builder()
    y0, y1, z0, z1 = -L / 2, L / 2, -W / 2, W / 2
    # walls: the outer face in "card" (printed), each wall a thin box; the floor
    b.box(0.0, H, y0, y1, z1 - T, z1, mat="card")
    b.box(0.0, H, y0, y1, z0, z0 + T, mat="card")
    b.box(0.0, H, y0, y0 + T, z0 + T, z1 - T, mat="card")
    b.box(0.0, H, y1 - T, y1, z0 + T, z1 - T, mat="card")
    b.box(0.0, T, y0 + T, y1 - T, z0 + T, z1 - T, mat="inside")
    # the divider: one wall down the middle, four across
    b.box(T, DIVIDER_TOP, y0 + T, y1 - T, -0.3, 0.3, mat="inside")
    for k in range(1, 5):
        yc = y0 + T + k * SLOT
        b.box(T, DIVIDER_TOP, yc - 0.3, yc + 0.3, z0 + T, z1 - T, mat="inside")
    # the flaps, hinged on the rim and standing open outward
    for which, length, deg in FLAPS:
        if which[1] == "z":
            s = 1.0 if which[0] == "+" else -1.0
            zz = z1 if s > 0 else z0
            xf = hinge('Y', Vector((H, 0.0, zz)), -s * deg)
            b.box(H, H + length, y0, y1, min(zz, zz - s * T), max(zz, zz - s * T), mat="card", xf=xf)
        else:
            s = 1.0 if which[0] == "+" else -1.0
            yy = y1 if s > 0 else y0
            xf = hinge('Z', Vector((H, yy, 0.0)), s * deg)
            b.box(H, H + length, min(yy, yy - s * T), max(yy, yy - s * T), z0 + T, z1 - T, mat="card", xf=xf)
    # ten rounds standing bullet up: the case to the mouth, a short neck, the bullet's ogive
    prof = [(T, 0.0), (T, CASE_R), (T + CASE_LEN - 3.0, CASE_R), (T + CASE_LEN, 6.7)]
    bullet = [(T + CASE_LEN, 6.5), (T + CASE_LEN + 6.0, 6.35), (T + CASE_LEN + 11.0, 5.2),
              (T + CASE_LEN + 15.0, 3.2), (T + ROUND_LEN - 0.6, 0.9), (T + ROUND_LEN, 0.0)]
    for i in range(5):
        for zc in (-SLOT / 2, SLOT / 2):
            yc = y0 + T + SLOT * (i + 0.5)
            b.lathe("x", (0.0, yc, zc), prof, seg=10, mat="brass")
            b.lathe("x", (0.0, yc, zc), bullet, seg=10, mat="copper")
    return b.to_object(NODE)


def unwrap(ob):
    """build_mp7.unwrap, then the printed outer faces (sides and ends, x within the walls) made PRINT times larger
    before packing, so the print gets most of the texture and the inside, divider and rounds the rest."""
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
    s = kit.K
    for f in bm.faces:
        c, n = f.calc_center_median(), f.normal
        x, y, z = c.x / s, c.y / s, -c.z / s
        outer = ((abs(n.z) > 0.7 and abs(z) > W / 2 - 0.05) or
                                   (abs(n.y) > 0.7 and abs(y) > L / 2 - 0.05))
        if outer and x <= H:
            for lp in f.loops:
                lp[uv].uv *= PRINT
    bmesh.update_edit_mesh(ob.data)
    bpy.ops.uv.pack_islands(rotate=True, margin=0.005)
    bpy.ops.object.mode_set(mode='OBJECT')


def canvas(path):
    img = bpy.data.images.load(path)
    w, h = img.size
    arr = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(arr)
    bpy.data.images.remove(img)
    arr = arr.reshape(h, w, 4)[::-1, :, :3]                      # rows top to bottom, sRGB 0..1
    return arr * 255.0


def sample(img, u, v):
    """img rows top (v = 1) to bottom (v = 0), u 0..1 left to right."""
    h, w = img.shape[:2]
    cu = np.clip((u * w).astype(int), 0, w - 1)
    cv = np.clip(((1.0 - v) * h).astype(int), 0, h - 1)
    return img[cv, cu]


def paint(maps, load):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, m in enumerate(MATS):
        col[mat == i] = BASE[m]
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    card = mat == MATS.index("card")
    walls = card & (x <= H + 0.01)
    side, end = canvas(os.path.join(BOX_ART, "127x55_%s_side.png" % load)), \
        canvas(os.path.join(BOX_ART, "127x55_%s_end.png" % load))
    v = x / H
    # outer faces; u runs so that each reads left to right seen from outside in game (checked on make_mp7_art.py's
    # renderer, which draws as the game does)
    for sel, u, img in ((walls & (n[..., 2] > 0.7) & (z > W / 2 - 0.05), (L / 2 - y) / L, side),
                        (walls & (n[..., 2] < -0.7) & (z < -W / 2 + 0.05), (L / 2 + y) / L, side),
                        (walls & (n[..., 1] > 0.7) & (y > L / 2 - 0.05), (W / 2 + z) / W, end),
                        (walls & (n[..., 1] < -0.7) & (y < -L / 2 + 0.05), (W / 2 - z) / W, end)):
        col[sel] = sample(img, u[sel], v[sel])
    # the bullets' tips
    tip = TIPS[load]
    if tip is not None:
        colour, f0 = tip
        f = (x - (T + CASE_LEN)) / (ROUND_LEN - CASE_LEN)
        col[(mat == MATS.index("copper")) & (f >= f0)] = colour
    # card fibre and grime, ambient occlusion, a little shine on the metal
    noise = kit.vnoise(p, 1.5, 11)
    col *= (0.93 + 0.12 * noise)[..., None]
    ao = np.clip(maps["occ"][..., 1], 0, 1)
    metal = (mat == MATS.index("brass")) | (mat == MATS.index("copper"))
    col *= np.where(metal, 0.8 + 0.2 * ao, 0.6 + 0.4 * ao)[..., None]      # the tips must still read in the box
    e = np.clip(maps["occ"][..., 2] * 9.0, 0, 1)
    col += (e * 30.0)[..., None] * metal[..., None]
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
        kit.save_png(col, SIZE, os.path.join(TEX_DIR, "%s_%s.png" % (NODE, load)))
    bounds = kit.bounds_of(ob)
    with open(BOUNDS_JSON, "w") as fh:
        json.dump({NODE: bounds}, fh, indent=2)
        fh.write("\n")
    kit.export([ob], FBX)
    print("%s tris %d min %s max %s" % (NODE, bounds["tris"], bounds["min"], bounds["max"]))


if __name__ == "__main__":
    main()
