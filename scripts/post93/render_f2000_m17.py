"""Review renders of the F2000 family and the M17 / M18 (Blender 5.2, headless), render_vks.py's way.

    blender -b --factory-startup -P scripts/post93/render_f2000_m17.py -- ABSOLUTE_OUT_DIR GUN [fd] [nomag] [OPTIC]

GUN: F2000 | F2000TAC | F2000GL | M17 | M18; `rails` adds the Tactical's side rails with a light and a laser; `lg` draws the F2000GL's launcher body (leaf raised). Parts read back from the FBX and placed at their points as the engine
does. The scene is the gun's mirror: flip every render left-right before reading it against a photo. Views: both
sides, 3/4 views, top, front, rear, and `<gun>_photo` = the measuring photo's own frame (PHOTO below) for
photo_overlay.py / openings.py / gap_scan.py.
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
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
GOM = "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media"
ARGV = sys.argv[sys.argv.index("--") + 1:]
OUT, GUN, FLAGS = ARGV[0], ARGV[1], ARGV[2:]
PISTOL = GUN in ("M17", "M18")
# photo_overlay.py's window of each gun's measuring photo (L_FROM, L_TO, H_FROM, H_TO): the `<gun>_photo` view
WINDOW = {"F2000": (-10.0, 700.0, -60.0, 262.0), "F2000GL": (-55.0, 700.0, -20.0, 262.0), "M17": (-5.0, 210.0, -40.0, 152.0),
          "M18": (-5.0, 190.0, -40.0, 152.0)}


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
        if o.type == 'MESH' and (o.name == keep or (keep is None and found is None)):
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
    # mesh data z is game -z; a pistol is stored turned upside down (x, z negated): drawn upright here
    o.matrix_world = mat @ Matrix.Diagonal((-1.0, 1.0, 1.0, 1.0) if PISTOL else (1.0, 1.0, -1.0, 1.0))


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

    fd, nomag, rails, lg = "fd" in FLAGS, "nomag" in FLAGS, "rails" in FLAGS, "lg" in FLAGS
    optic = next((a for a in FLAGS if a not in ("fd", "nomag", "rails", "lg")), None)
    g = json.load(open(os.path.join(HERE, GUN.lower() + "_points.json")))
    ex = g["_extras"]
    k = ex["k"]
    L0, H0 = ex["photo_origin_mm"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % GUN)
    tex = os.path.join(TEX, GUN + ".png")
    pistol = GUN in ("M17", "M18")
    parts = [load(fbx, tex, GUN + "_BODY" + ("_FD" if (fd or optic) and GUN == "F2000TAC" else "")
                  + ("_LG" if lg else ""))]
    place(parts[0])
    for node in (("SLIDE",) if pistol else ("BOLT", "HANDLE")):
        o = load(fbx, tex, GUN + "_" + node)
        place(o)
        parts.append(o)
    if not nomag:
        if pistol:
            name = ex["magazines"][{"mag21": 1, "mag23": 2}.get(optic, 0)]
            o = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M17_magazines.fbx"),
                     os.path.join(TEX, name + ".png"), name)
        else:                                # GoM's STANAG 30 at our size (the main mod's _GoT copy = GoM's mesh)
            o = load(GOM + "/models_X/weapons/magazines/assault_rifles.fbx",
                     GOM + "/textures/weapons/magazines/assault_rifles/556x45Magazine30_STANAG.png",
                     "556x45Magazine30_STANAG")
        place(o, None if pistol else g["magazine"])
        if not pistol:                       # models_stanag.txt: scale = 0.9277
            o.matrix_world = o.matrix_world @ Matrix.Diagonal((0.9277, 0.9277, 0.9277, 1.0))
        parts.append(o)
    if optic and optic.startswith("bay:"):     # GoM's bayonet knife at the bayonet point, e.g. bay:M9
        knife = optic[4:] + "_BAYONET"
        o = load(GOM + "/models_X/weapons/melee/%s.fbx" % knife, GOM + "/textures/weapons/melee/%s.png" % knife, None)
        place(o, g["bayonet"])
        parts.append(o)
    elif optic and not optic.startswith("mag"):
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, g["scope"])
        parts.append(o)
    if rails:                                # the Tactical's side sections, GoM's SR-7 light and LRX-7 laser on them
        for node, point in (("RAIL_LEFT", "rail_left"), ("RAIL_RIGHT", "rail_right")):
            o = load(fbx, tex, GUN + "_" + node)
            place(o, g[point])
            parts.append(o)
        for part, point in (("SR7_Light", "light_left"), ("LRX-7_Laser", "laser_right")):
            o = load(GOM + "/models_X/weapons/parts/pointers.fbx",
                     GOM + "/textures/weapons/parts/pointers/%s.png" % part, part)
            place(o, g[point])
            parts.append(o)
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o not in parts

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    tag = GUN.lower() + ("_fd" if fd else "") + ("_nomag" if nomag else "") + ("_rails" if rails else "") + ("_lg" if lg else "") + ("_" + optic.replace(":", "") if optic else "") + "_"
    total = ex["length_mm"]
    centre = C(total / 2.0, ex.get("centre_h", 110.0))
    length = total * 1.25 * k
    w, h = (1400, 1100) if pistol else (2000, 1000)
    for name, d in (("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
                    ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)),
                    ("q_rear_left", (-0.6, 0.65, -0.45)), ("top", (0, 0, -1)), ("bottom", (0, 0, 1)),
                    ("front", (0, -1, 0)), ("rear", (0, 1, 0))):
        render(tag + name, d, centre, length, w, h)
    if GUN in ("F2000", "F2000GL"):          # the sight's tunnel: both openings close up, and down its axis
        for name, d in (("cv_q_front", (0.45, 0.8, 0.35)), ("cv_q_rear", (-0.45, -0.8, 0.3)),
                        ("cv_axis_rear", (0.0, 1.0, 0.035)), ("cv_left", (-1, 0, 0))):
            render(tag + name, d, C(300.0, 222.0), 300.0 * k, 1100, 900)
    if GUN == "F2000TAC":                    # the folding sights close up
        for name, d in (("st_right", (1, 0, 0)), ("st_q", (-0.6, -0.45, -0.55)), ("st_q_rear", (0.55, 0.6, -0.5))):
            render(tag + name, d, C(250.0, 215.0), 330.0 * k, 1400, 700)
    if not pistol:                           # the grip, guard and trigger close up
        for name, d in (("tg_left", (-1, 0, 0)), ("tg_right", (1, 0, 0)), ("tg_q", (-0.6, -0.4, 0.5))):
            render(tag + name, d, C(330.0, 70.0), 260.0 * k, 1100, 900)
        for name, d in (("mz_q", (0.5, -0.7, -0.3)), ("mz_left", (-1, 0, 0))):
            render(tag + name, d, C(120.0, 130.0), 260.0 * k, 1100, 900)
    win = WINDOW.get(GUN) or WINDOW.get("F2000" if GUN.startswith("F2000") else GUN)
    if win:                                  # photo_overlay.py's window: L_FROM L_TO H_FROM H_TO, 3 px a mm
        la, lb, ha, hb = win
        render(tag + "photo", (1, 0, 0), C((la + lb) / 2.0, (ha + hb) / 2.0), (lb - la) * k,
               int((lb - la) * 3), int((hb - ha) * 3))

main()
