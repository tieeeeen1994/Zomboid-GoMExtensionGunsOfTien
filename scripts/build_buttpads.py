"""Builds the P90 and AUG stock pads (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_buttpads.py

What they are (user, 2026-12-13, three pictures from a game: "These go at the end of the stocks like pads", then "for now
only add P90 butt and AUG butt pads"): references/buttpads/user_KWUM8.png, a rubber shoe over the P90's butt (a cup with a
bright lip, a framed window and curved ribs on each side, a comb of horizontal teeth behind, a heel below), and
user_KWUM7.png, a block on the flat rear of the AUG's butt (chamfered top, narrowing in an S toward the toe, a groove with
ribs round its sides). Sizes: the widths and heights from our own guns (below); the depth read off the pictures through
the foreshortening of the known butt width (P90 ~26 mm with the cup, AUG ~20 mm). Seen from the front only: the rear
faces are ours (the P90's teeth run across, the AUG's is plain).

All three P90s share one butt and all four AUGs another (measured 2026-12-13), so there are three nodes: BUTTPAD_P90 for
the P90 and P90 TR (modelled upside down), BUTTPAD_PS90 (the same pad the right way up), BUTTPAD_AUG. The cup reaches
9 mm over the butt: the PS90's built-in cheek riser starts 13 mm from its end.

Writes models_X/weapons/parts/GunsOfTien_ButtPads.fbx, textures/weapons/GunsOfTien/BUTTPADS.png and
scripts/butt_pads.json. Working coordinates: mm, x to the gun's left, y ahead of the butt's rear, z up from the bore line;
mesh data is (x, y, -z), upside down (-x, y, z).
"""

import json
import math
import os

import bmesh
import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MODS = os.path.join(os.path.dirname(HERE), "Contents/mods")
MAIN, P93 = (os.path.join(MODS, m, "42/media") for m in ("GoMExtensionGunsOfTien", "GoMExtensionGunsOfTienPost93"))
MM = 0.000602
# gun -> (mod's media, file prefix, pad node, upside down)
GUNS = {
    "P90": (MAIN, "GunsOfTien", "BUTTPAD_P90", True),
    "P90TR": (P93, "GunsOfTienPost93", "BUTTPAD_P90", True),
    "PS90": (P93, "GunsOfTienPost93", "BUTTPAD_PS90", False),
    "AUG": (MAIN, "GunsOfTien", "BUTTPAD_AUG", False),
    "AUGA3": (P93, "GunsOfTienPost93", "BUTTPAD_AUG", False),
    "AUGPARA": (P93, "GunsOfTienPost93", "BUTTPAD_AUG", False),
    "AUGHBAR": (P93, "GunsOfTienPost93", "BUTTPAD_AUG", False),
}
CELLS = ["polymer", "lip", "recess", "rubber", "dark", "mount"]          # material index = texture cell
GREY = {"polymer": (56, 56, 58), "lip": (86, 86, 88), "recess": (31, 31, 32), "rubber": (43, 43, 44), "dark": (15, 15, 16),
        "mount": (128, 128, 128)}
P90_BUTT = (27.5, -57.6, 60.5)                   # half width, bottom, top
# the AUG's rear edge (y ahead of the rearmost point, z): the rounded top, the slanted straight, the toe
AUG_REAR = [(18.1, -96.2), (12.1, -86.1), (0.0, 40.1), (6.1, 51.1), (16.1, 59.6)]


def rounded(hw, z0, z1, r, n=5):
    """A rounded rectangle's outline (x, z), counter-clockwise."""
    out = []
    for cx, cz, a0 in ((hw - r, z1 - r, 0), (r - hw, z1 - r, 90), (r - hw, z0 + r, 180), (hw - r, z0 + r, 270)):
        out += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cz + r * math.sin(math.radians(a0 + 90 * i / n)))
                for i in range(n + 1)]
    return out


def solid(rings, mats, caps=(0, 0), axis="y"):
    """A closed loft: rings = [(depth, [(a, b)])]; mats = a cell per step; caps = the two ends' cells. axis y: points are
    (x, z) at y; axis x: (y, z) at x."""
    bm = bmesh.new()
    put = (lambda d, p: (p[0], d, p[1])) if axis == "y" else (lambda d, p: (d, p[0], p[1]))
    vs = [[bm.verts.new(put(d, p)) for p in pts] for d, pts in rings]
    n = len(vs[0])
    for a, b, m in zip(vs, vs[1:], mats):
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])).material_index = CELLS.index(m)
    for ring, m in zip((vs[0], vs[-1]), caps):
        bm.faces.new(ring).material_index = CELLS.index(m)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("part")
    bm.to_mesh(me)
    bm.free()
    for c in CELLS:
        me.materials.append(bpy.data.materials.get(c) or bpy.data.materials.new(c))
    o = bpy.data.objects.new("part", me)
    bpy.context.collection.objects.link(o)
    return o


def box(x0, x1, y0, y1, z0, z1, cell):
    return solid([(y0, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]), (y1, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)])],
                 [cell], (cell, cell))


def boolean(o, tools, op="DIFFERENCE"):
    for t in tools:
        m = o.modifiers.new("b", "BOOLEAN")
        m.object, m.operation, m.solver = t, op, "EXACT"
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    o.modifiers.clear()
    o.data = me
    for t in tools:
        bpy.data.objects.remove(t)
    return o


def p90():
    hw, z0, z1 = P90_BUTT
    out = lambda g, r=11.0: rounded(hw + g, z0 - g, z1 + g, r)          # the butt's outline, g mm out
    body = solid([(9.0, out(2.6)), (8.2, out(3.6)), (5.6, out(3.6)), (4.8, out(3.0)), (-13.0, out(3.0)), (-13.4, out(1.8)),
                  (-14.6, out(1.8)), (-15.0, out(2.6)), (-18.0, out(2.0)), (-20.5, out(-0.8)), (-21.5, out(-4.0))],
                 ["lip", "lip", "lip", "polymer", "dark", "dark", "dark", "rubber", "rubber", "rubber"], ("polymer", "rubber"))
    # the window's frame standing out of both sides, and the heel below the cup
    frame = [solid([(s * (hw - 3), rounded(6.0, -19.0, 33.0, 2.5)), (s * (hw + 4.2), rounded(6.0, -19.0, 33.0, 2.5)),
                    (s * (hw + 4.9), rounded(5.3, -18.3, 32.3, 2.2))], ["polymer", "lip"], ("polymer", "polymer"), "x")
             for s in (1, -1)]
    for f in frame:
        f.location.y = -6.9
    heel = solid([(2.0, rounded(17, z0 - 3.5, z0 + 9, 1.5)), (-3.0, rounded(19, z0 - 8.5, z0 + 9, 2.5)),
                  (-16.5, rounded(19, z0 - 10.5, z0 + 9, 2.5)), (-18.0, rounded(17.5, z0 - 9, z0 + 8, 2.0))],
                 ["polymer", "polymer", "polymer"], ("polymer", "polymer"))
    boolean(body, frame + [heel], "UNION")
    cut = [solid([(13.0, out(0.25, 3.0)), (-1.0, out(0.25, 3.0))], ["recess"], ("recess", "recess"))]        # the cup
    for s in (1, -1):
        side = lambda pts, depth, cell="recess": cut.append(
            solid([(s * (hw + 9), pts), (s * (hw + 3.0 - depth), pts)], [cell], (cell, cell), "x"))
        side([(y - 6.9, z) for y, z in rounded(3.7, -16.0, 30.0, 1.9)], 5.0, "dark")                          # the window
        for zm, sign in ((47.0, 1), (-33.0, -1)):     # the scoops above and below it, a rib between each two
            for y0, w in ((1.4, 1.7), (-6.6, 2.2)):
                pts = []
                for t in np.linspace(-1, 1, 7):       # a blade curving with the cup's end
                    pts.append((y0 + w * (1 - 0.75 * max(0, t * sign)) - 1.6 * max(0, t * sign) ** 2, zm + 9.5 * t))
                for t in np.linspace(1, -1, 7):
                    pts.append((y0 - w * (1 - 0.75 * max(0, t * sign)) - 1.6 * max(0, t * sign) ** 2, zm + 9.5 * t))
                side(pts, 1.8)
    for i in range(14):                               # the comb
        z = -46.0 + 7.4 * i
        cut.append(box(-40, 40, -30, -17.2, z, z + 3.3, "dark"))
    return boolean(body, cut)


def aug():
    top, bottom, depth = 47.0, -86.5, 20.0
    ys, zs = [p[0] for p in AUG_REAR], [p[1] for p in AUG_REAR]
    slope = (12.1 - 0.0) / (40.1 + 86.1)

    def ease(s, a, b):
        t = min(1.0, max(0.0, (s - a) / (b - a)))
        return t * t * (3 - 2 * t)

    def front(s):
        return 26.0 * (0.42 + 0.58 * min(1, s / 0.085)) - 10.5 * ease(s, 0.28, 0.76)

    def rear(s):
        return 26.0 * (0.45 + 0.55 * min(1, s / 0.075)) - 10.0 * max(0.0, (s - 0.2) / 0.8)
    slots = [(0.17 + 0.033 * i, 0.188 + 0.033 * i) for i in range(4)] + [(0.31, 0.77)] + \
            [(0.79 + 0.038 * i, 0.811 + 0.038 * i) for i in range(4)]
    st = sorted({0.0, 0.0425, 0.075, 0.085, 0.13, 0.97, 1.0} | {e + d for a, b in slots for e, d in ((a, -0.003), (a, 0), (b, 0), (b, 0.003))}
                | {0.31 + 0.46 * i / 10 for i in range(11)})
    bm = bmesh.new()
    rings = []
    for s in st:
        z = top + (bottom - top) * s
        yf = float(np.interp(z, zs, ys)) + 0.4         # sunk into the butt, following its rounded top and toe
        yr = (40.1 - z) * slope - depth + 1.6 * math.sin(math.pi * s)                  # the shoulder's slight hollow
        slot = any(a <= s <= b for a, b in slots)
        f, r = front(s), rear(s)
        w = min(f, r) - (6.5 if 0.31 <= s <= 0.77 else 4.0) if slot else (f + r) / 2
        rings.append([(yf + (yr - yf) * d, x, z) for d, x in ((0, f), (0.14, f), (0.2, w), (0.66, w), (0.72, r), (0.9, r),
                                                             (1.0, r - 2.6))])
    n = len(rings[0])
    V = {sd: [[bm.verts.new((sd * x, y, z)) for y, x, z in r] for r in rings] for sd in (1, -1)}
    for i, (a, b) in enumerate(zip(st, st[1:])):
        inside = any(p <= a and b <= q for p, q in slots)
        for sd in (1, -1):
            for k in range(n - 1):
                cell = "polymer" if k == 0 else ("dark" if k == 2 else "recess") if inside and k < 4 else \
                    "polymer" if k < 4 else "rubber"
                q = (V[sd][i][k], V[sd][i + 1][k], V[sd][i + 1][k + 1], V[sd][i][k + 1])
                bm.faces.new(q).material_index = CELLS.index(cell)
        for k, cell in ((0, "mount"), (n - 1, "rubber")):
            bm.faces.new((V[1][i][k], V[1][i + 1][k], V[-1][i + 1][k], V[-1][i][k])).material_index = CELLS.index(cell)
    for i in (0, len(st) - 1):
        for k in range(n - 1):
            bm.faces.new((V[1][i][k], V[1][i][k + 1], V[-1][i][k + 1], V[-1][i][k])).material_index = \
                CELLS.index("polymer" if k < 4 else "rubber")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("aug")
    bm.to_mesh(me)
    bm.free()
    for c in CELLS:
        me.materials.append(bpy.data.materials.get(c) or bpy.data.materials.new(c))
    o = bpy.data.objects.new("aug", me)
    bpy.context.collection.objects.link(o)
    return o


def finish(src, node, rear, upside, world):
    """The pad in the gun's own mesh data: UVs, smooth but for its edges."""
    bm = bmesh.new()
    bm.from_mesh(src.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.02)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.02)
    assert all(len(e.link_faces) == 2 for e in bm.edges), node + " is not closed"
    bmesh.ops.triangulate(bm, faces=bm.faces)
    uv = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        f.smooth = True
        c, n = f.material_index, f.normal
        for loop in f.loops:
            x, y, z = loop.vert.co
            a = x + 32 if abs(n.x) < 0.7 else y + 32
            loop[uv].uv = ((c + 0.04 + 0.92 * min(1, max(0, a / 64))) / len(CELLS), 0.02 + 0.96 * (z + 100) / 180)
        f.material_index = 0
    for v in bm.verts:
        x, y, z = v.co
        v.co = (-x * MM, rear + y * MM, z * MM) if upside else (x * MM, rear + y * MM, -z * MM)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)       # either way one axis is mirrored
    me = bpy.data.meshes.new(node)
    bm.to_mesh(me)
    bm.free()
    me.set_sharp_from_angle(angle=math.radians(38))
    ob = bpy.data.objects.new(node, me)
    bpy.context.collection.objects.link(ob)
    ob.matrix_world = world
    print("BUILT", node, len(me.polygons), "tris")
    return ob


def texture(path, w=192, h=128):
    """One flat grey a cell, the rubber and polymer lightly grained."""
    rng = np.random.default_rng(5)
    img = np.zeros((h, w, 3))
    for i, c in enumerate(CELLS):
        img[:, i * w // len(CELLS):(i + 1) * w // len(CELLS)] = GREY[c]
    img += rng.normal(0, 1, (h, w, 1)) * 1.8
    im = bpy.data.images.new("BUTTPADS", w, h)
    px = np.ones((h, w, 4), np.float32)
    px[..., :3] = np.clip(img, 0, 255) / 255
    im.pixels.foreach_set(px.ravel())
    im.filepath_raw, im.file_format = path, "PNG"
    im.save()


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    shapes = {"P90": p90(), "AUG": aug()}
    pads, info = {}, {}
    for gun, (media, prefix, node, upside) in GUNS.items():
        fbx = f"{media}/models_X/weapons/firearms/{prefix}_{gun}.fbx".replace("\\", "/")
        before = set(bpy.data.objects)
        bpy.ops.import_scene.fbx(filepath=fbx)
        new = set(bpy.data.objects) - before
        body = next(o for o in new if o.name.split(".")[0] == gun + "_BODY")
        co = [(v.co.x, v.co.y, -v.co.z) for v in body.data.vertices]
        rear = min(c[1] for c in co)
        if node not in pads:
            pads[node] = finish(shapes["AUG" if "AUG" in node else "P90"], node, rear, upside, body.matrix_world.copy())
        ps = [(v.co.x, v.co.y, -v.co.z) for v in pads[node].data.vertices]
        lo, hi = ([round(f(p[i] for p in ps), 5) for i in range(3)] for f in (min, max))
        info[gun] = dict(fbx=fbx, node=gun + "_BODY", tex=f"{media}/textures/weapons/{prefix}/{gun}.png".replace("\\", "/"), mm=MM,
                         gun_bounds=[[f(c[i] for c in co) for i in range(3)] for f in (min, max)], bounds=[lo, hi], pad_node=node,
                         centre=[0.0, rear + 40 * MM, (lo[2] + hi[2]) / 2], **({"upside": True} if upside else {}))
        for o in new:
            bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action="DESELECT")
    for o in pads.values():
        o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=os.path.join(MAIN, "models_X/weapons/parts/GunsOfTien_ButtPads.fbx"), use_selection=True,
                             object_types={"MESH"})
    texture(os.path.join(MAIN, "textures/weapons/GunsOfTien/BUTTPADS.png"))
    with open(os.path.join(HERE, "butt_pads.json"), "w") as fh:
        json.dump(info, fh, indent=1)
        fh.write("\n")


if __name__ == "__main__":
    main()
