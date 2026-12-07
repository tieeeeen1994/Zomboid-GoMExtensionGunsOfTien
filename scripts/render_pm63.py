"""Review renders of the PM-63 RAK (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/render_pm63.py -- OUT_DIR

The gun read back from its FBX files, parts placed at their points the way the engine does, then turned upright
again (the model is exported upside down, held like a pistol). Orthographic Workbench views with the stock in and
the foregrip up (`pm63_in_*`), and with both out (`pm63_out_*`), and `pm63_photo_left`: the measuring photo's own
frame (2560 x 1920, 7.096 px a mm) for scripts/pm63_review.py. Game space is the mirror image of what the game
shows: flip renders left-right. (From render_sa26.py.)
"""

import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
OUT = os.path.abspath(sys.argv[sys.argv.index("--") + 1])      # Blender on Windows resolves a relative path at the drive root
UPRIGHT = Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0))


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


def place(o, point=None):
    mat = Matrix.Identity(4)
    if point:
        rx, ry, rz = [math.radians(a) for a in point.get("rotate", [0, 0, 0])]
        mat = (Matrix.Translation(Vector(point["offset"])) @ Matrix.Rotation(rx, 4, 'X')
               @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z'))
    o.matrix_world = UPRIGHT @ mat @ Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))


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


VIEWS = [("left", (-1, 0, 0), 1.0), ("right", (1, 0, 0), 1.0), ("q_left", (-0.62, -0.5, -0.45), 1.15),
         ("q_right", (0.7, -0.45, -0.5), 1.15), ("q_front", (0.55, 0.75, -0.35), 1.15),
         ("q_rear", (-0.5, 0.8, -0.3), 1.15), ("top", (0, 0, -1), 1.0), ("bottom", (0, 0, 1), 1.0)]


def main():
    os.makedirs(OUT, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'STUDIO'
    sc.display.shading.color_type = 'TEXTURE'
    sc.display.shading.show_cavity = False
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'Standard'
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = 'ORTHO'
    cam.data.clip_end = 10.0
    sc.collection.objects.link(cam)
    sc.camera = cam
    pts = json.load(open(os.path.join(HERE, "pm63_points.json")))
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_PM63.fbx")
    tex = os.path.join(TEX, "PM63.png")
    names = ("PM63_BODY", "PM63_SLIDE", "PM63_STOCK_FOLDED", "PM63_STOCK_DEPLOYED", "PM63_FOREGRIP_FOLDED",
             "PM63_FOREGRIP_DEPLOYED")
    body, slide, s_in, s_out, f_up, f_down = [load(fbx, tex, n) for n in names]
    mfbx = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_PM63_magazines.fbx")
    mtex = os.path.join(TEX, "9x18Magazine15_PM63.png")
    m15, m25 = load(mfbx, mtex, "9x18Magazine15_PM63"), load(mfbx, mtex, "9x18Magazine25_PM63")
    for o in (body, slide, s_in, s_out, f_up, f_down):
        place(o)
    for m in (m15, m25):
        place(m, pts["magazine"])
    k = pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    bore = pts["_extras"]["bore_mm"]

    def at(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))
    show_only([body, slide, s_in, f_up, m15])
    for name, d, s in VIEWS:
        render("pm63_in_" + name, d, at(167.0, 68.0), 380 * k * s, 1600, 900)
    show_only([body, slide, s_out, f_down, m25])
    for name, d, s in VIEWS:
        render("pm63_out_" + name, d, at(292.0, 55.0), 640 * k * s, 1600, 760 if name in ("left", "right", "top", "bottom") else 1000)
    show_only([body, slide, s_in, f_up, m15])
    render("pm63_front", (0, -1, 0), at(0.0, 68.0), 220 * k, 900, 900)
    render("pm63_rear", (0, 1, 0), at(0.0, 68.0), 220 * k, 900, 900)
    # the measuring photo's frame: left side, the spoon's tip at x 122, the bore at y 728
    ph = pts["_extras"]["photo"]
    s_px = ph["px_per_mm"]
    render("pm63_photo_left", (-1, 0, 0), at((1280.0 - ph["x0"]) / s_px, bore - (960.0 - ph["y0"]) / s_px),
           2560 / s_px * k, 2560, 1920)
    # the other level photos' frames, the gun set as each shows it
    for key, (name, w, h, x0, y0, s_px, flip, out, down, rounds, back) in pts["_extras"]["photos"].items():
        place(slide, pts["bolt_fired"] if back else None)
        show_only([body, slide, s_out if out else s_in, f_down if down else f_up, m25 if rounds == 25 else m15])
        render("pm63_photo_" + key, (1 if flip else -1, 0, 0),
               at((x0 - w / 2) / s_px if flip else (w / 2 - x0) / s_px, bore - (h / 2 - y0) / s_px), w / s_px * k, w, h)

main()
