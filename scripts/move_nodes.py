"""
Move mesh nodes of one of our FBX files along the gun (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/move_nodes.py -- <file.fbx> <dy game units> <ref node> <ref front y> NODE [NODE ...]

For a copy of a Guns of Marz mesh whose gun GoM has moved in the hands (scripts/gom_drift.py prints "move the copy
and its points by ..."): every listed node's vertices are moved by <dy> along the barrel, the other nodes are written
back untouched, and the file is exported the way every FBX of ours is (build_mp7.py export). The points in the model
scripts are not touched: change them where they are written (gen_scripts.py), by the same amount or to GoM's own.

Which mesh axis is the barrel, and which way and how big a game unit is on it, is read off the file itself:
<ref node>'s longest axis is the barrel and its far end sits at <ref front y> in game units (scale_audit.py's
`mesh_of`, or gom_drift.py's COPY line), so a file built in other units or turned still moves the right way.
"""

import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
sys.dont_write_bytecode = True
import build_mp7 as kit  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:]
path, dy, ref, ref_front, nodes = args[0], float(args[1]), args[2], float(args[3]), args[4:]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=path)
objs = sorted((o for o in bpy.data.objects if o.type == 'MESH'), key=lambda o: o.name)
names = {o.name for o in objs}
missing = [n for n in [ref] + nodes if n not in names]
if missing:
    sys.exit("not in %s: %s" % (os.path.basename(path), ", ".join(missing)))

co = [v.co for v in bpy.data.objects[ref].data.vertices]
lo = [min(c[i] for c in co) for i in range(3)]
hi = [max(c[i] for c in co) for i in range(3)]
axis = max(range(3), key=lambda i: hi[i] - lo[i])
# the front is the end farther from the origin on a rifle held at its grip; its game y gives units and direction
end = hi[axis] if abs(hi[axis]) >= abs(lo[axis]) else lo[axis]
unit = end / ref_front                                   # mesh units per game unit, signed
print("barrel = mesh axis %s, %.4f mesh units a game unit" % ("xyz"[axis], unit))
for n in nodes:
    me = bpy.data.objects[n].data
    for v in me.vertices:
        v.co[axis] += dy * unit
    me.update()
    print("moved %s by %+.4f game units" % (n, dy))
kit.export(objs, path)
print("written: %s (%d nodes)" % (path, len(objs)))
