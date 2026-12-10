"""Review renders of the Mk 14 Mod 0 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_mk14.py -- ABSOLUTE_OUT_DIR [n1|out|in] [fired] [OPTIC]

Parts read back from the FBX and placed at their points as the engine does (offset, then rotateXYZ in degrees; mesh
data z is game -z), GoM's 762x51Magazine20_M14 at the builder's scale on `magazine`. The stock: `n1` where the
measuring photo has it (the default), `out` / `in` at the `stock` / `stock_folded` points. Workbench views: both
sides, 3/4 views, top, front, rear, close-ups (`tg_*` trigger and guard, `st_*` stock, `mz_*` muzzle, `rc_*`
receiver), `mk14_photo` the measuring photo's own frame (scripts/post93/mk14_edges.py, scripts/openings.py) and
`mk14_crop_<part>` its (L, H) windows for scripts/photo_overlay.py (--flip --mirror: the scene is the gun's mirror).
"""

import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
GOM = "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media"
OUT = sys.argv[sys.argv.index("--") + 1]

# (name, L_from, L_to, H_from, H_to, px per mm) in N1's frame
CROPS = [("nose", -180, 60, 40, 140, 5.0), ("front", -10, 260, 40, 140, 5.0), ("mid", 240, 470, -75, 145, 5.0),
         ("grip", 385, 545, -78, 50, 8.0), ("guard", 392, 456, 0, 44, 16.0), ("rear", 480, 755, -55, 115, 5.0),
         ("receiver", 250, 470, 84, 142, 7.0)]


def load(path, texture, keep):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    img = bpy.data.images.load(texture, check_existing=True)
    m = bpy.data.materials.new(os.path.basename(texture))
    t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = img
    t.interpolation = 'Closest'
    m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0])
    found = None
    for o in set(bpy.data.objects) - before:
        if o.type == 'MESH' and o.name == keep:
            found = o
            o.data.materials.clear()
            o.data.materials.append(m)
        else:
            bpy.data.objects.remove(o)
    return found


def place(o, point=None, scale=1.0):
    mat = Matrix.Identity(4)
    if point:
        rx, ry, rz = [math.radians(a) for a in point.get("rotate", [0, 0, 0])]
        mat = (Matrix.Translation(Vector(point["offset"])) @ Matrix.Rotation(rx, 4, 'X')
               @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z'))
    o.matrix_world = mat @ Matrix.Diagonal((scale, scale, -scale, 1.0))


def show_only(objs):
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o not in objs


def render(name, direction, centre, scale, w, h):
    cam = bpy.data.objects["cam"]
    d = Vector(direction).normalized()
    cam.location = Vector(centre) - d * 2.0
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if abs(d.z) > 0.99:
        cam.rotation_euler = (0.0 if d.z < 0 else math.pi, 0.0, math.radians(-90.0))
    cam.data.ortho_scale = scale
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)


def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'STUDIO'
    sc.display.shading.color_type = 'TEXTURE'
    sc.display.shading.show_cavity = True
    sc.display.shading.show_backface_culling = True       # as the game draws: an inside-out shell shows as a hole
    sc.render.film_transparent = True
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = 'ORTHO'
    sc.collection.objects.link(cam)
    sc.camera = cam


def main():
    setup()
    argv = sys.argv[sys.argv.index("--") + 1:]
    state = next((a for a in argv[1:] if a in ("n1", "out", "in")), "n1")
    fired = "fired" in argv[1:]
    optic = next((a for a in argv[1:] if a not in ("n1", "out", "in", "fired")), None)
    pts = json.load(open(os.path.join(HERE, "mk14_points.json")))
    gun, ex = pts["MK14"], pts["_extras"]
    k = ex["k"]
    L0, H0 = ex["photo_origin_mm"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_MK14.fbx")
    tex = os.path.join(TEX, "MK14.png")
    body, bolt, stock = load(fbx, tex, "MK14_BODY"), load(fbx, tex, "MK14_BOLT"), load(fbx, tex, "MK14_STOCK")
    mag = load(GOM + "/models_X/weapons/magazines/battle_rifles.fbx",
               GOM + "/textures/weapons/magazines/battle_rifles/762x51Magazine20_M14.png", "762x51Magazine20_M14")
    place(body)
    place(bolt, gun["bolt_fired"] if fired else None)
    so = dict(gun["stock"])
    if state == "n1":
        so["offset"] = [so["offset"][0], so["offset"][1] + ex["stock_out_mm"] * k, so["offset"][2]]
    elif state == "in":
        so = gun["stock_folded"]
    place(stock, so)
    place(mag, gun["magazine"], ex["mag_scale"])
    allp = [body, bolt, stock, mag]
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, gun["scope"])
        allp.append(o)
    show_only(allp)

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    centre = C(285.0, 50.0)
    length = 1020.0 * k
    tag = "mk14_%s_" % (state + ("_fired" if fired else "") + ("_" + optic if optic else ""))
    for name, d in (("right", (1, 0, 0)), ("left", (-1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
                    ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)),
                    ("q_rear_left", (-0.6, 0.65, -0.45)), ("q_rear_right", (0.6, 0.65, -0.45)), ("top", (0, 0, -1)),
                    ("bottom", (0, 0, 1))):
        render(tag + name, d, centre, length, 2000, 1000)
    for name, d in (("tg_right", (1, 0, 0)), ("tg_left", (-1, 0, 0)), ("tg_q_left", (-0.62, -0.5, 0.45)),
                    ("tg_q_right", (0.7, 0.45, 0.5)), ("tg_under", (0.3, 0.2, 0.93))):
        render(tag + name, d, C(440.0, 0.0), 170.0 * k, 1000, 800)          # the trigger, guard and grip close up
    for name, d in (("st_right", (1, 0, 0)), ("st_left", (-1, 0, 0)), ("st_q_rear_left", (-0.6, 0.65, -0.45)),
                    ("st_q_front_right", (0.6, -0.6, -0.5)), ("st_top", (0, 0, -1))):
        render(tag + name, d, C(640.0, 40.0), 300.0 * k, 1100, 800)         # the stock close up
    for name, d in (("mz_right", (1, 0, 0)), ("mz_q_left", (-0.62, -0.5, -0.45)), ("mz_q_right", (0.7, -0.45, -0.5))):
        render(tag + name, d, C(-70.0, 95.0), 260.0 * k, 1000, 700)         # the muzzle end close up
    for name, d in (("rc_right", (1, 0, 0)), ("rc_left", (-1, 0, 0)), ("rc_q_right", (0.6, -0.3, -0.6)),
                    ("rc_q_left", (-0.6, -0.3, -0.6))):
        render(tag + name, d, C(360.0, 105.0), 260.0 * k, 1100, 700)        # the receiver and rear sight close up
    render(tag + "front", (0, -1, 0), C(300.0, 60.0), 260.0 * k, 900, 900)
    render(tag + "rear", (0, 1, 0), C(300.0, 60.0), 260.0 * k, 900, 900)
    ph = ex["photo"]
    (w, h), x0, y0, s = ph["size"], ph["x0"], ph["y0"], ph["s"]
    cL, cH = (x0 - w / 2) / s, 100.0 - (h / 2 - y0) / s
    render("mk14_photo" if state == "n1" and not fired and not optic else tag + "photo", (1, 0, 0), C(cL, cH),
           (w / s) * k, w, h)
    if state == "n1" and not fired and not optic:
        for name, la, lb, ha, hb, px in CROPS:
            render("mk14_crop_" + name, (1, 0, 0), C((la + lb) / 2, (ha + hb) / 2), max(lb - la, hb - ha) * k,
                   int(round((lb - la) * px)), int(round((hb - ha) * px)))


main()
