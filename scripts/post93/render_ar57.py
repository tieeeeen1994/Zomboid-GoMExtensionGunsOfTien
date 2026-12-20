"""Review renders of the AR-57 family (Blender 5.2, headless), render_f2000_m17.py's way.

    blender -b --factory-startup -P scripts/post93/render_ar57.py -- ABSOLUTE_OUT_DIR GUN [nomag] [fd] [OPTIC] [only:VIEW]

GUN: AR57 | AR57ULTC; `fd` draws the body with its sights folded (always with an OPTIC). Parts read back from the FBX and placed at their points as the engine does
(GoM's M4 stock at `stock`, the P90's magazine at `magazine`, a GoM optic at `scope`). The scene is the gun's mirror:
flip every render left-right before reading it against a photo. Views: both sides, 3/4 views, top, bottom, front, rear,
and `<gun>_world` = the gun's left side in world mm at 3 px a mm (WORLD below), which ar57_edges.py turns into the
measuring photo's own frame (the builder stretches the receiver between the pins, so it is not a plain crop).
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
MAIN = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
GOM = "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media"
ARGV = sys.argv[sys.argv.index("--") + 1:]
OUT, GUN, FLAGS = ARGV[0], ARGV[1], ARGV[2:]
WORLD = (-250.0, 680.0, -130.0, 110.0)      # the `world` view: y from, to and z from, to (mm about the grip origin)
PX = 3.0


def load(path, texture, keep):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    img = bpy.data.images.load(texture, check_existing=True)
    m = bpy.data.materials.new(os.path.basename(texture))
    m.roughness, m.metallic = 1.0, 0.0          # no shine: black paint must stay black, as in game
    t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = img
    t.interpolation = 'Closest'
    m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0])
    found = None
    for o in set(bpy.data.objects) - before:
        if o.type == 'MESH' and found is None and o.name.split(".")[0] == keep:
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
    o.matrix_world = mat @ Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))      # mesh data z is game -z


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


def main():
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

    nomag = "nomag" in FLAGS
    only = next((a[5:] for a in FLAGS if a.startswith("only:")), None)
    optic = next((a for a in FLAGS if a not in ("nomag", "fd") and not a.startswith("only:")), None)
    fd = "fd" in FLAGS or optic is not None
    g = json.load(open(os.path.join(HERE, GUN.lower() + "_points.json")))
    k = g["_extras"]["k"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % GUN)
    tex = GOM + "/textures/weapons/firearms/assault_rifles/M4A1.png"
    parts = []
    for node, point in (("BODY_FD" if fd else "BODY", None), ("BOLT", None), ("HANDLE", None), ("STOCK", g["stock"])):
        o = load(fbx, tex, GUN + "_" + node)
        place(o, point)
        parts.append(o)
    if not nomag:
        o = load(os.path.join(MAIN, "models_X/weapons/magazines/GunsOfTienPost93_P90_magazines.fbx"),
                 os.path.join(MAIN, "textures/weapons/GunsOfTienPost93/57x28Magazine50_P90.png"), "57x28Magazine50_P90")
        place(o, g["magazine"])
        parts.append(o)
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, g["scope"])
        parts.append(o)
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o not in parts

    tag = GUN.lower() + ("_nomag" if nomag else "") + ("_fd" if fd and not optic else "") + ("_" + optic if optic else "") + "_"
    y0, y1, z0, z1 = WORLD
    centre = Vector((0.0, (y0 + y1) / 2.0 * k, (z0 + z1) / 2.0 * k))
    views = [("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
             ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)), ("q_rear_left", (-0.6, 0.65, -0.45)),
             ("q_under", (-0.6, -0.5, 0.55)), ("top", (0, 0, -1)), ("bottom", (0, 0, 1)), ("front", (0, -1, 0)),
             ("rear", (0, 1, 0))]
    for name, d in views:
        if only in (None, name):
            render(tag + name, d, centre, (y1 - y0) * 1.05 * k, 2000, 1000)
    for name, d in (("up_q_left", (-0.6, -0.45, -0.55)), ("up_q_right", (0.6, -0.45, -0.55)), ("up_left", (-1, 0, 0)),
                    ("up_right", (1, 0, 0)), ("up_top", (0, 0, -1))):       # the upper close up
        if only in (None, name):
            render(tag + name, d, Vector((0.0, 250.0 * k, 55.0 * k)), 520.0 * k, 2000, 800)
    if only in (None, "world"):
        render(tag + "world", (-1, 0, 0), centre, (y1 - y0) * k, int((y1 - y0) * PX), int((z1 - z0) * PX))
    if only in (None, "world_r"):           # the same window from the gun's right (ar57_review.py)
        render(tag + "world_r", (1, 0, 0), centre, (y1 - y0) * k, int((y1 - y0) * PX), int((z1 - z0) * PX))

main()
