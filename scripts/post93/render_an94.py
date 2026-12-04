"""Review renders of the AN-94 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_an94.py -- OUT_DIR

Parts read back from the FBX and placed at their points as the engine does (offset, then rotateXYZ in degrees; mesh
data z is game -z), GoM's 545x39Magazine30 at 0.603 / 0.6457 on `magazine`. Workbench views: both sides, the 3/4
views, top, front, rear, the stock folded; `an94_crop_<part>` = side renders of exactly the (L, H) windows of
photo_grid.py's frame on references/an94/raw/c_002.jpg (the right side) for scripts/photo_overlay.py, and
`an94_photo` the whole photo's frame (scripts/openings.py).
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
MAG_SCALE = 0.603 / 0.6457

# (name, L_from, L_to, H_from, H_to, px per mm) in c_002's frame (muzzle x 1911, bore row 557, 2.012 px a mm)
CROPS = [("trig", 570, 650, 25, 90, 10.0), ("grip", 630, 720, -40, 70, 8.0), ("front", 0, 240, 50, 150, 6.0),
         ("mid", 240, 470, 40, 140, 5.0), ("recv", 430, 710, -100, 145, 4.0), ("rear", 690, 945, -10, 110, 4.0),
         ("muzzle", 0, 140, 80, 150, 10.0), ("sight", 560, 670, 100, 150, 10.0)]
PHOTO = (1920, 1238, 1911.0, 557.0, 2.012)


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
    pts = json.load(open(os.path.join(HERE, "an94_points.json")))
    gun = pts["AN94"]
    k = pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_AN94.fbx")
    tex = os.path.join(TEX, "AN94.png")
    body, bolt, stock = (load(fbx, tex, n) for n in ("AN94_BODY", "AN94_BOLT", "AN94_STOCK"))
    mag = load(os.path.join(GOM, "models_X/weapons/magazines/assault_rifles.fbx"),
               os.path.join(GOM, "textures/weapons/magazines/assault_rifles/545x39Magazine30.png"), "545x39Magazine30")
    place(body)
    place(bolt)
    place(stock, gun["stock"])
    place(mag, gun["magazine"], MAG_SCALE)
    allp = [body, bolt, stock, mag]
    show_only(allp)

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    centre = C(470.0, 40.0)
    length = 1000.0 * k
    for name, d, s, h in (("right", (1, 0, 0), 1.0, 700), ("left", (-1, 0, 0), 1.0, 700),
                          ("q_left", (-0.62, -0.5, -0.45), 1.15, 900), ("q_right", (0.7, -0.45, -0.5), 1.15, 900),
                          ("q_front", (0.55, 0.75, -0.35), 1.15, 900), ("q_rear_left", (-0.6, 0.65, -0.45), 1.15, 900),
                          ("top", (0, 0, -1), 1.0, 500)):
        render("an94_" + name, d, centre, length * s * (0.8 if "q" in name else 1.0), 2000, 1100 if "q" in name
               else int(h * 1.25))
    # close 3/4 views of the front end and the receiver (beside c_010 / c_015 / c_016 / c_001)
    render("an94_q_front_close", (-0.62, 0.35, -0.7), C(110.0, 95.0), 300.0 * k, 1600, 1100)
    render("an94_q_recv_close", (0.6, -0.55, -0.55), C(560.0, 60.0), 520.0 * k, 1600, 1100)
    render("an94_q_recv_close_l", (-0.6, -0.55, -0.55), C(560.0, 60.0), 520.0 * k, 1600, 1100)
    render("an94_q_hg_close", (-0.6, 0.45, -0.6), C(350.0, 95.0), 300.0 * k, 1600, 1100)
    # pass 11: the charging handle from the front right and above (beside c_001 / c_004), and the stock from the
    # rear right (the butt pad and the taper)
    render("an94_q_handle", (0.7, -0.45, -0.5), C(470.0, 110.0), 170.0 * k, 1600, 1100)
    render("an94_q_handle_c004", (0.45, -0.6, -0.66), C(470.0, 110.0), 170.0 * k, 1600, 1100)
    render("an94_q_stock", (0.55, 0.6, -0.45), C(830.0, 50.0), 300.0 * k, 1600, 1100)
    render("an94_front", (0, -1, 0), C(470.0, 40.0), 300.0 * k, 900, 900)
    render("an94_rear", (0, 1, 0), C(470.0, 40.0), 300.0 * k, 900, 900)
    place(stock, gun["stock_folded"])
    render("an94_folded_right", (1, 0, 0), C(400.0, 40.0), 800.0 * k, 1600, 800)
    render("an94_folded_top", (0, 0, -1), C(400.0, 40.0), 800.0 * k, 1600, 600)
    place(stock, gun["stock"])
    # the photo-framed renders (the right side: camera looking +x)
    w, h, x0, y0, s = PHOTO
    cL, cH = (x0 - w / 2) / s, 100.0 - (h / 2 - y0) / s
    render("an94_photo", (1, 0, 0), C(cL, cH), (w / s) * k, w, h)
    # pass 8: Modern Firearms' studio right side (mf_001: 1024 x 318, muzzle x 1021, bore row 83.5, 1.0753 px a mm),
    # an independent check of the proportions read off c_002
    w, h, x0, y0, s = 1024, 318, 1021.0, 83.5, 1.0753
    render("an94_photo_mf", (1, 0, 0), C((x0 - w / 2) / s, 100.0 - (h / 2 - y0) / s), (w / s) * k, w * 2, h * 2)
    # pass 9: the left side framed as c_003 (1920 x 1239, muzzle x 26 on the left, bore row 587, 2.006 px a mm; taken
    # from above, so only its L positions are trusted) for the left-side parts
    w, h, x0, y0, s = 1920, 1239, 26.0, 587.0, 2.006
    render("an94_photo_left", (-1, 0, 0), C((w / 2 - x0) / s, 100.0 - (h / 2 - y0) / s), (w / s) * k, w, h)
    for name, la, lb, ha, hb, px in CROPS:
        render("an94_crop_" + name, (1, 0, 0), C((la + lb) / 2, (ha + hb) / 2), max(lb - la, hb - ha) * k,
               int(round((lb - la) * px)), int(round((hb - ha) * px)))
    # the optic mount (GoM's AK mount drawn as the gun's own) with GoM's optics on its seat, one at a time
    mount = load(fbx, tex, "AN94_MOUNT")
    place(mount, gun["rail_up"])
    mid = C(600.0, 120.0)
    show_only(allp + [mount])
    render("an94_mount_left", (-1, 0, 0), mid, 300.0 * k, 1400, 900)
    render("an94_mount_q", (-0.62, -0.5, -0.45), mid, 300.0 * k, 1400, 900)
    render("an94_mount_front", (0, -1, 0), mid, 200.0 * k, 900, 900)
    for o in ("PSO1_Scope", "Kobra_Sight", "LR4X_Scope", "TR06X_Scope", "LR10X_Scope", "LRX12X_Scope"):
        sc = load(os.path.join(GOM, "models_X/weapons/parts/scopes.fbx"),
                  os.path.join(GOM, "textures/weapons/parts/scopes", o + ".png"), o)
        place(sc, gun["scope"])
        show_only(allp + [mount, sc])
        render("an94_%s_left" % o, (-1, 0, 0), C(560.0, 60.0), 620.0 * k, 1400, 800)
        render("an94_%s_q" % o, (-0.62, -0.5, -0.45), C(560.0, 60.0), 700.0 * k, 1400, 900)


main()
