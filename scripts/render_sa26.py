"""Review renders of the Sa vz. 26 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/render_sa26.py -- OUT_DIR

The gun read back from its FBX files, parts placed at their points the way the engine does (offset, then rotateXYZ
in degrees; mesh data z is game -z), orthographic Workbench views: both sides, the quarters, the top, the front,
stock open and folded, and `sa26_photo_right`: the measuring photo's frame at half its size (1280 x 853, 1.654 px
a mm) for scripts/photo_overlay.py. Game space is the mirror image of what the game shows: flip renders left-right.
(From render_2026_12_guns.py.)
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


UPRIGHT = Matrix.Diagonal((-1.0, 1.0, -1.0, 1.0))      # the guns are exported upside down (held like a pistol)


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


VIEWS = [("left", (-1, 0, 0), 1.0), ("right", (1, 0, 0), 1.0), ("q_left", (-0.62, -0.5, -0.45), 1.1),
         ("q_right", (0.7, -0.45, -0.5), 1.1), ("q_front", (0.55, 0.75, -0.35), 1.1),
         ("q_rear", (-0.5, 0.8, -0.3), 1.1), ("top", (0, 0, -1), 1.0)]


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
    pts = json.load(open(os.path.join(HERE, "sa26_points.json")))
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_SA26.fbx")
    tex = os.path.join(TEX, "SA26.png")
    body, bolt = load(fbx, tex, "SA26_BODY"), load(fbx, tex, "SA26_BOLT")
    sd, sf = load(fbx, tex, "SA26_STOCK_DEPLOYED"), load(fbx, tex, "SA26_STOCK_FOLDED")
    mag = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_SA26_magazines.fbx"),
               os.path.join(TEX, "762x25Magazine32_SA26.png"), "762x25Magazine32_SA26")
    for o in (body, bolt, sd, sf):
        place(o)
    place(mag, pts["magazine"])
    k = pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    centre = Vector((0.0, (L0 - 330.0) * k, (40.0 - H0) * k))
    show_only([body, bolt, sd, mag])
    for name, d, s in VIEWS:
        render("sa26_open_" + name, d, centre, 720 * k * s, 1600, 760 if name in ("left", "right", "top") else 950)
    show_only([body, bolt, sf, mag])
    fc = Vector((0.0, (L0 - 225.0) * k, (40.0 - H0) * k))
    for name, d, s in VIEWS:
        render("sa26_folded_" + name, d, fc, 500 * k * s, 1600, 1000)
    render("sa26_front", (0, -1, 0), Vector((0.0, 0.0, (60.0 - H0) * k)), 260 * k, 900, 900)
    render("sa26_rear", (0, 1, 0), Vector((0.0, 0.0, (60.0 - H0) * k)), 260 * k, 900, 900)
    # the measuring photo's frame: 2560 x 1707 at 3.308 px a mm, the muzzle at x 2355, the bore at y 634.5; here
    # at half size, seen from the gun's right
    ph = pts["_extras"]["photo"]
    s_px, bore = ph["px_per_mm"], pts["_extras"]["bore_mm"]
    show_only([body, bolt, sd, mag])
    for tag, f in (("", 0.5), ("_full", 1.0)):
        w, h = int(2560 * f), int(1707 * f)
        cL = (ph["x0"] - 1280.0) / s_px                       # the photo's middle column, as L
        cH = bore + (ph["y0"] - 853.5) / s_px                 # the photo's middle row, as H
        render("sa26_photo_right" + tag, (1, 0, 0), Vector((0.0, (L0 - cL) * k, (cH - H0) * k)), 2560 / s_px * k, w, h)
    # the vz. 24: the same views, and the Prague museum photo's frame (left side, 1201 x 1200 at 1.704 px a mm, L 0
    # at x 22.8 with the builder's 3 mm shift, the bore at y 486)
    b24 = load(fbx.replace("SA26", "SA24"), os.path.join(TEX, "SA24.png"), "SA24_BODY")
    place(b24)
    show_only([b24, bolt, mag])
    c24 = Vector((0.0, (L0 - 345.0) * k, (40.0 - H0) * k))
    for name, d, s in VIEWS:
        render("sa24_" + name, d, c24, (740 if s == 1.0 else 880) * k * s, 1600, 760 if name in ("left", "right", "top") else 950)
    render("sa24_rear", (0, 1, 0), Vector((0.0, 0.0, (40.0 - H0) * k)), 300 * k, 900, 900)
    s24 = 1.704
    render("sa24_photo_left", (-1, 0, 0), Vector((0.0, (L0 - (600.5 - 22.8) / s24) * k, (bore - (600.0 - 486.0) / s24 - H0) * k)),
           1201 / s24 * k, 2402, 2400)


main()
