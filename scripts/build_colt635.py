"""Colt's 9mm submachine gun (Model 635, 1982) from Guns of Marz's own XM177 (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_colt635.py

User, 2026-12-02 ("m3 grease gun, ac-556, Makarov PM and Colt 635"), main mod: Colt's AR-15 submachine gun of 1982,
a closed-bolt blowback 9x19mm on the M16 lower and upper with a short barrel, the CAR-15 handguard and the sliding
stock, fed from a block in the magazine well that takes Colt's 9mm magazines, which are modified Uzi magazines; US
police, the DEA, the US Marshals and the Marines bought it. Built on GoM's XM177 (its short Colt carbine with the
same handguard, front sight and stock), so it looks like GoM's ARs and keeps GoM's texture, as build_sr25.py builds
the SR-25 on GoM's AR15. References (references/colt635, Commons "Colt 9mm SMG 635 10.JPG" and "Colt SMG 635.jpg",
real 635s): the barrel stands about 44 mm out of the front sight base to an A2 birdcage (10.5" barrel, about 57 mm
of flash hider), where the XM177's 11.5" barrel carries its 4.2" moderator.

- GoM's XM177_BODY is copied with every vertex ahead of the front sight base's face mapped along the bore: the
  barrel stub to 44 mm, the moderator squeezed into a 57 mm birdcage (MAP), the rest unchanged;
- the magazine well block (COLT635 in the body: the block at the rear of the well, behind the magazine) textured from
  a dark patch of GoM's own texture (its lower receiver), so the gun stays one mesh on GoM's XM177 texture;
- the A2 upper's brass deflector (user, 2026-12-02: the real 635 has Colt's A2 upper, GoM's XM177 the A1 one): a wedge
  on the right of the upper behind the ejection port, the port's height, ahead of the forward assist, its flat face forward, sloping back
  into the receiver (DEFLECTOR; GoM's XM177 upper read off its mesh and the review renders: the right wall at x
  -0.0088, the port's rear edge at y 0.060, the bore at z 0.0258), textured from GoM's own upper beside it;
- GoM's forward assist is taken off (FORWARD_ASSIST: the 635 has none);
- GoM's XM177 bolt, AR15 charging handle and XM177 stock are drawn by the item's lines, as on the XM177.
The magazines are the main mod's Uzi magazines (the "9x19mm Uzi" profile, Beta's 9mm C-Mag included), hung from a
`magazine` point at the well's front: the Uzi magazine is 33 mm deep against the STANAG's 63, so its middle is 15 mm
ahead of the STANAG's.

Writes:
    media/models_X/weapons/firearms/GunsOfTien_COLT635.fbx   COLT635_BODY (GoM's XM177 texture)
    scripts/colt635_points.json                              GoM's XM177 points, the muzzle and canon moved back, the
                                                             magazine forward
"""

import json
import os
import re
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
OUT_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTien_COLT635.fbx")
POINTS = os.path.join(HERE, "colt635_points.json")
GOM = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                           "3722134990/mods/GunsOfMarz/42.16/media"),
                        "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                        "42.16/media") if os.path.isdir(p)), None)

R = 0.000603                    # GoM's ARs: game units per real mm (ours too)
FSB_FRONT = 0.2806              # the front sight base's front face (game y; GoM's XM177, read off its mesh)
MOD_START = 0.3050              # the XM177's moderator's rear
GOM_MUZZLE = 0.3932
STUB, HIDER = 44.0 * R, 57.0 * R
MUZZLE = FSB_FRONT + STUB + HIDER
# piecewise map along y: (GoM's y, ours)
MAP = ((FSB_FRONT + 0.002, FSB_FRONT + 0.002), (MOD_START, FSB_FRONT + STUB), (GOM_MUZZLE, MUZZLE))
GOM_MAG_Y = 0.1015              # GoM's `magazine` (the STANAG's feed lips, its middle)
STANAG_HALF, UZI_HALF = 31.5 * R, 16.5 * R
MAG_Y = GOM_MAG_Y - STANAG_HALF + UZI_HALF
BLOCK = dict(x=10.6 * R, y0=MAG_Y + UZI_HALF + 0.3 * R, y1=GOM_MAG_Y + STANAG_HALF - 0.5 * R)
# the deflector (game space, +x the gun's left): its face 1 mm behind the port, 22 mm long, as tall as the port and
# over it to the upper's shoulder (references/colt635 commons_004: a block the port's height beside its rear edge),
# 36 mm, standing 11 mm off the wall at its face (the real one about 7 mm off an A2 upper's flat side, GoM's wall
# being 2 mm further in), its inner edge 1 mm inside the wall
DEFLECTOR = dict(wall=-0.0082, out=-0.0150, y_face=0.0594, y_back=0.0462, z0=0.0180, z1=0.0398)
# GoM's forward assist (the plunger and its housing: two loose shells on the upper's right, game space): the 635 has
# none (Rock Island lot 1041/6578, references/colt635/raw/ria_000.jpg: a blowback bolt has nothing to push), so both
# go (remodel pass, 2026-12-02)
FORWARD_ASSIST = dict(x=(-0.0206, -0.0085), y=(0.0100, 0.0505), z=(0.0195, 0.0312))


def shells(bm):
    """The mesh's loose shells as vertex lists (vertices joined by an edge or sharing a position)."""
    parent = {v: v for v in bm.verts}

    def find(v):
        while parent[v] is not v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    at = {}
    for v in bm.verts:
        k = (round(v.co.x, 5), round(v.co.y, 5), round(v.co.z, 5))
        if k in at:
            parent[find(v)] = find(at[k])
        else:
            at[k] = v
    for e in bm.edges:
        a, b = find(e.verts[0]), find(e.verts[1])
        if a is not b:
            parent[a] = b
    out = {}
    for v in bm.verts:
        out.setdefault(find(v), []).append(v)
    return list(out.values())


def drop_forward_assist(bm):
    box = FORWARD_ASSIST
    gone = 0
    for shell in shells(bm):
        xs, ys, zs = [v.co.x for v in shell], [v.co.y for v in shell], [-v.co.z for v in shell]
        if (box["x"][0] <= min(xs) and max(xs) <= box["x"][1] and box["y"][0] <= min(ys) and max(ys) <= box["y"][1]
                and box["z"][0] <= min(zs) and max(zs) <= box["z"][1]):
            bmesh.ops.delete(bm, geom=shell, context='VERTS')
            gone += 1
    assert gone == 2, "GoM's forward assist: %d shells found, 2 expected" % gone


def ymap(y):
    if y <= MAP[0][0]:
        return y
    if y >= MAP[-1][0]:
        return y - (GOM_MUZZLE - MUZZLE)
    return float(np.interp(y, [m[0] for m in MAP], [m[1] for m in MAP]))


def gom_model_points(name):
    """The `attachment` blocks of one of GoM's models, game space."""
    txt = open(os.path.join(GOM, "scripts/MarzWeapons/models/weapons/assault_rifles.txt"), encoding="utf-8").read()
    a = txt.index("model %s {" % name)
    b = txt.index("\n    model ", a + 10)
    out = {}
    for m in re.finditer(r"attachment (\S+) \{\s*offset = ([-\d. ]+),\s*rotate = ([-\d. ]+),", txt[a:b]):
        out[m.group(1)] = {"offset": [float(v) for v in m.group(2).split()],
                           "rotate": [float(v) for v in m.group(3).split()]}
    return out


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=os.path.join(GOM, "models_X/weapons/firearms/XM177.fbx"))
    body = None
    for o in set(bpy.data.objects) - before:
        if o.type == 'MESH' and o.name == "XM177_BODY":
            body = o
        else:
            bpy.data.objects.remove(o)
    like = body.matrix_world.copy()
    me = body.data
    bm = bmesh.new()
    bm.from_mesh(me)
    uv = bm.loops.layers.uv.active
    drop_forward_assist(bm)
    # data space = game units with z negated
    moved = 0
    for v in bm.verts:
        y2 = ymap(v.co.y)
        if abs(y2 - v.co.y) > 1e-7:
            moved += 1
        v.co.y = y2
    # the magazine well's lower edge under the block, from GoM's lower receiver (its side walls)
    walls = [-v.co.z for v in bm.verts if BLOCK["y0"] < v.co.y < BLOCK["y1"] and abs(v.co.x) > 0.010]
    bottom = min(walls)
    # a dark patch of GoM's texture: the UV middle of the lower receiver's face nearest the well's rear wall
    target = Vector((0.0125, (BLOCK["y0"] + BLOCK["y1"]) / 2, -(bottom + 0.012)))
    best, best_d = None, 1e9
    for f in bm.faces:
        d = (f.calc_center_median() - target).length
        if d < best_d and abs(f.normal.x) > 0.8:
            best, best_d = f, d
    u0 = sum((l[uv].uv for l in best.loops), Vector((0, 0))) / len(best.loops)
    # the block: the rear of the well behind the Uzi magazine, its floor flush with the well's lower edge
    x, y0, y1 = BLOCK["x"], BLOCK["y0"], BLOCK["y1"]
    z0, z1 = bottom + 0.0006, bottom + 0.022
    corners = [(sx * x, yy, -zz) for sx in (-1, 1) for yy in (y0, y1) for zz in (z0, z1)]
    vs = [bm.verts.new(c) for c in corners]
    idx = {(sx, yy, zz): vs[i] for i, (sx, yy, zz) in enumerate((sx, yy, zz) for sx in (-1, 1) for yy in (0, 1)
                                                                  for zz in (0, 1))}
    quads = [[(-1, 0, 0), (-1, 1, 0), (-1, 1, 1), (-1, 0, 1)], [(1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, 0)],
             [(-1, 0, 0), (-1, 0, 1), (1, 0, 1), (1, 0, 0)], [(-1, 1, 0), (1, 1, 0), (1, 1, 1), (-1, 1, 1)],
             [(-1, 0, 0), (1, 0, 0), (1, 1, 0), (-1, 1, 0)], [(-1, 0, 1), (-1, 1, 1), (1, 1, 1), (1, 0, 1)]]
    for q in quads:
        f = bm.faces.new([idx[k] for k in q])
        f.material_index = best.material_index
        for k, l in enumerate(f.loops):
            l[uv].uv = u0 + Vector(((k % 2) * 0.002, (k // 2) * 0.002))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[-6:])
    # the brass deflector: a wedge, data space (x, y, -z)
    D = DEFLECTOR
    target = Vector((D["wall"] - 0.0006, (D["y_face"] + D["y_back"]) / 2, -(D["z0"] + D["z1"]) / 2))
    best, best_d = None, 1e9
    for f in bm.faces:
        d = (f.calc_center_median() - target).length
        if d < best_d and f.normal.x < -0.8:
            best, best_d = f, d
    u1 = sum((l[uv].uv for l in best.loops), Vector((0, 0))) / len(best.loops)
    w = [bm.verts.new(c) for c in (
        (D["wall"], D["y_face"], -D["z0"]), (D["out"], D["y_face"], -D["z0"]), (D["out"], D["y_face"], -D["z1"]),
        (D["wall"], D["y_face"], -D["z1"]), (D["wall"], D["y_back"], -D["z0"]), (D["wall"], D["y_back"], -D["z1"]))]
    tris = [[w[0], w[1], w[2], w[3]], [w[1], w[4], w[5], w[2]], [w[0], w[4], w[1]], [w[3], w[2], w[5]],
            [w[0], w[3], w[5], w[4]]]
    for q in tris:
        f = bm.faces.new(q)
        f.material_index = best.material_index
        for k, l in enumerate(f.loops):
            l[uv].uv = u1 + Vector(((k % 2) * 0.002, (k // 2) * 0.002))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[-5:])
    new = bpy.data.meshes.new("COLT635_BODY")
    bm.to_mesh(new)
    bm.free()
    ob = bpy.data.objects.new("COLT635_BODY", new)
    bpy.context.scene.collection.objects.link(ob)
    ob.matrix_world = like
    bpy.data.objects.remove(body)
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    os.makedirs(os.path.dirname(OUT_GUN), exist_ok=True)
    bpy.ops.export_scene.fbx(filepath=OUT_GUN, use_selection=True, object_types={'MESH'})

    pts = gom_model_points("XM177")
    pts["muzzle"]["offset"][1] = round(MUZZLE, 4)
    pts["canon"] = {"offset": [0.0, round(FSB_FRONT + STUB, 4), pts["muzzle"]["offset"][2]],
                    "rotate": [0.0, 0.0, 0.0]}
    pts["magazine"]["offset"][1] = round(MAG_Y, 4)
    pts["_extras"] = {"k": R, "moved_vertices": moved, "well_bottom_z": round(-bottom, 4),
                      "notes": "GoM's XM177 points; muzzle at the birdcage's end, canon at the barrel's thread "
                               "(the birdcage screws off), magazine at the Uzi magazine's feed lips (well front)"}
    with open(POINTS, "w") as fh:
        json.dump(pts, fh, indent=2)
        fh.write("\n")
    print("COLT635 deflector textured from a face %.4f off" % best_d)
    print("COLT635 moved %d vertices, muzzle %.4f, magazine %.4f, well bottom %.4f" % (moved, MUZZLE, MAG_Y, -bottom))


if __name__ == "__main__":
    main()
