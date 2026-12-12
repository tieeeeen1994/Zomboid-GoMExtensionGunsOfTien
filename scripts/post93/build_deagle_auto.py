"""Desert Eagle Auto Prototype from Guns of Marz's own Desert Eagle (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_deagle_auto.py

User, 2026-12-13 ("Let's add an extra then. Dessert Eagle Auto Prototype."; then, with a photo of a black and gold
Mark XIX, "is it possible that this version already has a top and bottom rails?"; then "should be coated in copper").
Magnum Research and IMI only ever made the gun semi-automatic: the fire selector is invented, the rest is today's Mark
XIX on GoM's body and slide (data space: x negative the gun's left, y forward, z up; game z is -z, GoM's pistols
being turned over).

References (references/deagle/): the user's photo (left side, 1280 px: 3.845 px a mm by the 273 mm gun, its muzzle at
px 115; `Y` / `Z` below turn its pixels into game units, and its slide top and frame line land on GoM's), and from
search/ the bare barrels (rail and ports from above and in front: rail_barrel 04, 06), the L6 from both fronts
(black_gold 09, 14, 18) and from behind (17).
- the barrel 2 in longer than the photo's 6 (user, the same day: "increase the barrel by 2 inches only longer", the
  same shape, not the real 10 in gun's thin tube): the muzzle block's front, the front sight and the ports move
  forward by `LONGER`, the slide and frame stay;
- top rail: 8 slots cut across the barrel's flat top (photo px 245 to 536), carried on over the longer part;
- bottom rail: a Picatinny section (21.2 mm wide) with 10 slots under the frame, from the trigger guard to the
  frame's front (px 183 to 588), carried on under the longer barrel (user: "extend the bottom rails too, and move the
  foregrip nearer to the end");
- the Mark XIX's integral muzzle brake: 4 ports a side through the upper flats of the muzzle block;
- the L6's rubber grip wrapped round the front strap with its three finger swells;
- the selector on both sides of the frame behind the slide stop: a hub and a lever forward. A guess all of it.
Texture (make_deagle_auto_art.py): GoM's layout twice side by side, copper on the left half, dark on the right; a face
is moved to its half here. Dark: trigger, hammer, safeties, slide stop, sights, pins, selector.

Writes:
    media/models_X/weapons/firearms/GunsOfTienPost93_DEAGLEAUTO.fbx    DEAGLEAUTO_BODY, DEAGLEAUTO_SLIDE
    scripts/post93/deagle_auto_points.json                             GoM's DEAGLE points moved to the rails
"""

import json
import math
import os
import re
import sys

import bmesh
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media/models_X/weapons/firearms/"
                         "GunsOfTienPost93_DEAGLEAUTO.fbx")
POINTS = os.path.join(HERE, "deagle_auto_points.json")
GOM = next(p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                          "3722134990/mods/GunsOfMarz/42.16/media"),
                       "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                       "42.16/media") if os.path.isdir(p))
K = 0.000636                                     # game units per real mm (GoM's 6 in gun, muzzle_devices.py)
PX = 3.845                                       # the photo's pixels a mm
# patches of GoM's texture: the slide's steel, the grip's black; DARK faces go to the dark half
STEEL, BLACK = (0.812, 0.610), (0.610, 0.410)
BARREL_TOP = 0.0413                              # GoM's barrel: flat to x 0.0045
RAIL_BOTTOM = 0.0100                             # px 378


LONGER = 50.8 * K                                # 2 in


def Y(px):
    return 0.1573 - (px - 115) / PX * K


def Z(px):
    return 0.0441 - (px - 172) / PX * K


TOP_SLOTS = [Y(p) for p in (245, 287, 329, 370, 412, 453.5, 494.5, 536)]
TOP_SLOTS += [TOP_SLOTS[0] + (TOP_SLOTS[0] - TOP_SLOTS[1]) * i for i in range(1, 6)]
BOTTOM_SLOTS = [Y(p) for p in (219, 257.5, 296, 334.5, 372.5, 411, 449.5, 487, 525.5, 564)]
BOTTOM_SLOTS = [BOTTOM_SLOTS[0] + (BOTTOM_SLOTS[0] - BOTTOM_SLOTS[1]) * i for i in range(5, 0, -1)] + BOTTOM_SLOTS
FRAME_FRONT, RAIL_FRONT, RAIL_REAR = Y(183), Y(183) + LONGER, Y(588)
PORTS = [y + LONGER for y in (0.1437, 0.1468, 0.1499, 0.1530)]     # GoM's muzzle block runs 0.1405 to 0.1573
AXIS, FRAME_X = (0.0062, 0.0118), 0.0086         # the selector's y, z on the frame's strip under the slide
# the grip's front edge down the photo (px x, y), and how far it falls back towards the sides
SWELLS = [(800, 512), (798, 532), (792, 550), (786, 562), (790, 574), (804, 588), (813, 608), (811, 624), (802, 640),
          (806, 650), (822, 664), (831, 682), (827, 697), (822, 712), (826, 724)]
ROUND = [(-0.0093, 0.0052), (-0.0071, 0.0019), (-0.0042, 0.0), (0.0042, 0.0), (0.0071, 0.0019), (0.0093, 0.0052)]
# GoM's loose pieces that stay dark, by their smallest corner (x, y, z in mm, rounded): see `dark_pieces`
DARK_PIECES = {"BODY": [(8.6, 62.7, 9.0), (-9.2, 70.4, 6.3), (-10.1, 42.4, -8.5), (6.6, 49.9, 9.9), (6.5, 38.6, -8.5),
                        (6.5, 43.4, -7.8), (-11.7, 25.4, 10.6), (-10.0, 49.9, 10.7), (-9.0, 68.9, 11.5),
                        (-2.5, -7.2, 14.0), (-2.4, 47.1, -7.0), (-3.2, 146.3, 40.2)],
               "SLIDE": [(9.8, 22.2, 26.8), (-12.0, 22.2, 26.8), (8.5, 9.6, 28.8), (-9.8, 9.6, 28.8), (-8.6, 11.6, 40.2),
                         (-10.3, 11.3, 30.3)]}


def pieces(bm):
    left = set(bm.verts)
    while left:
        stack, piece = [left.pop()], []
        while stack:
            v = stack.pop()
            piece.append(v)
            for e in v.link_edges:
                w = e.other_vert(v)
                if w in left:
                    left.discard(w)
                    stack.append(w)
        yield piece


def lengthen(bm):
    """The barrel (the piece that reaches the muzzle) from its block's rear face on, and the front sight on it."""
    moved = 0
    for piece in pieces(bm):
        y0, y1 = min(v.co.y for v in piece), max(v.co.y for v in piece)
        if y1 > 0.157 or y0 > 0.146:
            for v in piece:
                if v.co.y > 0.1415:
                    v.co.y += LONGER
                    moved += 1
    assert moved > 40, moved


def split_texture(bm, uv, which):
    """GoM's faces onto the atlas' halves: u in 0..0.5 copper, 0.5..1 dark."""
    todo, dark = list(DARK_PIECES[which]), set()
    for piece in pieces(bm):
        low = tuple(min(v.co[i] for v in piece) * 1000 for i in range(3))
        hit = next((d for d in todo if all(abs(a - b) < 0.11 for a, b in zip(d, low))), None)
        if hit:
            todo.remove(hit)
            dark |= {f for v in piece for f in v.link_faces}
    assert not todo, "GoM's Desert Eagle changed: no piece at %s" % todo
    for f in bm.faces:
        for l in f.loops:
            l[uv].uv.x = (l[uv].uv.x % 1.0 if not 0 <= l[uv].uv.x <= 1 else l[uv].uv.x) * 0.5 + (0.5 if f in dark else 0.0)


def paint(uv, faces, patch, dark=False):
    for f in faces:
        for k, l in enumerate(f.loops):
            l[uv].uv = ((patch[0] + (k % 2) * 0.004) * 0.5 + (0.5 if dark else 0.0), patch[1] + (k // 2 % 2) * 0.004)


def loft(bm, rings):
    """Closed rings of equal length joined one to the next, both ends capped."""
    vs = [[bm.verts.new(p) for p in ring] for ring in rings]
    n = len(rings[0])
    faces = [bm.faces.new(vs[0]), bm.faces.new(vs[-1][::-1])]
    for a, b in zip(vs, vs[1:]):
        faces += [bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(bm, faces=faces)
    return faces


def along_x(bm, outline, x0, x1):
    return loft(bm, [[(x, y, z) for y, z in outline] for x in (x0, x1)])


def along_y(bm, section, y0, y1):
    return loft(bm, [[(x, y, z) for x, z in section] for y in (y0, y1)])


def cut(body, boxes):
    """`boxes` (x0, x1, y0, y1, z0, z1) taken out of the body, their walls on the copper half's steel (the rail's
    slots) or black (the ports)."""
    me = bpy.data.meshes.new("cutter")
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new(body.data.uv_layers.active.name)
    for patch, x0, x1, y0, y1, z0, z1 in boxes:
        paint(uv, along_x(bm, [(y0, z0), (y1, z0), (y1, z1), (y0, z1)], x0, x1), patch)
    bm.to_mesh(me)
    bm.free()
    cutter = bpy.data.objects.new("cutter", me)
    bpy.context.scene.collection.objects.link(cutter)
    cutter.matrix_world = body.matrix_world.copy()
    mod = body.modifiers.new("cut", 'BOOLEAN')
    mod.operation, mod.solver, mod.object = 'DIFFERENCE', 'EXACT', cutter
    mod.use_hole_tolerant = True
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter)


def mirrored(half):
    return [(x, z) for x, z in half] + [(-x, z) for x, z in reversed(half)]


def bottom_rail(bm, uv):
    floor = RAIL_BOTTOM + 2.8 * K                # the slots' floor
    spine = mirrored([(9.6 * K, 0.0156), (9.6 * K, 0.0146), (7.8 * K, 0.0139), (10.6 * K, 0.0127), (10.6 * K, floor - 0.0001)])
    tooth = mirrored([(10.6 * K, floor), (10.6 * K, RAIL_BOTTOM + 1.9 * K), (7.9 * K, RAIL_BOTTOM)])
    paint(uv, along_y(bm, spine, RAIL_REAR, RAIL_FRONT), STEEL)
    edges = [RAIL_FRONT]
    for s in BOTTOM_SLOTS:
        edges += [s + 2.6 * K, s - 2.6 * K]
    edges.append(RAIL_REAR)
    for a, b in zip(edges[::2], edges[1::2]):
        if a - b > 0.0005:
            paint(uv, along_y(bm, tooth, b, a), STEEL)


def belly(bm, uv):
    """The longer barrel's underside: GoM's block is recessed there (black, the frame hid it), filled flush with the
    block's lips and its lower front."""
    section = mirrored([(0.0094, 0.0187), (0.0094, 0.0158), (0.0060, 0.0151), (0.0020, 0.0145)])
    paint(uv, along_y(bm, section, FRAME_FRONT - 0.0010, 0.1482 + LONGER), STEEL)


def grip_wrap(bm, uv):
    rings = []
    for px, py in SWELLS:
        y, z = Y(px), Z(py)
        rings.append([(x, y - back, z) for x, back in ROUND] + [(0.0088, y - 0.0130, z), (-0.0088, y - 0.0130, z)])
    paint(uv, loft(bm, rings), BLACK)


def selector(bm, uv):
    y, z = AXIS
    hub = [(y + 3.6 * K * math.cos(a), z + 3.6 * K * math.sin(a)) for a in (math.tau * i / 10 for i in range(10))]
    lever = [(y, z + 2.4 * K), (y + 9.0 * K, z + 1.6 * K), (y + 12.5 * K, z + 2.6 * K), (y + 13.0 * K, z + 0.6 * K),
             (y + 12.0 * K, z - 1.6 * K), (y, z - 2.4 * K)]
    for side in (-1, 1):
        for outline, out in ((hub, 2.6), (lever, 3.8)):
            paint(uv, along_x(bm, outline, side * (FRAME_X - 2.5 * K), side * (FRAME_X + out * K)), STEEL, dark=True)


def gom_points():
    txt = open(os.path.join(GOM, "scripts/MarzWeapons/models/weapons/pistols.txt"), encoding="utf-8").read()
    a = txt.index("model DEAGLE {")
    block = txt[a:txt.index("\n    model ", a + 10)]
    return {m.group(1): {"offset": [float(v) for v in m.group(2).split()], "rotate": [float(v) for v in m.group(3).split()]}
            for m in re.finditer(r"attachment (\S+) \{\s*offset = ([-\d. ]+),\s*rotate = ([-\d. ]+),", block)}


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=os.path.join(GOM, "models_X/weapons/firearms/DEAGLE.fbx"))
    body, slide = bpy.data.objects["DEAGLE_BODY"], bpy.data.objects["DEAGLE_SLIDE"]
    bpy.context.view_layer.update()
    for o, which in ((body, "BODY"), (slide, "SLIDE")):
        bm = bmesh.new()
        bm.from_mesh(o.data)
        split_texture(bm, bm.loops.layers.uv.active, which)
        if which == "BODY":
            lengthen(bm)
        bm.to_mesh(o.data)
        bm.free()
    before = len(body.data.polygons)
    cut(body, [(STEEL, -0.02, 0.02, y - 2.4 * K, y + 2.4 * K, BARREL_TOP - 2.4 * K, 0.06) for y in TOP_SLOTS])
    slots = len(body.data.polygons) - before
    cut(body, [(BLACK, *((-0.02, -0.0034) if side < 0 else (0.0034, 0.02)), y - 1.2 * K, y + 1.2 * K, 0.0312, 0.0408)
               for y in PORTS for side in (-1, 1)])
    ports = len(body.data.polygons) - before - slots
    assert slots > 40 and ports > 20, (slots, ports)
    bm = bmesh.new()
    bm.from_mesh(body.data)
    uv = bm.loops.layers.uv.active
    bottom_rail(bm, uv)
    belly(bm, uv)
    grip_wrap(bm, uv)
    selector(bm, uv)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.to_mesh(body.data)
    bm.free()
    for o, name in ((body, "DEAGLEAUTO_BODY"), (slide, "DEAGLEAUTO_SLIDE")):
        o.name = o.data.name = name
    bpy.ops.object.select_all(action='DESELECT')
    body.select_set(True)
    slide.select_set(True)
    bpy.ops.export_scene.fbx(filepath=OUT, use_selection=True, object_types={'MESH'})
    import muzzle_devices as MD
    pts = gom_points()
    del pts["rail_up"]                           # GoM's Heavy Pistol Rail: the gun has its own
    turned = [-180.0, 0.0, -180.0]               # GoM's rifle parts on a gun held like a pistol
    # GoM's sights sink 1 to 2 (x 1000) into its own rails (fit_audit.py)
    pts["scope"]["offset"][2] = -(BARREL_TOP - 0.0008)
    pts["scope_large"]["offset"][2] = -BARREL_TOP
    pts["scope_rail"] = {"offset": [0.0, 0.1120, -(BARREL_TOP - 0.0018)], "rotate": turned}
    pts["underbarrel"]["offset"][2] = -RAIL_BOTTOM
    pts["foregrip"] = {"offset": [0.0, round(RAIL_FRONT - 0.0185, 4), -(RAIL_BOTTOM + 0.0006)], "rotate": turned}
    pts["canon"] = {"offset": list(MD.CANON["MarzGuns.DEAGLE"]), "rotate": [0.0, 0.0, 0.0]}
    for point, by in (("muzzle", LONGER), ("canon", LONGER), ("world", LONGER / 2)):
        pts[point]["offset"][1] = round(pts[point]["offset"][1] + by, 4)
    with open(POINTS, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    print("DEAGLEAUTO: slots %d, ports %d faces; body %d, slide %d; %d points"
          % (slots, ports, len(body.data.polygons), len(slide.data.polygons), len(pts)))


main()
