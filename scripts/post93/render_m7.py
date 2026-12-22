"""Review renders of the M7 and the M8 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_m7.py -- ABSOLUTE_OUT_DIR [m7|m8] [folded] [fired] [mag25] [rd|fd] [can|shortcan] [quick] [OPTIC]

Parts read back from the FBX and placed at their points as the engine does (offset, then rotateXYZ in degrees; mesh
data z is game -z). The scene is the gun's mirror (the game's frame is left-handed): flip every render left-right
before reading it against a photo (photo_edges.py does, `mirror`). Workbench views: both sides, 3/4 views, top,
front, rear, close-ups (`tg_*` trigger and guard, `st_*` stock, `mz_*` muzzle, `rc_*` receiver), `<gun>_photo` the
left measuring photo's own frame (M1) and `<gun>_photo_r` the right one's (R1) for photo_edges.py / openings.py /
gap_scan.py.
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
    argv = sys.argv[sys.argv.index("--") + 2:]
    gun = "M8" if "m8" in argv else "M7"
    folded, fired, mag25 = "folded" in argv, "fired" in argv, "mag25" in argv
    optic = next((a for a in argv if a not in ("m7", "m8", "folded", "fired", "mag25", "quick", "can", "shortcan", "rd", "fd")), None)
    quick = "quick" in argv
    pts = json.load(open(os.path.join(HERE, "m7_points.json")))
    g, ex = pts[gun], pts["_extras"]
    k = ex["k"]
    L0, H0 = ex["photo_origin_mm"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % gun)
    tex = os.path.join(TEX, gun + ".png")
    sights = next((a.upper() for a in argv if a in ("rd", "fd")), "")      # the iron sights' state: up, RD, FD
    allp = [load(fbx, tex, gun + "_BODY" + ("_" + sights if sights else "")), load(fbx, tex, gun + "_BOLT"),
            load(fbx, tex, gun + "_CHARGING_HANDLE")]
    place(allp[0])
    place(allp[1], g["bolt_fired"] if fired else None)
    place(allp[2])
    can = next((a for a in argv if a in ("can", "shortcan")), None)
    if can:
        pf = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_M7_parts.fbx")
        for node in ("68x51_Muzzle_Mount_Device", "SLX68_Suppressor" if can == "can" else "SLX68_Suppressor_Short"):
            o = load(pf, os.path.join(TEX, "M7_parts.png"), node)
            place(o, g["canon"])
            allp.append(o)
    if "stock" in g:
        st = load(fbx, tex, gun + "_STOCK")
        place(st, g["stock_folded" if folded else "stock"])
        allp.append(st)
    mag = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M7_magazines.fbx"),
               os.path.join(TEX, "M7_magazines.png"), "68x51Magazine25_M7" if mag25 else "68x51Magazine20_M7")
    place(mag, g["magazine"])
    allp.append(mag)
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, g["scope"])
        allp.append(o)
    show_only(allp)

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    state = ("_folded" if folded else "") + ("_fired" if fired else "") + ("_mag25" if mag25 else "") + \
            ("_" + optic if optic else "") + ("_" + can if can else "") + \
            ("_" + sights.lower() if sights else "")
    tag = gun.lower() + state + "_"
    centre = C(310.0, 45.0)
    length = 900.0 * k
    views = (("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
             ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)),
             ("q_rear_left", (-0.6, 0.65, -0.45)), ("q_rear_right", (0.6, 0.65, -0.45)), ("top", (0, 0, -1)),
             ("bottom", (0, 0, 1)))
    for name, d in views[:2] if quick else views:
        render(tag + name, d, centre, length, 2000, 1000)
    if not quick:
        for name, d in (("tg_left", (-1, 0, 0)), ("tg_right", (1, 0, 0)), ("tg_q_left", (-0.62, -0.5, 0.45)),
                        ("tg_under", (0.3, 0.2, 0.93))):
            render(tag + name, d, C(440.0, 5.0), 180.0 * k, 1000, 800)
        for name, d in (("st_left", (-1, 0, 0)), ("st_right", (1, 0, 0)), ("st_q_rear_left", (-0.6, 0.65, -0.45)),
                        ("st_top", (0, 0, -1))):
            render(tag + name, d, C(630.0, 75.0), 250.0 * k, 1100, 800)
        for name, d in (("mz_left", (-1, 0, 0)), ("mz_q_left", (-0.62, -0.5, -0.45)), ("mz_q_right", (0.7, -0.45, -0.5))):
            render(tag + name, d, C(20.0, 105.0), 260.0 * k, 1000, 700)
        for name, d in (("rc_left", (-1, 0, 0)), ("rc_right", (1, 0, 0)), ("rc_q_right", (0.6, -0.3, -0.6)),
                        ("rc_q_left", (-0.6, -0.3, -0.6))):
            render(tag + name, d, C(400.0, 90.0), 280.0 * k, 1100, 700)
        render(tag + "front", (0, -1, 0), C(300.0, 60.0), 260.0 * k, 900, 900)
        render(tag + "rear", (0, 1, 0), C(300.0, 60.0), 260.0 * k, 900, 900)
    # the measuring photos' own frames, 2 x their size
    frames = [("photo", (-1, 0, 0), (1867, 467, 411.0, 113.25, 2.0126, 1)),
              ("photo_r", (1, 0, 0), (1000, 700, 907.0, 333.0, 1.1868, -1))]
    if gun == "M8":                                      # X1's frame (photo_edges.py m8)
        frames = [("photo", (1, 0, 0), (1976, 476, 1708.7, 121.6, 2.27, -1))]
    for nm, d, (w, h, x0, y0, s, dr) in frames:
        cL, cH = dr * (w / 2 - x0) / s, 100.0 - (h / 2 - y0) / s
        f = 2 if nm == "photo" else 3
        render(tag + nm, d, C(cL, cH), (w / s) * k, w * f, h * f)


main()
