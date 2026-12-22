"""Every attachment of both mods alone, as its model script draws it (Blender 5.2, headless; render_guns.py's scene).

    blender -b --factory-startup -P scripts/audit/render_parts.py -- ABS_OUT_DIR [REGEX of mesh nodes]

Writes <node>_left.png, _q1.png and _q2.png (the muzzle end to the left in _left), cropped, and sizes.json (game units).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "render_guns.py"), encoding="utf-8").read()
exec(compile(src.replace("\nmain()\n", "\n"), "render_guns.py", "exec"), globals())

out, want = (sys.argv[sys.argv.index("--") + 1:] + [""])[:2]
os.makedirs(out, exist_ok=True)
seen, sizes = set(), {}
for m in sorted(models):
    path, node = (models[m]["mesh"].split("|") + [None])[:2]
    if not m.startswith("GunsOfTien") or "weapons/parts/GunsOfTien" not in path.replace("\\", "/") or node in seen or not re.search(want, node or ""):
        continue
    seen.add(node)
    _mats.clear(), _nodes.clear()
    cam = setup()
    o = add(m, Matrix.Identity(4))
    bpy.context.view_layer.update()
    co = [v.co for v in o.data.vertices]
    sizes[node] = [m, len(o.data.polygons), [round(max((o.matrix_world @ c)[i] for c in co) - min((o.matrix_world @ c)[i] for c in co), 4) for i in range(3)]]
    for v in ("left", "q1", "q2"):
        shoot(cam, [o], VIEWS[v], 700, os.path.join(out, "%s_%s.png" % (node, v)), False)
json.dump(sizes, open(os.path.join(out, "sizes_%s.json" % (re.sub(r"\W", "", want) or "all")), "w"), indent=0)
