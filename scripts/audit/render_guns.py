"""Every gun of both mods as the game draws it, from any side (Blender 5.2, headless). One script for all of them.

    blender -b --factory-startup -P scripts/audit/render_guns.py -- ABS_OUT_DIR [--views right,left,q1,q2,top] [--px 1600] [--mag ITEM] [GUN ...]

The gun's body model and the parts it is found with come from the item scripts' `ModelWeaponPart` lines: for every
parent point the first part that is not an open / fired / folded state, an optic, a foregrip, a rail or a muzzle part
(MAGS names the magazine where the first listed is not the usual one). Writes <gun>_<view>.png (transparent, cropped
to the gun) and <gun>.json (view -> px a mm, `k` = game units a mm where the points file has it).
"""
import json
import math
import os
import re
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "..", "scale_audit.py"), encoding="utf-8").read()
_g = {"__file__": os.path.join(HERE, "..", "scale_audit.py"), "__name__": "parse"}
exec(compile(_src[:_src.index("\nmeshes = {}")], "scale_audit.py", "exec"), _g)
models, items, ROOTS = _g["models"], _g["items"], _g["ROOTS"]

# textures: scale_audit's parser does not keep them
tex = {}
for root in ROOTS:
    for base, _, files in os.walk(root + "/scripts"):
        for f in files:
            if f.endswith(".txt"):
                t = re.sub(r"/\*.*?\*/", "", open(os.path.join(base, f), encoding="utf-8", errors="ignore").read(), flags=re.S)
                for mod, name, body in _g["blocks"](t, "model"):
                    m = re.search(r"\btexture\s*=\s*([^,\n]+)", body)
                    tex[mod + "." + name] = m.group(1).strip() if m else None

SKIP = re.compile(r"Fired|_Back\b|_Open|Folded|_Reload|Cover_\d|Sight|Scope|Foregrip|Picatinny|Bipod_Deployed$|Suppressor|"
                  r"Cheek|Butt_?Pad|Round_?Holder|Cartridge|Sawn|Laser|Light|Bayonet|Muzzle|Mount|Brake|Compensator|Hider|Choke|Sling", re.I)
KEEP = re.compile(r"Integrated_(Bipod|Foregrip)_Deployed$|Feed_Cover(_Closed)?$", re.I)
MAGS = {"AC556": "223Magazine20", "COLT635": "9x19Magazine32_UZI", "UZI": "9x19Magazine32", "UZI_2H": "9x19Magazine32", "MP7A1": "Magazine40",
        "MP7A2": "Magazine40", "SKORPION": "Magazine24", "KIPARIS": "Magazine30", "KEDR": "Magazine20", "9A91": "Magazine20", "GROZA4": "Magazine20",
        "PM63": "Magazine25", "MDR308": "Magazine20_PMAG", "TMP": "Magazine30", "AUGPARA": "Magazine25", "SR25": "Magazine20_SR25",
        "VECTOR45": "Magazine30", "VECTORCRB": "Magazine13", "M250": "Box100", "MICROUZI": "Magazine20", "MINIUZI": "Magazine32",
        **{g: "Magazine30_STANAG" for g in ("F2000", "F2000TAC", "F2000GL", "F2000GL_LG1", "SCARL", "HK416", "MDR223")}}
# world space here is the game's mirrored in X (the game's axes are left-handed), so writing on a gun reads right
VIEWS = {"right": (-1, 0, 0), "left": (1, 0, 0), "q1": (-0.72, -0.5, -0.42), "q2": (0.72, 0.5, -0.42), "q3": (0.72, -0.5, -0.42),
         "q4": (-0.72, 0.5, -0.42), "low": (-0.7, -0.5, 0.5), "top": (0, 0, -1), "front": (0, -1, 0), "rear": (0, 1, 0)}


def kit(full, mag=None):
    """[(part model, self point, parent point)] the gun is drawn with."""
    want, out, used = mag or MAGS.get(full.split(".")[1]), [], set()
    parts = [p for p in items[full]["parts"] if not SKIP.search(p[0]) or KEEP.search(p[0])]
    if want:
        parts.sort(key=lambda p: not ("agazine" in p[0] or "Drum" in p[0] or "Box" in p[0]) or want not in p[0] + p[1])
    for item, model, a, b in parts:
        slot = "mag" if re.search(r"Magazine|Drum|Box\d", item) else b.lower()
        if slot not in used:
            used.add(slot)
            out.append((model, a, b))
    return out


def find(folder, path, ext):
    path = path.replace("\\", "/")
    for r in ROOTS[::-1]:
        p = r + folder + path + ext
        if os.path.exists(p):
            return p
    raise KeyError(path + ext)


_nodes, _mats = {}, {}


def mesh(model):
    m = models[model]
    path, node = (m["mesh"].split("|") + [None])[:2]
    f = find("/models_X/", path, ".fbx")
    if f not in _nodes:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.fbx(filepath=f)
        plain = (Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Scale(0.01, 4)).inverted()
        _nodes[f] = {}
        new = set(bpy.data.objects) - before
        bpy.context.view_layer.update()
        for o in new:
            if o.type == "MESH":
                _nodes[f][o.name.split(".")[0].lower()] = (o.data, plain @ o.matrix_world)
        for o in new:
            bpy.data.objects.remove(o)
    n = _nodes[f]
    return n[node.lower()] if node else next(iter(n.values()))


def material(model):
    t = tex.get(model)
    if t not in _mats:
        m = bpy.data.materials.new(t or "none")
        m.use_nodes = True
        if t:
            n = m.node_tree.nodes.new("ShaderNodeTexImage")
            n.image = bpy.data.images.load(find("/textures/", t, ".png"), check_existing=True)
            m.node_tree.links.new(n.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0])
        _mats[t] = m
    return _mats[t]


def pmat(p):
    o, r, s = p
    rx, ry, rz = (math.radians(a) for a in r)
    return (Matrix.Translation(o) @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z')
            @ Matrix.Scale(s, 4))


def add(model, placed):
    data, own = mesh(model)
    data = data.copy()
    data.materials.clear()
    data.materials.append(material(model))
    o = bpy.data.objects.new(model, data)
    o.matrix_world = Matrix.Diagonal((-1, 1, 1, 1)) @ placed @ Matrix.Scale(models[model]["scale"], 4) @ Matrix.Diagonal((1, 1, -1, 1)) @ own
    bpy.context.scene.collection.objects.link(o)
    return o


NONE = ([0, 0, 0], [0, 0, 0], 1.0)


def assemble(full, mag=None):
    body = items[full]["sprite"]
    objs = [add(body, Matrix.Identity(4))]
    for model, a, b in kit(full, mag):
        if model not in models:
            print("NO MODEL", full, model)
            continue
        att = {k.lower(): v for k, v in models[body]["att"].items()}
        own = {k.lower(): v for k, v in models[model]["att"].items()}
        objs.append(add(model, pmat(att.get(b.lower(), NONE)) @ pmat(own.get(a.lower(), NONE))))
    bpy.context.view_layer.update()
    return objs


def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading
    sh.light, sh.color_type, sh.show_cavity, sh.cavity_type = 'STUDIO', 'TEXTURE', True, 'BOTH'
    sh.show_shadows, sh.shadow_intensity = True, 0.25
    sc.display.render_aa = '16'
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'Standard'
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = 'ORTHO'
    sc.collection.objects.link(cam)
    sc.camera = cam
    return cam


def shoot(cam, objs, direction, px, path, turned):
    """Ortho render cropped to the objects; returns px a game unit."""
    d = Vector(direction).normalized()
    if turned:
        d = Vector((-d.x, d.y, -d.z))
    up = Vector((0, 0, -1 if turned else 1))
    if abs(d.z) > 0.99:
        up = Vector((1, 0, 0))
    right = d.cross(up).normalized()
    up = right.cross(d)
    pts = [o.matrix_world @ v.co for o in objs for v in o.data.vertices]
    us, vs = [p.dot(right) for p in pts], [p.dot(up) for p in pts]
    ds = [p.dot(d) for p in pts]
    w, h = max(us) - min(us), max(vs) - min(vs)
    c = right * (max(us) + min(us)) / 2 + up * (max(vs) + min(vs)) / 2 + d * (min(ds) - 0.5)
    m = Matrix((right, up, -d)).transposed().to_4x4()
    m.translation = c
    cam.matrix_world = m
    s = max(w, h) * 1.02
    cam.data.ortho_scale = s
    sc = bpy.context.scene
    scale = px / s
    sc.render.resolution_x, sc.render.resolution_y = (px, max(8, int(round((h + 0.02 * w) * scale)))) if w >= h else (max(8, int(round((w + 0.02 * h) * scale))), px)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return scale


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    out, argv = argv[0], argv[1:]
    opt = {}
    while argv and argv[0].startswith("--"):
        opt[argv[0][2:]], argv = argv[1], argv[2:]
    views = opt.get("views", "right,left,q1,q2").split(",")
    guns = [g for g in items if g.startswith("GunsOfTien") and (not argv or g.split(".")[1] in argv) and items[g]["sprite"] in models]
    os.makedirs(out, exist_ok=True)
    for g in guns:
        name = g.split(".")[1]
        _nodes.clear(), _mats.clear()
        cam = setup()
        try:
            objs = assemble(g, opt.get("mag"))
        except KeyError as e:
            print("FAILED", g, e)
            continue
        # a gun held like a pistol (not TwoHandWeapon) is modelled turned over about its barrel; the camera turns with it
        two = str(items[g]["two"]).lower() == "true"
        info = {"turned": not two, "kit": [k[0] for k in kit(g, opt.get("mag"))]}
        for v in views:
            info[v] = shoot(cam, objs, VIEWS[v], int(opt.get("px", 1600)), os.path.join(out, "%s_%s.png" % (name, v)), not two)
        json.dump(info, open(os.path.join(out, name + ".json"), "w"))
        print("DONE", name, info["kit"])


main()
