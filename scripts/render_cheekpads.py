"""Review renders of the Leather Cheek Pads on their guns (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/render_cheekpads.py -- OUT_DIR [GUN ...]

Reads GoM's gun (body and bolt) and what build_cheekpads.py wrote, both at the gun's origin (the pad is drawn there,
see build_cheekpads.py), and renders Workbench views per gun: the cheek (left) side and the right side at 12 px a
real mm for gap_scan.py, 3/4 views from above, behind and below, the stock from the top and from behind. Game space
is Blender world space (data z flipped back), the mirror image of what the game shows, so every render is flipped
left-right before it is saved (render_tt.py's note): the pictures show the gun as the game does.
"""

import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
GOM = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                           "3722134990/mods/GunsOfMarz/42.16/media"),
                        "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                        "42.16/media") if os.path.isdir(p)), None)
ARGS = sys.argv[sys.argv.index("--") + 1:]
OUT, ONLY = ARGS[0], ARGS[1:]
GUNS = json.load(open(os.path.join(HERE, "cheekpad_bounds.json")))     # build_cheekpads.py: mesh, texture, mm, centre
GUNS.update(json.load(open(os.path.join(HERE, "nylon_rests.json"))))    # build_nylon_rest.py
GUNS.update({"UNIVERSAL_" + g: d for g, d in json.load(open(os.path.join(HERE, "universal_pads.json"))).items()})
GUNS.update({"HOLDER_" + g: d for g, d in json.load(open(os.path.join(HERE, "round_holders.json"))).items()})
GUNS.update({"BUTT_" + g: d for g, d in json.load(open(os.path.join(HERE, "butt_pads.json"))).items()})
PX_MM = 12.0


def load(path, texture, keep=None):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    img = bpy.data.images.load(texture, check_existing=True)
    m = bpy.data.materials.new(os.path.basename(texture))
    nt = m.node_tree
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = img
    t.interpolation = 'Closest'
    nt.links.new(t.outputs[0], nt.nodes["Principled BSDF"].inputs[0])
    objs = []
    for o in set(bpy.data.objects) - before:
        if keep and o.name.lower() not in {k.lower() for k in keep}:
            bpy.data.objects.remove(o)
            continue
        o.data.materials.clear()
        o.data.materials.append(m)
        o.matrix_world = Matrix.Diagonal((1.0, 1.0, -1.0, 1.0))
        objs.append(o)
    return objs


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
    path = os.path.join(OUT, name + ".png")
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(path)                 # mirror to the game's handedness
    px = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, ::-1]
    im.pixels.foreach_set(px.ravel())
    im.save()
    bpy.data.images.remove(im)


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
    for gun, info in GUNS.items():
        if ONLY and gun not in ONLY:
            continue
        mm = info["mm"]
        # only this gun's nodes: GunsOfTien_RPK.fbx holds the RPK and the RPK-74 in one place, and until 2026-12-12
        # both were drawn, the RPK-74 body z-fighting through the RPK's wood in a camo of grey (the user asked)
        base = info["node"][:-4]
        g = load(info["fbx"], info["tex"], keep={base + s for s in ("BODY", "BOLT", "BIPOD_FOLDED")})
        mesh, tex = next((f for k, f in (("NYLON", ("NylonRests", "NYLONREST")),
                                               ("UNIVERSAL", ("UniversalPads", "UNIVERSALPAD")), ("HOLDER", ("RoundHolders", "ROUNDHOLDERS")),
                                               ("BUTTPAD", ("ButtPads", "BUTTPADS")))
                          if k in info["pad_node"]), ("CheekPads", "CHEEKPADS" if "_LEATHER_" in info["pad_node"] else "HARDPADS"))
        pad = load(os.path.join(MEDIA, f"models_X/weapons/parts/GunsOfTien_{mesh}.fbx"),
                   os.path.join(MEDIA, f"textures/weapons/GunsOfTien/{tex}.png"),
                   keep={info["pad_node"]})
        c = Vector(info["centre"])
        lo, hi = info["gun_bounds"]
        if info.get("upside"):                       # a model drawn upside down (the P90 TR): shown the right way up
            for o in g + pad:
                o.matrix_world = Matrix.Rotation(math.pi, 4, 'Y') @ o.matrix_world
            c = Vector((-c.x, c.y, -c.z))
            lo, hi = [-hi[0], lo[1], -hi[2]], [-lo[0], hi[1], -lo[2]]
        w_mm, h_mm = 260, 130
        cheek, right = (-1, 0, 0), (1, 0, 0)       # (-1, 0, 0): the camera at +x, on the cheek side
        show_only(g + pad)
        render(f"{gun}_cheek", cheek, c, w_mm * mm, int(w_mm * PX_MM), int(h_mm * PX_MM))
        render(f"{gun}_right", right, c, w_mm * mm, int(w_mm * PX_MM), int(h_mm * PX_MM))
        render(f"{gun}_q_cheek_above", (-0.6, 0.45, -0.55), c, 230 * mm, 1500, 1000)
        render(f"{gun}_q_cheek_behind", (-0.55, 0.65, -0.3), c, 230 * mm, 1500, 1000)
        render(f"{gun}_q_cheek_below", (-0.6, 0.35, 0.6), c, 230 * mm, 1500, 1000)
        render(f"{gun}_bottom", (0, 0, 1), c, 260 * mm, 1500, 700)
        render(f"{gun}_q_right_above", (0.6, 0.45, -0.55), c, 230 * mm, 1500, 1000)
        render(f"{gun}_top", (0, 0, -1), c, 260 * mm, 1500, 700)
        render(f"{gun}_back", (0, 1, 0), c, 130 * mm, 800, 900)
        render(f"{gun}_whole_cheek", cheek, Vector((0.0, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2)),
               max(hi[1] - lo[1], 4 * (hi[2] - lo[2])) * 1.06, 2000, 500)     # a short, tall gun (P90) fits too
        show_only(g)
        render(f"{gun}_bare_cheek", cheek, c, w_mm * mm, int(w_mm * PX_MM), int(h_mm * PX_MM))
        for o in g + pad:
            bpy.data.objects.remove(o)


main()
