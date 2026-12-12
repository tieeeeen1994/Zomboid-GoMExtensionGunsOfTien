"""Review renders of the Desert Eagle Auto Prototype beside GoM's Desert Eagle (Blender 5.2, headless), read back from the
FBX the game loads, turned upright, then with GoM's parts on its rails, placed as the engine does.

    blender -b --factory-startup -P scripts/post93/render_deagle_auto.py -- OUT_DIR
"""

import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.normpath(os.path.join(HERE, "..", "..", "Contents/mods/GoMExtensionGunsOfTienPost93/42/media"))
GOM = next(p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                          "3722134990/mods/GunsOfMarz/42.16/media"),
                       "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                       "42.16/media") if os.path.isdir(p))
OUT = sys.argv[sys.argv.index("--") + 1]


def load(path, texture, keep, shift=(0.0, 0.0, 0.0)):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    m = bpy.data.materials.new(keep)
    m.use_nodes = True
    t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(texture, check_existing=True)
    t.interpolation = 'Closest'
    m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0])
    m.node_tree.nodes.active = t
    found = None
    for o in set(bpy.data.objects) - before:
        if o.type == 'MESH' and o.name.split(".")[0] == keep:
            found = o
            o.data.materials.clear()
            o.data.materials.append(m)
            for p in o.data.polygons:
                p.material_index = 0
                p.use_smooth = False
            o.matrix_world = Matrix.Translation(Vector(shift))
        else:
            bpy.data.objects.remove(o)
    return found


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'
sc.display.shading.light = 'STUDIO'
sc.display.shading.color_type = 'TEXTURE'
sc.display.shading.show_cavity = True
sc.view_settings.view_transform = 'Standard'
sc.world = bpy.data.worlds.new("w")
sc.world.color = (0.16, 0.16, 0.17)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
cam.data.type = 'ORTHO'
sc.collection.objects.link(cam)
sc.camera = cam

ours = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_DEAGLEAUTO.fbx")
otex = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/DEAGLEAUTO.png")
mags = os.path.join(GOM, "models_X/weapons/magazines/pistols.fbx")
mtex = os.path.join(GOM, "textures/weapons/magazines/pistols/50Magazine8_DEAGLE.png")
sets = {"auto": [load(ours, otex, "DEAGLEAUTO_BODY"), load(ours, otex, "DEAGLEAUTO_SLIDE"), load(mags, mtex, "50Magazine8_DEAGLE")]}
fired = load(ours, otex, "DEAGLEAUTO_SLIDE", (0.0, -0.0385, 0.0))
gom = os.path.join(GOM, "models_X/weapons/firearms/DEAGLE.fbx")
gtex = os.path.join(GOM, "textures/weapons/firearms/pistols/DEAGLE.png")
sets["gom"] = [load(gom, gtex, "DEAGLE_BODY"), load(gom, gtex, "DEAGLE_SLIDE"), sets["auto"][2]]
sets["open"] = [sets["auto"][0], fired, sets["auto"][2]]


def shot(name, objs, d, centre, scale, w=1500, h=1000):
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o not in objs
    d = Vector(d).normalized()
    cam.location = Vector(centre) - d
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.ortho_scale = scale
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)


C = (0.0, 0.086, -0.002)
for tag, objs in sets.items():
    shot(tag + "_left", objs, (1, 0, 0), C, 0.225)
    shot(tag + "_right", objs, (-1, 0, 0), C, 0.225)
    shot(tag + "_q", objs, (0.75, -0.55, -0.45), C, 0.21)
shot("auto_selector", sets["auto"], (1, 0.15, -0.2), (0, 0.010, 0.014), 0.05, 1000, 700)
shot("auto_ports", sets["auto"], (0.7, -0.2, -0.75), (0, 0.165, 0.035), 0.07, 1000, 700)
shot("auto_under", sets["auto"], (0.6, -0.45, 0.65), (0, 0.110, 0.010), 0.19, 1000, 700)

# GoM's parts at the gun's points: game space is the data's with z mirrored (offset, then rotateXYZ in degrees)
PTS = json.load(open(os.path.join(HERE, "deagle_auto_points.json")))
FLIP = Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))
for tag, parts in {"a": [("scopes", "EXPS3_Sight", "scope_rail"), ("foregrips", "MKC_Foregrip", "foregrip")],
                   "b": [("scopes", "PL4_Sight", "scope"), ("pointers", "TL_Light", "underbarrel")],
                   "c": [("scopes", "PRL1_Scope", "scope_large"), ("pointers", "PJ-3_Laser", "underbarrel")],
                   "d": [("scopes", "Aimpoint_Sight", "scope_rail"), ("foregrips", "Stub_Foregrip", "foregrip")]}.items():
    on = []
    for fbx, node, point in parts:
        o = load(os.path.join(GOM, "models_X/weapons/parts", fbx + ".fbx"),
                 os.path.join(GOM, "textures/weapons/parts", fbx, node + ".png"), node)
        r = [math.radians(a) for a in PTS[point]["rotate"]]
        o.matrix_world = (FLIP @ Matrix.Translation(Vector(PTS[point]["offset"])) @ Matrix.Rotation(r[0], 4, 'X')
                          @ Matrix.Rotation(r[1], 4, 'Y') @ Matrix.Rotation(r[2], 4, 'Z') @ FLIP)
        on.append(o)
    shot("fit_%s_left" % tag, sets["auto"] + on, (1, 0, 0), (0.0, 0.075, 0.005), 0.24)
    shot("fit_%s_q" % tag, sets["auto"] + on, (0.75, -0.55, -0.45), (0.0, 0.075, 0.005), 0.23)
# the 30-round drum (build_deagle_drum.py) in both Desert Eagles
drum = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_DEAGLE_drum.fbx"),
            os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/50Magazine30_DEAGLE.png"), "50Magazine30_DEAGLE")
for tag in ("auto", "gom"):
    on = sets[tag][:2] + [drum]
    shot("drum_%s_left" % tag, on, (1, 0, 0), (0.0, 0.086, -0.030), 0.27)
    shot("drum_%s_q" % tag, on, (0.75, -0.55, -0.45), (0.0, 0.080, -0.025), 0.26)
    shot("drum_%s_front" % tag, on, (0, -1, 0), (0.0, 0.0, -0.030), 0.20)
