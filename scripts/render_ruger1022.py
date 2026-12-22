"""Review renders of the 10/22 rifles and their magazines (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/render_ruger1022.py -- ABSOLUTE_OUT_DIR [carbine|intl] [10|25|30|bx] [back] [quick]

As scripts/render_sp101.py; `back` draws the bolt at `bolt_fired`; `photo*` are the measuring photos' own frames.
"""

import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "..", "Contents/mods/GoMExtensionGunsOfTien/42/media")
MEDIA93 = MEDIA.replace("GunsOfTien/42", "GunsOfTienPost93/42")
OUT = sys.argv[sys.argv.index("--") + 1]
UPRIGHT = Matrix.Identity(4)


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
FRAMES = {"R1022": [("photo", (1, 0, 0), (2057, 600, 1952.0, 211.5, 1.982, -1)),
                    ("photo_l", (-1, 0, 0), (1320, 1320, 5.0, 568.5, 1.396, 1))],
          "R1022INTL": [("photo", (1, 0, 0), (5565, 1118, 5428.0 + 8.5 * 5.633, 170.0, 5.633, -1))]}
MAGS = {"10": "22LRMagazine10_R1022", "25": "22LRMagazine25_R1022", "30": "22LRMagazine30_R1022", "bx": "22LRMagazine25_BX25"}


def main():
    setup()
    argv = sys.argv[sys.argv.index("--") + 2:]
    pts = json.load(open(os.path.join(HERE, "ruger1022_points.json")))
    k = pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    gun = "R1022INTL" if "intl" in argv else "R1022"
    mag = next((a for a in argv if a in MAGS), "10")
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_%s.fbx" % gun)
    tex = os.path.join(MEDIA, "textures/weapons/GunsOfTien/%s.png" % gun)
    place(load(fbx, tex, gun + "_BODY"))
    place(load(fbx, tex, gun + "_BOLT"), pts[gun]["bolt_fired"] if "back" in argv else None)
    if mag == "bx":
        m = load(os.path.join(MEDIA93, "models_X/weapons/magazines/GunsOfTienPost93_R1022_BX25.fbx"),
                 os.path.join(MEDIA93, "textures/weapons/GunsOfTienPost93/22LRMagazine25_BX25.png"), MAGS[mag])
    else:
        m = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_R1022_magazines.fbx"),
                 os.path.join(MEDIA, "textures/weapons/GunsOfTien/22LRMagazines_R1022.png"), MAGS[mag])
    place(m, pts[gun]["magazine"])

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    tag = gun + ("_back" if "back" in argv else "") + ("" if mag == "10" else "_" + mag) + "_"
    views = (("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
             ("q_right", (0.7, -0.45, -0.5)), ("top", (0, 0, -1)), ("bottom", (0, 0, 1)))
    for name, d in views[:2] if quick_only(argv) else views:
        render(tag + name, d, C(470.0, 40.0), 1000.0 * k, 1800, 520)
    if not quick_only(argv):
        for name, d in (("rc_left", (-1, 0, 0)), ("rc_right", (1, 0, 0)), ("rc_q_right", (0.7, -0.45, -0.5)),
                        ("rc_q_low", (-0.6, -0.5, 0.6)), ("rc_q_rear", (0.6, 0.6, -0.55))):
            render(tag + name, d, C(530.0, 75.0), 230.0 * k, 1200, 800)
        for name, d in (("fr_left", (-1, 0, 0)), ("fr_q_right", (0.7, -0.45, -0.5))):
            render(tag + name, d, C(130.0, 90.0), 300.0 * k, 1200, 500)
        for name, d in (("bt_left", (-1, 0, 0)), ("bt_q", (0.6, 0.6, -0.55))):
            render(tag + name, d, C(790.0, 20.0), 330.0 * k, 1200, 800)
        render(tag + "rear", (0, 1, 0), C(500.0, 30.0), 200.0 * k, 700, 900)
        for nm, d, (w, h, x0, y0, s, dr) in FRAMES[gun]:
            render(tag + nm, d, C(dr * (w / 2 - x0) / s, 100.0 - (h / 2 - y0) / s), max(w, h) / s * k, w, h)


def quick_only(argv):
    return "quick" in argv


main()
