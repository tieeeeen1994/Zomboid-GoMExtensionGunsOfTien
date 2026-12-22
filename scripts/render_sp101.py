"""Review renders of the Ruger SP101s (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/render_sp101.py -- ABSOLUTE_OUT_DIR [2|3|22] [open] [cocked] [quick]

As scripts/post93/render_rsh12.py: nodes read back from the FBX and turned upright, the scene the gun's mirror (flip a
render before reading it against a photo; photo_edges.py does). `photo*` views are the measuring photos' own frames.
"""

import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "..", "Contents/mods/GoMExtensionGunsOfTien/42/media")
OUT = sys.argv[sys.argv.index("--") + 1]
UPRIGHT = Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0))      # undo the handgun turn for display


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
    assert found, "no node %s in %s" % (keep, path)
    return found


def place(o, point=None):
    mat = Matrix.Identity(4)
    if point:
        rx, ry, rz = [math.radians(a) for a in point.get("rotate", [0, 0, 0])]
        mat = (Matrix.Translation(Vector(point["offset"])) @ Matrix.Rotation(rx, 4, 'X')
               @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z'))
    o.matrix_world = UPRIGHT @ mat @ Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))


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
    sc.display.shading.show_backface_culling = True
    sc.render.film_transparent = True
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = 'ORTHO'
    sc.collection.objects.link(cam)
    sc.camera = cam


# (view, direction, (w, h, x0, y0, px a mm, dir)): photo_edges.py's frames; `dir` -1 = muzzle on the right
FRAMES = {"SP101_3": [("photo", (1, 0, 0), (1600, 1600, 1587.0, 477.0, 7.71, -1))],
          "SP101_2": [("photo", (1, 0, 0), (1280, 1280, 1413.5, 356.0, 6.867, -1)),
                      ("photo_l", (-1, 0, 0), (1024, 698, -62.8, 153.8, 5.112, 1))]}


def main():
    setup()
    argv = sys.argv[sys.argv.index("--") + 2:]
    pts = json.load(open(os.path.join(HERE, "sp101_points.json")))
    k = pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    gun = next(("SP101_" + a for a in argv if a in ("2", "3", "22")), "SP101_3")
    opened, cocked, quick = "open" in argv, "cocked" in argv, "quick" in argv
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_%s.fbx" % gun)
    tex = os.path.join(MEDIA, "textures/weapons/GunsOfTien/%s.png" % gun)
    for node in ("_BODY", "_CYLINDER_OPEN" if opened else "_CYLINDER_READY", "_HAMMER_READY" if cocked else "_HAMMER_FIRED"):
        place(load(fbx, tex, gun + node))

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    tag = gun + ("_open" if opened else "") + ("_cocked" if cocked else "") + "_"
    views = (("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
             ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)), ("q_rear_left", (-0.6, 0.65, -0.45)),
             ("top", (0, 0, -1)), ("bottom", (0, 0, 1)))
    for name, d in views[:4] if quick else views:
        render(tag + name, d, C(90.0, 58.0), 250.0 * k, 1200, 750)
    if not quick:
        for name, d in (("tg_left", (-1, 0, 0)), ("tg_right", (1, 0, 0)), ("tg_q_left", (-0.62, -0.5, 0.45))):
            render(tag + name, d, C(115.0, 60.0), 90.0 * k, 1000, 900)
        for name, d in (("cy_left", (-1, 0, 0)), ("cy_right", (1, 0, 0)), ("cy_q_left", (-0.62, -0.5, -0.45)),
                        ("cy_q_rear", (-0.5, 0.7, -0.5)), ("cy_q_front", (-0.6, -0.75, -0.2))):
            render(tag + name, d, C(100.0, 90.0), 110.0 * k, 1100, 900)
        for name, d in (("gr_left", (-1, 0, 0)), ("gr_rear", (0, 1, 0))):
            render(tag + name, d, C(172.0, 40.0), 110.0 * k, 900, 1000)
        render(tag + "front", (0, -1, 0), C(100.0, 70.0), 130.0 * k, 900, 900)
        render(tag + "rear", (0, 1, 0), C(100.0, 70.0), 130.0 * k, 900, 900)
    for nm, d, (w, h, x0, y0, s, dr) in FRAMES.get(gun, []):
        render(tag + nm, d, C(dr * (w / 2 - x0) / s, 100.0 - (h / 2 - y0) / s), max(w, h) / s * k, w, h)


main()
