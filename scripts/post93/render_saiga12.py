"""Review renders of the Saiga-12K (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_saiga12.py -- ABSOLUTE_OUT_DIR [out|folded] [fired] [mag8|drum] [mount] [OPTIC]
                                                                        [quick]

Parts read back from the FBX and placed at their points as the engine does (offset, then rotateXYZ in degrees; mesh
data z is game -z), the five round magazine (or the eight with `mag8`, the drum with `drum`) on `magazine`. The stock: `out` (the default,
where the measuring photo has it) or `folded`. Workbench views: both sides, 3/4 views, top, bottom, front, rear,
close-ups (`tg_*` trigger and guard, `st_*` stock, `mz_*` muzzle and handguard, `rc_*` receiver), `saiga12_photo`
the measuring photo's own frame (scripts/post93/saiga12_edges.py, scripts/openings.py, scripts/gap_scan.py) and
`saiga12_crop_<part>` its (L, H) windows for scripts/photo_overlay.py (--flip --mirror: the scene is the gun's
mirror). `quick`: the photo frame, the sides and two 3/4 views only. `mount`: the side mount on its
rail; OPTIC: one of GoM's optics on it (Kobra_Sight, PSO1_Scope ...).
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

# (name, L_from, L_to, H_from, H_to, px per mm) in R1's frame
CROPS = [("nose", -10, 210, 60, 150, 5.0), ("handguard", 180, 420, 55, 150, 5.0), ("receiver", 380, 680, 40, 150, 5.0),
         ("magazine", 380, 520, -85, 80, 5.0), ("grip", 500, 680, -50, 70, 6.5), ("guard", 510, 610, 20, 72, 14.0),
         ("stock", 640, 915, -15, 145, 5.0)]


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
    argv = sys.argv[sys.argv.index("--") + 2:]
    state = "folded" if "folded" in argv else "out"
    fired, quick = "fired" in argv, "quick" in argv
    mag_name = ("12GMagazine8_SAIGA12" if "mag8" in argv else "12GMagazine20_SAIGA12" if "drum" in argv
                else "12GMagazine5_SAIGA12")
    pts = json.load(open(os.path.join(HERE, "saiga12_points.json")))
    gun, ex = pts["SAIGA12"], pts["_extras"]
    k = ex["k"]
    L0, H0 = ex["photo_origin_mm"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_SAIGA12.fbx")
    tex = os.path.join(TEX, "SAIGA12.png")
    body, bolt, stock = (load(fbx, tex, n) for n in ("SAIGA12_BODY", "SAIGA12_BOLT", "SAIGA12_STOCK"))
    mag = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_SAIGA12_magazines.fbx"),
               os.path.join(TEX, "SAIGA12_drum.png" if "drum" in argv else "SAIGA12_parts.png"), mag_name)
    place(body)
    place(bolt, gun["bolt_fired"] if fired else None)
    place(stock, gun["stock_folded" if state == "folded" else "stock"])
    place(mag, gun["magazine"])
    allp = [body, bolt, stock, mag]
    words = ("out", "folded", "fired", "mag8", "drum", "quick", "mount")
    optic = next((a for a in argv if a not in words), None)
    if "mount" in argv or optic:
        m = load(fbx, tex, "SAIGA12_MOUNT")
        place(m, gun["rail_up"])
        allp.append(m)
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, gun["scope"])
        allp.append(o)
    show_only(allp)

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    centre = C(455.0, 40.0)
    length = 1000.0 * k
    plain = state == "out" and not fired and "mag8" not in argv and "drum" not in argv and len(allp) == 4
    tag = "saiga12_" + ("" if plain else state + ("_fired" if fired else "") + ("_mag8" if "mag8" in argv else "_drum" if "drum" in argv else "")
                        + ("_mount" if len(allp) > 4 else "") + ("_" + optic if optic else "") + "_")
    views = [("right", (1, 0, 0)), ("left", (-1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
             ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)),
             ("q_rear_left", (-0.6, 0.65, -0.45)), ("q_rear_right", (0.6, 0.65, -0.45)), ("top", (0, 0, -1)),
             ("bottom", (0, 0, 1))]
    for name, d in views[:4] if quick else views:
        render(tag + name, d, centre, length, 2000, 1000)
    ph = ex["photo"]
    (w, h), x0, y0, s = ph["size"], ph["x0"], ph["y0"], ph["s"]
    cL, cH = (x0 - w / 2) / s, 100.0 - (h / 2 - y0) / s
    render(tag + "photo", (1, 0, 0), C(cL, cH), (w / s) * k, w, h)
    if quick:
        return
    for name, d in (("tg_right", (1, 0, 0)), ("tg_left", (-1, 0, 0)), ("tg_q_left", (-0.62, -0.5, 0.45)),
                    ("tg_q_right", (0.7, 0.45, 0.5)), ("tg_under", (0.3, 0.2, 0.93))):
        render(tag + name, d, C(575.0, 30.0), 190.0 * k, 1000, 800)         # the trigger, guard and grip close up
    for name, d in (("st_right", (1, 0, 0)), ("st_left", (-1, 0, 0)), ("st_q_rear_left", (-0.6, 0.65, -0.45)),
                    ("st_q_front_right", (0.6, -0.6, -0.5)), ("st_top", (0, 0, -1)), ("st_rear", (0, 1, 0))):
        render(tag + name, d, C(790.0, 55.0), 300.0 * k, 1100, 800)         # the stock close up
    for name, d in (("mz_right", (1, 0, 0)), ("mz_q_left", (-0.62, -0.5, -0.45)), ("mz_q_right", (0.7, -0.45, -0.5)),
                    ("mz_top", (0, 0, -1))):
        render(tag + name, d, C(200.0, 100.0), 460.0 * k, 1300, 700)        # the muzzle and handguard close up
    for name, d in (("rc_right", (1, 0, 0)), ("rc_left", (-1, 0, 0)), ("rc_q_right", (0.6, -0.3, -0.6)),
                    ("rc_q_left", (-0.6, -0.3, -0.6))):
        render(tag + name, d, C(545.0, 100.0), 300.0 * k, 1200, 700)        # the receiver close up
    render(tag + "front", (0, -1, 0), C(455.0, 50.0), 260.0 * k, 900, 900)
    render(tag + "rear", (0, 1, 0), C(455.0, 50.0), 260.0 * k, 900, 900)
    if plain:
        for name, la, lb, ha, hb, px in CROPS:
            render("saiga12_crop_" + name, (1, 0, 0), C((la + lb) / 2, (ha + hb) / 2), max(lb - la, hb - ha) * k,
                   int(round((lb - la) * px)), int(round((hb - ha) * px)))


main()
