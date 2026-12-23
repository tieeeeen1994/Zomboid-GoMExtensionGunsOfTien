"""Ruger AC-556 (1979) from Guns of Marz's own Mini-14 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_ac556.py

User, 2026-12-02 ("m3 grease gun, ac-556, Makarov PM and Colt 635"), main mod: Ruger's select-fire Mini-14 for police
and government buyers, sold from 1979 (semi-automatic, three-round burst, automatic). The standard AC-556 is a Mini-14
GB outside (the GB's flash hider and bayonet lug, the wooden stock) with a fire selector on the right rear of the
receiver. GoM's Mini-14 already carries the GB's flash hider and front sight (rendered 2026-12-02), so it is copied
whole and given what it lacks (references/ac556: Commons "Mini14GB noBG.jpg", "Ruger Mini-14 GB NB.jpg"):
- the fire selector: a flat lever on the receiver's right side behind the bolt handle's track, its paddle up at the
  rear sight's front (about 14 mm by 5, standing 2.5 mm out);
- the bayonet lug under the barrel behind the flash hider (16 mm long, 7 down);
- the safety blade ahead of the trigger guard (a paddle 10 mm by 10 on a stem);
both textured from a patch of GoM's own blued steel (the receiver's side), so the gun stays one mesh on GoM's MINI_14
texture. GoM's Mini-14 bolt is drawn by the item's lines. The magazines are the Mini-14's (GoM's 10 / 20 / 30, the
main mod's Beta C-Mag, Post-93's ProMag 65), hung from GoM's `magazine` point.

GoM's optional rails on the forend (user, 2026-12-02: "We can also add optional rails if ours was a supposedly upgraded
version", then yes for the AC-556; GoM's Mini-14 takes only its top rail): GoM's own 125 mm Picatinny_Rail_Down /
_Left / _Right models at `rail_down` / `rail_left` / `rail_right` points found on the forend by ray casts (RAILS: the
rails' back ends 4 mm short of the wood's front; the side rails low, under the operating rod handle's slot on the
right, the left matching), each turned to the wood's slope; `foregrip`, `light_left`, `laser_right` at GoM's XM177
offsets from its rails (ACCESSORY).

Writes:
    media/models_X/weapons/firearms/GunsOfTien_AC556.fbx   AC556_BODY (GoM's MINI_14 texture)
    scripts/ac556_points.json                              GoM's MINI_14 points
"""

import json
import os
import re

import math

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
OUT_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_AC556.fbx")
POINTS = os.path.join(HERE, "ac556_points.json")
GOM = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                           "3722134990/mods/GunsOfMarz/42.16/media"),
                        "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                        "42.16/media") if os.path.isdir(p)), None)
K = 0.000653                     # GoM's Mini-14: game units per real mm (its length against Ruger's 946 mm Ranch)
RAIL_HALF = 0.0378               # GoM's Picatinny_Rail_* meshes: 0.0756 long, origin in the middle
RAILS = dict(front_gap=0.0040, side_z=0.0145,    # side_z: rail top 0.0221, under the op rod slot (z 0.024)
             down_back=0.0192)                   # the bottom rail further back, its grip under the left hand (GripStances.lua)
# GoM's XM177: foregrip - rail_down, light_left - rail_left, laser_right - rail_right
ACCESSORY = {"foregrip": ("rail_down", (0.0, -0.0200, -0.0037)), "light_left": ("rail_left", (0.0058, 0.0100, -0.0002)),
             "laser_right": ("rail_right", (-0.0070, 0.0093, -0.0003))}


def gom_model_points(name):
    txt = open(os.path.join(GOM, "scripts/MarzWeapons/models/weapons/semi_rifles.txt"), encoding="utf-8").read()
    a = txt.index("model %s {" % name)
    b = txt.find("\n    model ", a + 10)
    out = {}
    for m in re.finditer(r"attachment (\S+) \{\s*offset = ([-\d. ]+),\s*rotate = ([-\d. ]+),", txt[a:b]):
        out[m.group(1)] = {"offset": [float(v) for v in m.group(2).split()],
                           "rotate": [float(v) for v in m.group(3).split()]}
    return out


def add_box(bm, uv, u0, mat, x0, x1, y0, y1, z0, z1):
    """A box in game coordinates (data z = -game z), every face on the texture patch at u0."""
    c = [(x, y, -z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    v = [bm.verts.new(p) for p in c]
    idx = lambda i, j, k: v[i * 4 + j * 2 + k]
    quads = [(idx(0, 0, 0), idx(0, 1, 0), idx(0, 1, 1), idx(0, 0, 1)), (idx(1, 0, 0), idx(1, 0, 1), idx(1, 1, 1), idx(1, 1, 0)),
             (idx(0, 0, 0), idx(0, 0, 1), idx(1, 0, 1), idx(1, 0, 0)), (idx(0, 1, 0), idx(1, 1, 0), idx(1, 1, 1), idx(0, 1, 1)),
             (idx(0, 0, 0), idx(1, 0, 0), idx(1, 1, 0), idx(0, 1, 0)), (idx(0, 0, 1), idx(0, 1, 1), idx(1, 1, 1), idx(1, 0, 1))]
    faces = []
    for q in quads:
        f = bm.faces.new(q)
        f.material_index = mat
        for k, l in enumerate(f.loops):
            l[uv].uv = u0 + Vector(((k % 2) * 0.002, (k // 2) * 0.002))
        faces.append(f)
    bmesh.ops.recalc_face_normals(bm, faces=faces)


def add_plate(bm, uv, u0, mat, x0, x1, outline):
    """A flat plate: `outline` [(y, z)] in game coordinates, from x0 to x1, on the texture patch at u0."""
    a = [bm.verts.new((x0, y, -z)) for y, z in outline]
    b = [bm.verts.new((x1, y, -z)) for y, z in outline]
    n = len(outline)
    faces = [bm.faces.new(a), bm.faces.new(b[::-1])]
    faces += [bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n])) for i in range(n)]
    for f in faces:
        f.material_index = mat
        for k, l in enumerate(f.loops):
            l[uv].uv = u0 + Vector(((k % 2) * 0.002, (k // 2) * 0.002))
    bmesh.ops.recalc_face_normals(bm, faces=faces)


def rail_points(bm):
    """rail_down / _left / _right on the forend's surface (ray casts, game space; data z = -game z)."""
    tree = BVHTree.FromBMesh(bm)

    def bottom(y):                                  # the forend's underside: up from below
        hit = tree.ray_cast(Vector((0.0, y, 0.05)), Vector((0.0, 0.0, -1.0)))[0]
        return None if hit is None else -hit.z

    def side(y, z, sign):                           # sign +1 the left face, -1 the right
        hit = tree.ray_cast(Vector((sign * 0.05, y, -z)), Vector((-sign, 0.0, 0.0)))[0]
        return None if hit is None else hit.x

    front = max(y / 1000.0 for y in range(150, 360) if (bottom(y / 1000.0) or 1.0) < 0.02)
    yc = front - RAILS["front_gap"] - RAIL_HALF
    a, b = yc - RAIL_HALF + 0.004, yc + RAIL_HALF - 0.004
    d = RAILS["down_back"]
    za, zb = bottom(a - d), bottom(b - d)
    out = {"rail_down": {"offset": [0.0, round(yc - d, 4), round(bottom(yc - d), 4)],
                         "rotate": [round(math.degrees(math.atan2(zb - za, b - a)), 2), 0.0, 0.0]}}
    for name, sign in (("rail_left", 1), ("rail_right", -1)):
        z = RAILS["side_z"]
        xa, xb = side(a, z, sign), side(b, z, sign)
        out[name] = {"offset": [round(side(yc, z, sign), 4), round(yc, 4), z],
                     "rotate": [0.0, 0.0, round(-math.degrees(math.atan2(xb - xa, b - a)), 2)]}
    for name, (rail, d) in ACCESSORY.items():
        o = out[rail]["offset"]
        out[name] = {"offset": [round(o[i] + d[i], 4) for i in range(3)], "rotate": list(out[rail]["rotate"])}
    return out, front


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=os.path.join(GOM, "models_X/weapons/firearms/MINI_14.fbx"))
    body = None
    for o in set(bpy.data.objects) - before:
        if o.type == 'MESH' and o.name == "MINI_14_BODY":
            body = o
        else:
            bpy.data.objects.remove(o)
    like = body.matrix_world.copy()
    bm = bmesh.new()
    bm.from_mesh(body.data)
    uv = bm.loops.layers.uv.active
    pts = gom_model_points("MINI_14")
    muzzle_z = pts["muzzle"]["offset"][2]
    # blued steel: the receiver's right side, ahead of the rear sight (game x < 0 is the gun's right)
    target = Vector((-0.0085, 0.095, -0.031))
    best, best_d = None, 1e9
    for f in bm.faces:
        d = (f.calc_center_median() - target).length
        if d < best_d and f.normal.x < -0.8:
            best, best_d = f, d
    u0 = sum((l[uv].uv for l in best.loops), Vector((0, 0))) / len(best.loops)
    # the receiver's right side at the selector: the outermost -x of the body's vertices there
    side = min(v.co.x for v in bm.verts if 0.060 < v.co.y < 0.095 and 0.018 < -v.co.z < 0.036)
    # the fire selector: a flat lever along the side, its paddle turned up at the rear
    add_box(bm, uv, u0, best.material_index, side - 2.5 * K, side + 0.3 * K, 0.071, 0.071 + 14.0 * K,
            0.026, 0.026 + 3.5 * K)
    add_box(bm, uv, u0, best.material_index, side - 2.5 * K, side + 0.3 * K, 0.071, 0.071 + 4.5 * K,
            0.026, 0.026 + 7.5 * K)
    # the bayonet lug under the barrel, behind the flash hider (the canon point: the barrel's thread)
    canon = pts["canon"]["offset"][1]
    add_box(bm, uv, u0, best.material_index, -2.6 * K, 2.6 * K, canon - 22.0 * K, canon - 6.0 * K,
            muzzle_z - 4.0 * K - 7.0 * K, muzzle_z - 3.0 * K)
    # the safety: the Garand-style blade hanging ahead of the trigger guard (off: forward of the guard, as here), a
    # paddle on a stem up into the trigger housing. GoM's Mini-14 has none. Placed off Rock Island lot 4094/3430
    # (references/ac556/raw/ria4094_3430_000.jpg, a fixed-stock AC-556's right side) through scripts/photo_fit.py
    # (fit 1.2647 -365 -466 on render_2026_12_guns.py's ac556_fit_body): photo x 1803-1885, y 462-548. The same fit
    # lays GoM's stock, guard and trigger on the photo's (remodel pass, 2026-12-02: nothing to move there).
    add_plate(bm, uv, u0, best.material_index, -1.8 * K, 1.8 * K,
              [(0.0660, -0.0040), (0.0660, -0.0172), (0.0671, -0.0183), (0.0742, -0.0183), (0.0763, -0.0165),
               (0.0763, -0.0102), (0.0722, -0.0082), (0.0706, -0.0040)])
    rails, front = rail_points(bm)
    pts.update(rails)
    new = bpy.data.meshes.new("AC556_BODY")
    bm.to_mesh(new)
    bm.free()
    ob = bpy.data.objects.new("AC556_BODY", new)
    bpy.context.scene.collection.objects.link(ob)
    ob.matrix_world = like
    bpy.data.objects.remove(body)
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    os.makedirs(os.path.dirname(OUT_GUN), exist_ok=True)
    bpy.ops.export_scene.fbx(filepath=OUT_GUN, use_selection=True, object_types={'MESH'})
    pts["_extras"] = {"k": K, "receiver_right_x": round(side, 4), "forend_front_y": round(front, 4),
                      "notes": "GoM's MINI_14 points unchanged; the selector and bayonet lug added to its mesh; "
                               "rail_down / _left / _right, foregrip, light_left, laser_right on the forend"}
    with open(POINTS, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    print("AC556 receiver right %.4f, canon %.4f, %d points" % (side, canon, len(pts) - 1))


if __name__ == "__main__":
    main()
