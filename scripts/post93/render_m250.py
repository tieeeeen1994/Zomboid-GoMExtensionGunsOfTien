"""Review renders of the M250 / M250A1 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_m250.py -- ABSOLUTE_OUT_DIR [M250|M250A1] [open] [folded]
        [out|in] [fired] [belt9|belt5|belt2|belt1|belt0] [box50|nobox] [sides]

Parts read back from the FBX and placed at their points as the engine does (offset, then rotateXYZ in degrees; mesh
data z is game -z). Defaults: cover shut, bipod down, the stock where the gun's photo has it, the 100-round pouch,
nine belt rounds. Workbench views: both sides, 3/4 views, top, bottom, front, rear, close-ups (`tg_*` trigger and
guard, `st_*` stock, `mz_*` muzzle, `rc_*` receiver and cover), `<gun>_photo` the measuring photo's own frame
(scripts/post93/photo_edges.py key m250 / m250a1, scripts/openings.py, scripts/gap_scan.py). `sides`: only the two
side views and the photo frame (the states' gap scans).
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
ARGS = sys.argv[sys.argv.index("--") + 1:]
OUT = ARGS[0]


def load(path, texture, keep):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    img = bpy.data.images.load(texture, check_existing=True)
    m = bpy.data.materials.get(os.path.basename(texture)) or bpy.data.materials.new(os.path.basename(texture))
    if not m.node_tree or "tex" not in m.node_tree.nodes:
        m.use_nodes = True
        t = m.node_tree.nodes.new("ShaderNodeTexImage")
        t.name = "tex"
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
    assert found, keep
    return found


def place(o, point=None, extra=(0.0, 0.0, 0.0)):
    mat = Matrix.Identity(4)
    if point:
        rx, ry, rz = [math.radians(a) for a in point.get("rotate", [0, 0, 0])]
        mat = (Matrix.Translation(Vector(point["offset"]) + Vector(extra)) @ Matrix.Rotation(rx, 4, 'X')
               @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z'))
    o.matrix_world = mat @ Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))


def show_only(objs):
    for o in bpy.data.objects:
        if o.type == 'MESH':
            o.hide_render = o not in objs


def render(name, direction, centre, scale, w, h):
    cam = bpy.data.objects["cam"]
    d = Vector(direction).normalized()
    cam.location = Vector(centre) - d * 3.0
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if abs(d.z) > 0.99:
        cam.rotation_euler = (0.0 if d.z < 0 else math.pi, 0.0, math.radians(-90.0))
    cam.data.ortho_scale = scale
    cam.data.clip_end = 10.0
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
    flags = ARGS[1:]
    name = "M250A1" if "M250A1" in flags else "M250"
    pts = json.load(open(os.path.join(HERE, "m250_points.json")))
    gun, ex = pts[name], pts["_extras"]
    k = ex["k"]
    L0, H0 = ex["photo_origin_mm"]
    g = ex["guns"][name]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % name)
    tex = os.path.join(TEX, name + ".png")
    part = lambda n: load(fbx, tex, name + "_" + n)
    sights = next((f.upper() for f in flags if f in ("rd", "fd")), "")      # iron sights: up, or _RD / _FD
    body, bolt, cover, stock = part("BODY" + ("_" + sights if sights else "")), part("BOLT"), part("COVER"), part("STOCK")
    bipod = part("BIPOD_FOLDED" if "folded" in flags else "BIPOD_DEPLOYED")
    place(body)
    place(bolt, gun["bolt_fired"] if "fired" in flags else None)
    place(cover, gun["cover_open" if "open" in flags else "cover"])
    place(bipod)
    so = gun["stock"] if "out" in flags else gun["stock_folded"] if "in" in flags else \
        {"offset": [gun["stock_folded"]["offset"][0], gun["stock_folded"]["offset"][1] - g["stock_photo"] * k,
                    gun["stock_folded"]["offset"][2]]}
    place(stock, so)
    allp = [body, bolt, cover, stock, bipod]
    optic = next((f for f in flags if f.endswith("_Sight") or f.endswith("_Scope")), None)
    if optic:
        gom = "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media"
        o = load(gom + "/models_X/weapons/parts/scopes.fbx", gom + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, gun["scope"])
        allp.append(o)
    bfbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_M250_box.fbx")
    btex = os.path.join(TEX, "68x51Box_M250.png")
    if "nobox" not in flags:
        box = load(bfbx, btex, "68x51Box50_M250" if "box50" in flags else "68x51Box100_M250")
        place(box, gun["box"])
        allp.append(box)
        n = next((int(f[4:]) for f in flags if f.startswith("belt")), 9)
        for i in range(1, n + 1):
            r = load(bfbx, btex, "68x51_M250_%d" % i)
            place(r)
            allp.append(r)
    show_only(allp)

    def C(L, H, x=0.0):
        return Vector((x * k, (L0 - L) * k, (H - H0) * k))

    state = "_".join([name.lower()] + [f for f in flags if f not in (name, "sides")])
    tag = state + "_"
    centre = C(270.0, 30.0)                                 # 2 px a mm (gap_scan.py): L -325..865
    length = 1190.0 * k
    sides = (("right", (1, 0, 0)), ("left", (-1, 0, 0)))
    for nm, d in sides:
        render(tag + nm, d, centre, length, 2380, 1100)
    ph = ex["photos"][name]
    (w, h), x0, y0, s = ph["size"], ph["x0"], ph["y0"], ph["s"]
    cL, cH = (x0 - w / 2) / s, 100.0 - (h / 2 - y0) / s
    render(tag + "photo", (1, 0, 0), C(cL, cH), (w / s) * k, w, h)
    if "sides" in flags:
        return
    for nm, d in (("q_left", (-0.62, -0.5, -0.45)), ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)),
                  ("q_front_left", (-0.55, 0.75, -0.35)), ("q_rear_left", (-0.6, 0.65, -0.45)),
                  ("q_rear_right", (0.6, 0.65, -0.45)), ("top", (0, 0, -1)), ("bottom", (0, 0, 1))):
        render(tag + nm, d, centre, length, 2380, 1100)
    for nm, d in (("tg_right", (1, 0, 0)), ("tg_left", (-1, 0, 0)), ("tg_q_right", (0.7, 0.45, 0.5))):
        render(tag + nm, d, C(470.0, 0.0), 190.0 * k, 1000, 800)            # trigger, guard and grip
    for nm, d in (("st_right", (1, 0, 0)), ("st_q_rear_left", (-0.6, 0.65, -0.45)),
                  ("st_q_front_right", (0.6, -0.6, -0.5))):
        render(tag + nm, d, C(690.0, 80.0), 340.0 * k, 1100, 800)           # the stock
    for nm, d in (("mz_right", (1, 0, 0)), ("mz_q_left", (-0.62, -0.5, -0.45)), ("mz_q_right", (0.7, -0.45, -0.5))):
        render(tag + nm, d, C(-90.0, 85.0), 320.0 * k, 1100, 700)           # muzzle, gas block, bipod head
    for nm, d in (("rc_right", (1, 0, 0)), ("rc_left", (-1, 0, 0)), ("rc_q_right", (0.6, -0.3, -0.6)),
                  ("rc_q_left", (-0.6, -0.3, -0.6)), ("rc_top", (0, 0, -1))):
        render(tag + nm, d, C(300.0, 95.0), 420.0 * k, 1400, 800)           # receiver, cover, forearm
    render(tag + "front", (0, -1, 0), C(300.0, 30.0), 380.0 * k, 900, 900)
    render(tag + "rear", (0, 1, 0), C(300.0, 30.0), 380.0 * k, 900, 900)


main()
