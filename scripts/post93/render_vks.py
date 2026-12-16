"""Review renders of the VKS (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/render_vks.py -- ABSOLUTE_OUT_DIR [fd] [deployed] [fired] [nomag] [quick] [OPTIC]

Parts read back from the FBX and placed at their points as the engine does (offset, then rotateXYZ in degrees; mesh
data z is game -z). The scene is the gun's mirror (the game's frame is left-handed): flip every render left-right
before reading it against a photo (photo_edges.py does, `mirror`). Workbench views: both sides, 3/4 views, top,
bottom, front, rear, close-ups (`tg_*` trigger and guard, `st_*` butt, `mz_*` can's front, `rc_*` receiver, `hg_*`
handguard and bipod), and `vks_photo` = M1's own frame (references/vks/m1_assembled.png) for photo_edges.py /
openings.py / gap_scan.py.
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
    flags = ("fd", "deployed", "fired", "nomag", "quick", "can")
    fd, deployed, fired, nomag, quick, can = (f in argv for f in flags)
    optic = next((a for a in argv if a not in flags), None)
    pts = json.load(open(os.path.join(HERE, "vks_points.json")))
    g, ex = pts["VKS"], pts["_extras"]
    k = ex["k"]
    L0, H0 = ex["photo_origin_mm"]
    fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_VKS.fbx")
    tex = os.path.join(TEX, "VKS.png")
    allp = [load(fbx, tex, "VKS_BODY" + ("_FD" if fd or optic else "")), load(fbx, tex, "VKS_BOLT"),
            load(fbx, tex, "VKS_BIPOD_DEPLOYED" if deployed else "VKS_BIPOD_FOLDED")]
    place(allp[0])
    place(allp[1], g["bolt_fired"] if fired else None)
    place(allp[2])
    if not nomag:
        mag = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_VKS_magazines.fbx"), tex,
                   "127x55Magazine5_VKS")
        place(mag, g["magazine"])
        allp.append(mag)
    if can:                              # the can comes off since 2026-12-16 (VKS_SUPPRESSOR at `canon`)
        o = load(fbx, tex, "VKS_SUPPRESSOR")
        place(o, g["canon"])
        allp.append(o)
    if optic:
        o = load(GOM + "/models_X/weapons/parts/scopes.fbx", GOM + "/textures/weapons/parts/scopes/%s.png" % optic, optic)
        place(o, g["scope"])
        allp.append(o)
    show_only(allp)

    def C(L, H):
        return Vector((0.0, (L0 - L) * k, (H - H0) * k))

    state = ("_fd" if fd else "") + ("_deployed" if deployed else "") + ("_fired" if fired else "") + \
            ("_nomag" if nomag else "") + ("_can" if can else "") + ("_" + optic if optic else "")
    tag = "vks" + state + "_"
    centre = C(85.0, 75.0)
    length = 1180.0 * k
    views = (("left", (-1, 0, 0)), ("right", (1, 0, 0)), ("q_left", (-0.62, -0.5, -0.45)),
             ("q_right", (0.7, -0.45, -0.5)), ("q_front", (0.55, 0.75, -0.35)),
             ("q_rear_left", (-0.6, 0.65, -0.45)), ("q_rear_right", (0.6, 0.65, -0.45)), ("top", (0, 0, -1)),
             ("bottom", (0, 0, 1)))
    for name, d in views[:2] if quick else views:
        render(tag + name, d, centre, length, 2000, 800)
    if not quick:
        for name, d in (("tg_left", (-1, 0, 0)), ("tg_right", (1, 0, 0)), ("tg_q_left", (-0.62, -0.5, 0.45)),
                        ("tg_under", (0.3, 0.2, 0.93))):
            render(tag + name, d, C(230.0, 45.0), 200.0 * k, 1000, 800)
        for name, d in (("st_left", (-1, 0, 0)), ("st_right", (1, 0, 0)), ("st_q_rear_left", (-0.6, 0.65, -0.45)),
                        ("st_top", (0, 0, -1))):
            render(tag + name, d, C(540.0, 75.0), 260.0 * k, 1100, 800)
        for name, d in (("mz_left", (-1, 0, 0)), ("mz_q_left", (-0.62, -0.5, -0.45)), ("mz_q_right", (0.7, -0.45, -0.5)),
                        ("mz_front", (0.25, -0.95, -0.2))):
            render(tag + name, d, C(-420.0, 100.0) if can else C(15.0, 95.0), (180.0 if can else 130.0) * k, 1000, 700)
        for name, d in (("rc_left", (-1, 0, 0)), ("rc_right", (1, 0, 0)), ("rc_q_right", (0.6, -0.3, -0.6)),
                        ("rc_q_left", (-0.6, -0.3, -0.6))):
            render(tag + name, d, C(300.0, 115.0), 300.0 * k, 1100, 700)
        for name, d in (("hg_left", (-1, 0, 0)), ("hg_q_left", (-0.62, -0.5, 0.45)), ("hg_under", (0.3, 0.2, 0.93))):
            render(tag + name, d, C(90.0, 80.0), 240.0 * k, 1100, 800)
        render(tag + "front", (0, -1, 0), C(200.0, 80.0), 260.0 * k, 900, 900)
        render(tag + "rear", (0, 1, 0), C(200.0, 80.0), 260.0 * k, 900, 900)
    # M1's own frame, 2 x its size: the RIGHT side, muzzle right (a photo of a gun's left side has its muzzle on
    # the left); the scene is the mirror, so photo_edges.py flips the render (`mirror`)
    w, h, x0, y0, s, dr = 1904, 600, 1105.0, 308.5, 1.569, -1
    cL, cH = dr * (w / 2 - x0) / s, 100.0 - (h / 2 - y0) / s
    render(tag + "photo", (1, 0, 0), C(cL, cH), (w / s) * k, w * 2, h * 2)


main()
