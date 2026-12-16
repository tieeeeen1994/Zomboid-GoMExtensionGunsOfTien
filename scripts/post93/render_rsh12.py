"""Review renders of the RSh-12 (early) and the RSh-12M (late) (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_rsh12.py -- ABSOLUTE_OUT_DIR [early|late] [open] [cocked] [clip] [quick] [OPTIC]

Nodes read back from the FBX (body, cylinder READY or OPEN, hammer FIRED or READY = cocked) and turned upright again
(the guns are exported upside down, as GoM's pistols). The scene is the gun's mirror (the game's frame is
left-handed): flip a render left-right before reading it against a photo (photo_edges.py does, `mirror`). Views:
both sides, 3/4 views, top, front, rear, close-ups (`tg_*` trigger, guard and hammer, `cy_*` cylinder and frame,
`mz_*` muzzle and shroud, `gr_*` grip), `<gun>_photo*` the measuring photos' own frames for photo_edges.py /
openings.py / gap_scan.py; `clip` renders the moon clip alone.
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


# the measuring photos' frames: (view, direction, (w, h, x0, y0, px a mm, dir)); `dir` +1 = muzzle on the left
FRAMES = {"RSH12": [("photo", (-1, 0, 0), (700, 612, 16.0, 254.0, 1.887, 1))],
          "RSH12M": [("photo", (-1, 0, 0), (960, 632, -35.3, 178.0, 3.15, 1)),
                     ("photo_r", (1, 0, 0), (1200, 628, 1165.0, 324.5, 3.75, -1))]}


def main():
    setup()
    argv = sys.argv[sys.argv.index("--") + 2:]
    pts = json.load(open(os.path.join(HERE, "rsh12_points.json")))
    k = pts["_extras"]["k"]
    if "clip" in argv:
        o = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_RSh12_clip.fbx"),
                 os.path.join(TEX, "127x55MoonClip5_RSH12.png"), "127x55MoonClip5_RSH12")
        o.matrix_world = Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))
        for nm, d in (("clip_side", (-1, 0, 0)), ("clip_q", (-0.5, 0.6, -0.6)), ("clip_rear", (0, 1, 0))):
            render(nm, d, Vector((0, 0.022, 0)), 0.06, 800, 800)
        return
    gun = "RSH12M" if "late" in argv else "RSH12"
    tex = os.path.join(TEX, ("RSh12M" if gun == "RSH12M" else "RSh12") + ".png")
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % ("RSh12M" if gun == "RSH12M" else "RSh12"))
    opened, cocked = "open" in argv, "cocked" in argv
    extras = ("stock", "can", "canlong", "mount")
    optic = next((a for a in argv if a not in ("early", "late", "open", "cocked", "quick", "clip") + extras), None)
    quick = "quick" in argv
    g = pts[gun]
    L0, H0 = pts["_extras"]["origins_mm"][gun]
    allp = [load(fbx, tex, gun + "_BODY"), load(fbx, tex, gun + ("_CYLINDER_OPEN" if opened else "_CYLINDER_READY")),
            load(fbx, tex, gun + ("_HAMMER_READY" if cocked else "_HAMMER_FIRED"))]
    for o in allp:
        place(o)
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, g["scope"])
        allp.append(o)

    # the MTs-569 stock and the ASh-12's mount and cans (user, 2026-12-16)
    parts = os.path.join(MEDIA, "models_X/weapons/parts")
    if "stock" in argv:
        o = load(os.path.join(parts, "GunsOfTienPost93_RSh12_stock.fbx"), os.path.join(TEX, "RSh12_Stock.png"),
                 "RSH12_STOCK")
        place(o, g["stock"])
        allp.append(o)
    for flag, node in (("mount", "ASH12_Muzzle_Mount_Device"), ("can", "ASH12_Suppressor"),
                       ("canlong", "ASH12_Suppressor_Long")):
        if flag in argv or (flag == "mount" and ("can" in argv or "canlong" in argv)):
            o = load(os.path.join(parts, "GunsOfTienPost93_ASH12_parts.fbx"), os.path.join(TEX, "ASH12_parts.png"), node)
            place(o, g["canon"])
            allp.append(o)

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    tag = gun.lower() + ("_open" if opened else "") + ("_cocked" if cocked else "") + ("_" + optic if optic else "") + "_"
    tag += "".join(f + "_" for f in extras if f in argv)
    centre, length = C(170.0, 70.0), 400.0 * k
    if "stock" in argv or "canlong" in argv:
        lo = -480.0 if "canlong" in argv else (-280.0 if "can" in argv else -20.0)
        hi = 690.0 if "stock" in argv else 370.0
        centre, length = C((lo + hi) / 2, 70.0), (hi - lo) * k
    elif "can" in argv:
        centre, length = C(80.0, 80.0), 500.0 * k
    views = (("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
             ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)), ("q_rear_left", (-0.6, 0.65, -0.45)),
             ("top", (0, 0, -1)), ("bottom", (0, 0, 1)))
    for name, d in views[:2] if quick else views:
        render(tag + name, d, centre, length, 1600, 1000)
    if not quick:
        tgL = 245.0 if gun == "RSH12" else 210.0
        for name, d in (("tg_left", (-1, 0, 0)), ("tg_right", (1, 0, 0)), ("tg_q_left", (-0.62, -0.5, 0.45))):
            render(tag + name, d, C(tgL + 20.0, 80.0), 130.0 * k, 1000, 900)
        cyL = 225.0 if gun == "RSH12" else 180.0
        for name, d in (("cy_left", (-1, 0, 0)), ("cy_right", (1, 0, 0)), ("cy_q_left", (-0.62, -0.5, -0.45)),
                        ("cy_q_rear", (-0.5, 0.7, -0.5))):
            render(tag + name, d, C(cyL, 112.0), 140.0 * k, 1100, 900)
        for name, d in (("mz_left", (-1, 0, 0)), ("mz_q_left", (-0.62, -0.5, -0.45)), ("mz_q_right", (0.7, -0.45, -0.5))):
            render(tag + name, d, C(70.0, 112.0), 170.0 * k, 1100, 800)
        for name, d in (("gr_left", (-1, 0, 0)), ("gr_right", (1, 0, 0)), ("gr_rear", (0, 1, 0))):
            render(tag + name, d, C(300.0 if gun == "RSH12" else 270.0, 40.0), 160.0 * k, 900, 1000)
        render(tag + "front", (0, -1, 0), C(150.0, 80.0), 190.0 * k, 900, 900)
        render(tag + "rear", (0, 1, 0), C(150.0, 80.0), 190.0 * k, 900, 900)
    for nm, d, (w, h, x0, y0, s, dr) in FRAMES[gun]:
        cL, cH = dr * (w / 2 - x0) / s, 100.0 - (h / 2 - y0) / s
        render(tag + nm, d, C(cL, cH), (w / s) * k, w * 2, h * 2)


main()
