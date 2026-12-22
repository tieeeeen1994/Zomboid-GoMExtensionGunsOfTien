"""Review renders of the ASh-12 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_ash12.py -- OUT_DIR [mag10|mag20] [can|long|brake|none]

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

# (name, L_from, L_to, H_from, H_to, px per mm) in K1's frame (references/ash12/search/шак_12_армия_2018/12.png:
# the handguard's front face x 1578, bore row 325, 2.305 px a mm, muzzle on the right)
CROPS = [("front", -5, 200, 40, 200, 5.0), ("mid", 190, 400, -40, 200, 5.0), ("mag", 370, 520, -70, 140, 5.0),
         ("butt", 520, 680, -10, 140, 5.0), ("handle", 180, 370, 120, 200, 6.0)]
PHOTO = (2000, 996, 1578.0, 325.0, 2.305)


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
    argv = sys.argv[sys.argv.index("--") + 1:]
    magname = argv[1] if len(argv) > 1 else "mag10"
    muzzle = argv[2] if len(argv) > 2 else "can"
    optic = argv[3] if len(argv) > 3 else None          # a GoM optic (parts/scopes): the scoped body ASH12_BODY_SC
    pts = json.load(open(os.path.join(HERE, "ash12_points.json")))
    gun = pts["ASH12_SC" if optic else "ASH12"]
    k = pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_ASH12.fbx")
    mags = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_ASH12_magazines.fbx")
    parts = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_ASH12_parts.fbx")
    tex, ptex = os.path.join(TEX, "ASH12.png"), os.path.join(TEX, "ASH12_parts.png")
    if optic:
        body = load(fbx, os.path.join(TEX, "ASH12_SC.png"), "ASH12_BODY_SC")
    else:
        body = load(fbx, tex, "ASH12_BODY")
    bolt = load(fbx, tex, "ASH12_BOLT")
    mag = load(mags, os.path.join(TEX, "ASH12_magazines.png"), "127x55Magazine%s_ASH12" % magname[3:])
    place(body)
    place(bolt)
    place(mag, gun["magazine"])
    allp = [body, bolt, mag]
    names = {"can": "ASH12_Suppressor", "long": "ASH12_Suppressor_Long", "brake": "ASH12_Muzzle_Brake"}
    if muzzle in names:
        m = load(parts, ptex, names[muzzle])
        place(m, gun["canon"])
        allp.append(m)
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, gun["scope"])
        allp.append(o)
    show_only(allp)

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    centre = C(300.0, 60.0)
    length = 900.0 * k
    tag = "ash12_%s_%s_" % (magname, muzzle)
    for name, d, s in (("right", (1, 0, 0), 1.0), ("left", (-1, 0, 0), 1.0), ("q_left", (-0.62, -0.5, -0.45), 1.0),
                       ("q_right", (0.7, -0.45, -0.5), 1.0), ("q_front", (0.55, 0.75, -0.35), 1.0),
                       ("q_rear_left", (-0.6, 0.65, -0.45), 1.0), ("top", (0, 0, -1), 1.0)):
        render(tag + name, d, centre, length * s, 1800, 1000)
    for name, d in (("mz_right", (1, 0, 0)), ("mz_left", (-1, 0, 0)), ("mz_q_left", (-0.62, -0.5, -0.45)),
                    ("mz_q_right", (0.7, -0.45, -0.5)), ("mz_q_under", (-0.5, -0.5, 0.7))):
        render(tag + name, d, C(-60.0, 100.0), 260.0 * k, 900, 700)        # the muzzle end close up
    for name, d in (("tg_right", (1, 0, 0)), ("tg_left", (-1, 0, 0)), ("tg_q_left", (-0.62, -0.5, 0.45)),
                    ("tg_q_right", (0.7, 0.45, 0.5)), ("tg_under", (0.3, 0.2, 0.93))):
        render(tag + name, d, C(222.0, 58.0), 110.0 * k, 800, 700)         # the trigger and guard close up
    if muzzle in names:                     # the part alone from the side, 2 px a mm, for the parts photo (P1L)
        show_only([m])
        render(tag + "part_alone", (1, 0, 0), C(-150.0, 100.0), 650.0 * k, 1300, 240)
        show_only(allp)
    render(tag + "front", (0, -1, 0), C(300.0, 80.0), 300.0 * k, 900, 900)
    render(tag + "rear", (0, 1, 0), C(300.0, 80.0), 300.0 * k, 900, 900)
    w, h, x0, y0, s = PHOTO
    cL, cH = (x0 - w / 2) / s, 100.0 - (h / 2 - y0) / s
    render(tag + "photo", (1, 0, 0), C(cL, cH), (w / s) * k, w, h)
    for name, la, lb, ha, hb, px in CROPS:
        render(tag + "crop_" + name, (1, 0, 0), C((la + lb) / 2, (ha + hb) / 2), max(lb - la, hb - ha) * k,
               int(round((lb - la) * px)), int(round((hb - ha) * px)))


main()
