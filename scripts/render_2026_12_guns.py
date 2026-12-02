"""Review renders of the guns added on 2026-12-02 (Blender 5.2, headless): the Colt 635, the AC-556 and the M3.

    blender -b --factory-startup -P scripts/render_2026_12_guns.py -- OUT_DIR [colt635] [ac556] [m3]

Each gun read back from the FBX files, its parts placed at its points the way the engine does (offset, then
rotateXYZ in degrees; mesh data z is game -z), orthographic Workbench views: both sides, the front quarters, the top,
the front, with its magazines. Game space is the mirror image of what the game shows: flip renders left-right.
(The Makarov has its own render_makarov.py, from render_tt.py.)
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
GOM = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                           "3722134990/mods/GunsOfMarz/42.16/media"),
                        "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                        "42.16/media") if os.path.isdir(p)), None)
ARGS = sys.argv[sys.argv.index("--") + 1:]
OUT, WANT = ARGS[0], set(ARGS[1:]) or {"colt635", "ac556", "m3"}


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
    o.matrix_world = mat @ Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))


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
         ("q_right", (0.7, -0.45, -0.5), 1.15), ("q_front", (0.55, 0.75, -0.35), 1.15)]


def views(tag, objs, centre, length):
    show_only(objs)
    for name, d, s in VIEWS:
        render("%s_%s" % (tag, name), d, centre, length * s, 1600, 700 if "q" not in name else 900)


def colt635():
    pts = json.load(open(os.path.join(HERE, "colt635_points.json")))
    xm = os.path.join(GOM, "models_X/weapons/firearms/XM177.fbx")
    xtex = os.path.join(GOM, "textures/weapons/firearms/assault_rifles/XM177.png")
    body = load(os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_COLT635.fbx"), xtex, "COLT635_BODY")
    bolt = load(xm, xtex, "XM177_BOLT")
    stock = load(xm, xtex, "XM177_STOCK")
    handle = load(os.path.join(GOM, "models_X/weapons/firearms/AR15.fbx"),
                  os.path.join(GOM, "textures/weapons/firearms/assault_rifles/AR15.png"), "AR15_CHARGING_HANDLE")
    mags = {}
    for r in (32, 20, 50, 100):
        n = "9x19Magazine%d_UZI" % r
        mags[r] = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_UZI_magazines.fbx"),
                       os.path.join(TEX, n + ".png"), n)
    base = [body, bolt, stock] + ([handle] if handle else [])
    for o in base:
        place(o)
    place(stock, pts.get("stock"))
    centre = Vector((0.0, 0.11, -0.01))
    for r, m in mags.items():
        place(m, pts["magazine"])
        views("colt635_%d" % r, base + [m], centre, 0.62)
    place(stock, pts.get("stock_folded"))
    show_only(base + [mags[32]])
    render("colt635_folded_left", (-1, 0, 0), centre, 0.62, 1600, 700)
    # the right side at 6000 px a game unit (3.618 px a mm) for the photo registration (scripts/photo_fit.py):
    # the body alone, and with the 32 and GoM's stock
    show_only([body])
    render("colt635_fit_body", (1, 0, 0), centre, 0.62, 3720, 1800)
    show_only(base + [mags[32]])
    render("colt635_fit_all", (1, 0, 0), centre, 0.62, 3720, 1800)
    show_only(base)
    render("colt635_nomag_under", (0.25, -0.2, 0.95), centre, 0.62, 1600, 700)
    render("colt635_well_close", (0.3, 0.2, 0.93), Vector((0.0, 0.1, 0.0)), 0.12, 800, 800)


def ac556():
    pts = json.load(open(os.path.join(HERE, "ac556_points.json")))
    mtex = os.path.join(GOM, "textures/weapons/firearms/semi_rifles/MINI_14.png")
    body = load(os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_AC556.fbx"), mtex, "AC556_BODY")
    bolt = load(os.path.join(GOM, "models_X/weapons/firearms/MINI_14.fbx"), mtex, "MINI_14_BOLT")
    mags = {"30": load(os.path.join(GOM, "models_X/weapons/magazines/semi_rifles.fbx"),
                       os.path.join(GOM, "textures/weapons/magazines/semi_rifles/223Magazine30_Mini14.png"),
                       "223Magazine30_Mini14"),
            "cmag": load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_MINI14_drum.fbx"),
                         os.path.join(TEX, "223Magazine100_Mini14.png"), "223Magazine100_Mini14")}
    for o in (body, bolt):
        place(o)
    centre = Vector((0.0, 0.14, -0.01))
    for n, m in mags.items():
        place(m, pts["magazine"])
        views("ac556_" + n, [body, bolt, m], centre, 0.72)
    # the right side at 6000 px a game unit (3.618 px a mm) for the photo registration (scripts/photo_fit.py)
    show_only([body, bolt])
    render("ac556_fit_body", (1, 0, 0), centre, 0.72, 4320, 1500)
    show_only([body, bolt, mags["30"]])
    render("ac556_selector", (1, 0.1, -0.15), Vector((0.0, 0.08, 0.03)), 0.12, 900, 700)
    render("ac556_lug", (-1, 0, 0), Vector((0.0, 0.41, 0.02)), 0.1, 900, 600)
    # GoM's optional rails on the forend with a foregrip, a light and a laser (2026-12-02)
    parts = os.path.join(GOM, "models_X/weapons/parts")
    ptex = os.path.join(GOM, "textures/weapons/parts")
    extra = []
    for side in ("Down", "Left", "Right"):
        o = load(os.path.join(parts, "rails.fbx"), os.path.join(ptex, "rails/Picatinny_Rail.png"), "Picatinny_Rail_" + side)
        place(o, pts["rail_" + side.lower()])
        extra.append(o)
    for fbx, node, point in (("foregrips", "Stub_Foregrip", "foregrip"), ("pointers", "SR7_Light", "light_left"),
                             ("pointers", "LRX-7_Laser", "laser_right")):
        o = load(os.path.join(parts, fbx + ".fbx"), os.path.join(ptex, "%s/%s.png" % (fbx, node)), node)
        if o:
            place(o, pts[point])
            extra.append(o)
    views("ac556_rails", [body, bolt, mags["30"]] + extra, centre, 0.72)
    render("ac556_rails_close_right", (1, 0, 0), Vector((0.0, 0.25, 0.015)), 0.2, 1200, 700)
    render("ac556_rails_close_left", (-1, 0, 0), Vector((0.0, 0.25, 0.015)), 0.2, 1200, 700)
    render("ac556_rails_under", (0.2, 0.1, 0.97), Vector((0.0, 0.25, 0.015)), 0.2, 1200, 700)
    show_only([body, bolt, mags["30"]] + extra[:3])
    render("ac556_bare_rails_right", (1, 0, 0), Vector((0.0, 0.25, 0.015)), 0.2, 1200, 700)
    render("ac556_bare_rails_left", (-1, 0, 0), Vector((0.0, 0.25, 0.015)), 0.2, 1200, 700)
    render("ac556_bare_rails_front", (0.0, -1.0, 0.0), Vector((0.0, 0.25, 0.02)), 0.08, 800, 800)


def m3():
    pts = json.load(open(os.path.join(HERE, "m3_points.json")))
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_M3.fbx")
    body = load(fbx, os.path.join(TEX, "M3.png"), "M3_BODY")
    stock = load(fbx, os.path.join(TEX, "M3.png"), "M3_STOCK")
    mags = {r: load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTien_M3_magazines.fbx"),
                    os.path.join(TEX, "45Magazine%d_M3.png" % r), "45Magazine%d_M3" % r) for r in (30, 40)}
    place(body)
    place(stock, pts["stock"])
    k = pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    centre = Vector((0.0, (L0 - 380.0) * k, (40.0 - H0) * k))
    for r, m in mags.items():
        place(m, pts["magazine"])
        views("m3_%d" % r, [body, stock, m], centre, 820 * k)
    # the measuring photo's frame (Rock Island's right side, 6.318 px a mm, here at a third: 1600 x 658), and the
    # crops of scripts/photo_grid.py's reading sheets (tmp/review/m3a1/g_*.png), for the part-by-part check
    show_only([body, stock, mags[30]])
    ph = pts["_extras"]["photo"]
    s_px, bore = ph["px_per_mm"], pts["_extras"]["bore_mm"]

    def crop(name, la, lb, ha, hb, px_mm):
        cl, ch = (la + lb) / 2.0, (ha + hb) / 2.0
        w, h = int(round((lb - la) * px_mm)), int(round((hb - ha) * px_mm))
        render(name, (1, 0, 0), Vector((0.0, (L0 - cl) * k, (ch - H0) * k)), (lb - la) * k, w, h)

    la, lb = (ph["x0"] - 4800.0) / s_px, ph["x0"] / s_px
    hb, ha = bore + ph["y0"] / s_px, bore + (ph["y0"] - 1974.0) / s_px
    crop("m3_photo_right", la, lb, ha, hb, s_px / 3.0)
    for name, a in (("grip", (330, 520, -55, 135, 6.0)), ("mid", (170, 420, 30, 135, 6.0)),
                    ("stock", (500, 765, -30, 135, 5.0)), ("front", (-5, 220, 60, 140, 6.0))):
        crop("m3_crop_" + name, *a)
    render("m3_rear_q", (0.55, -0.75, -0.3), Vector((0.0, (L0 - 600.0) * k, (40.0 - H0) * k)), 420 * k, 1400, 1000)
    render("m3_top", (0, 0, -1), centre, 820 * k, 1600, 500)
    render("m3_under_q", (0.5, 0.3, 0.8), Vector((0.0, (L0 - 420.0) * k, (40.0 - H0) * k)), 300 * k, 1200, 900)
    place(stock, pts["stock_folded"])
    render("m3_folded_left", (-1, 0, 0), centre, 820 * k, 1600, 700)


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
    if "colt635" in WANT:
        colt635()
    if "ac556" in WANT:
        ac556()
    if "m3" in WANT:
        m3()


main()
