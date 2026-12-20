"""Review renders of the KelTec P50 and the Banshee Mk57s (Blender 5.2, headless), render_ar57.py's way.

    blender -b --factory-startup -P scripts/post93/render_p50_mk57.py -- ABSOLUTE_OUT_DIR GUN [nomag] [drum] [fd] [OPTIC]

GUN: P50 | BANSHEE5 | BANSHEE8. Parts are placed at their points as the engine does (the P50, held as a pistol, is
stored turned and drawn upright here); `drum` hangs the 55-round drum on a Banshee, `fd` or an OPTIC draws its body
with the sights folded. The scene is the gun's mirror: flip every render left-right before reading it against a photo.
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
PISTOL = GUN == "P50"
UP = Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0)) if PISTOL else Matrix.Identity(4)      # a turned gun drawn upright
DZ = Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))                                         # mesh data z is game -z


def load(path, texture, keep):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    m = bpy.data.materials.new(os.path.basename(texture))
    m.roughness, m.metallic = 1.0, 0.0
    t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(texture, check_existing=True)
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
    o.matrix_world = UP @ mat @ DZ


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
    flags = ("nomag", "drum", "fd")
    optic = next((a for a in FLAGS if a not in flags), None)
    fd = ("fd" in FLAGS or optic is not None) and not PISTOL
    g = json.load(open(os.path.join(HERE, GUN.lower() + "_points.json")))
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % GUN)
    tex = GOM + "/textures/weapons/firearms/assault_rifles/M4A1.png"
    P93T = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
    nodes = [("BODY", None), ("BOLT", None), ("HANDLE", None)] if PISTOL else \
        [("BODY_FD" if fd else "BODY", None), ("BOLT", None), ("STOCK", g["stock"])]
    parts = []
    for node, point in nodes:
        o = load(fbx, tex, GUN + "_" + node)
        place(o, point)
        parts.append(o)
    if "nomag" not in FLAGS:
        if PISTOL:
            o = load(os.path.join(MAIN, "models_X/weapons/magazines/GunsOfTienPost93_P90_magazines.fbx"),
                     os.path.join(MAIN, "textures/weapons/GunsOfTienPost93/57x28Magazine50_P90.png"), "57x28Magazine50_P90")
        elif "drum" in FLAGS:
            o = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_drum.fbx"),
                     os.path.join(P93T, "57x28Magazine55_FIVESEVEN.png"), "57x28Magazine55_FIVESEVEN")
        else:
            o = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_magazines.fbx"),
                     os.path.join(P93T, "57x28Magazine20_FIVESEVEN.png"), "57x28Magazine20_FIVESEVEN")
        place(o, g["magazine"])
        parts.append(o)
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, g["scope"])
        parts.append(o)
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o not in parts
    pts = [o.matrix_world @ v.co for o in parts for v in o.data.vertices]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    centre, size = (lo + hi) / 2.0, max(hi - lo) * 1.12
    print("PX_PER_MM %.3f" % (1800 * 0.000603 / size))          # for gap_scan.py
    tag = GUN.lower() + "".join("_" + f for f in FLAGS if f in flags) + ("_" + optic if optic else "") + "_"
    for name, d in (("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
                    ("q_right", (0.7, -0.45, -0.5)), ("q_under", (-0.6, -0.5, 0.55)), ("top", (0, 0, -1))):
        render(tag + name, d, centre, size, 1800, 1000)

main()
