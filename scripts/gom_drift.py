"""
Did Guns of Marz move, resize or re-point a gun model since we last measured it? (Blender 5.2, headless)

    blender -b --factory-startup -P scripts/gom_drift.py                 compare with scripts/gom_snapshot.json
    blender -b --factory-startup -P scripts/gom_drift.py -- --update     and write the snapshot anew

Found 2026-12-01: GoM moved its Mosin 0.0344 back in the hands (same mesh, MOSIN.fbx of 2026-10-30) the day after our
Obrez shipped, and our sawn copies kept the old place for a month. Many of our numbers are measured on GoM's meshes
(`muzzle` and `canon` points, rails, bayonets, the sawn-off copies), and Lua cannot read a mesh, so they cannot follow
by themselves; GoM's own points are no guide either (it moved four `muzzle` points to the bore without touching the
meshes in November 2026). So after every GoM update, run this:

- every GoM weapon model against the snapshot: bounds, vertex count and GoM's own attachment points. A model that
  only moved (same size and vertices) is reported with its shift, which is what every point of ours on it needs;
  a reshaped one needs measuring again (muzzle_audit.py, gom_points.py, fit_audit.py). Our files that name the
  model are listed under it.
- our copies of GoM meshes (COPIES) against the gun they were cut from, on the end we left alone.

Exit code 1 when anything is reported. The model / mesh parsing is scale_audit.py's.
"""

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "scale_audit.py")).read()
_src = _src[:_src.index("\nguns = {}")]
_g = {"__file__": os.path.join(HERE, "scale_audit.py"), "__name__": "scale_audit_parse"}
exec(compile(_src, "scale_audit.py", "exec"), _g)
models, mesh_of = _g["models"], _g["mesh_of"]

SNAPSHOT = os.path.join(HERE, "gom_snapshot.json")
ROOT = os.path.normpath(os.path.join(HERE, ".."))
EPS = 0.0004                      # game units: under half a millimetre is rounding
# our model: (the GoM gun it was cut from, the end left alone: "rear" = the stock's end, "front" = the muzzle)
COPIES = {
    "GunsOfTien.MOSIN_SAWNBARREL": ("MarzGuns.MOSIN", "rear"),
    "GunsOfTien.MOSIN_SAWNSTOCK": ("MarzGuns.MOSIN", "front"),
    "GunsOfTien.DOUBLEBARREL_SAWNSTOCK": ("MarzGuns.DOUBLEBARREL", "front"),
    "GunsOfTien.STEVENS_555_SAWNSTOCK": ("MarzGuns.STEVENS_555", "front"),
    "GunsOfTien.TOZ34_SAWNSTOCK": ("MarzGuns.TOZ34", "front"),
}


def measure(name):
    verts, _ = mesh_of(name)
    lo = [round(min(v[i] for v in verts), 4) for i in range(3)]
    hi = [round(max(v[i] for v in verts), 4) for i in range(3)]
    return dict(lo=lo, hi=hi, verts=len(verts),
                points={k: [round(c, 4) for c in a[0]] for k, a in sorted(models[name]["att"].items())})


def users(model):
    """Our scripts and Lua that name the model (the bare name between quotes or after the module's dot)."""
    bare = model.split(".", 1)[1]
    out = []
    for pat in ("scripts/*.py", "scripts/post93/*.py", "Contents/mods/*/42/media/lua/*/*/*.lua"):
        for f in sorted(glob.glob(os.path.join(ROOT, pat))):
            if os.path.basename(f) == "gom_drift.py":
                continue
            text = open(f, encoding="utf-8", errors="ignore").read()
            if ("MarzGuns." + bare + '"') in text or ("'" + bare + "'") in text or ('"' + bare + '"') in text:
                out.append(os.path.relpath(f, ROOT).replace("\\", "/"))
    return out


now = {}
for name in sorted(models):
    if name.startswith("MarzGuns.") and "weapons/firearms" in str(models[name].get("mesh", "")).lower():
        try:
            now[name] = measure(name)
        except Exception as e:                                  # a model whose mesh is not on disk
            print("skipped %s: %s" % (name, e))

bad = 0
old = json.load(open(SNAPSHOT)) if os.path.exists(SNAPSHOT) else None
if old is None:
    print("no snapshot yet: run with -- --update")
else:
    for name in sorted(set(old) | set(now)):
        a, b = old.get(name), now.get(name)
        if a is None or b is None:
            print("DRIFT %-28s %s" % (name, "new in GoM" if a is None else "gone from GoM"))
            bad += 1
            continue
        size = lambda m: [m["hi"][i] - m["lo"][i] for i in range(3)]
        same_shape = a["verts"] == b["verts"] and all(abs(p - q) < EPS for p, q in zip(size(a), size(b)))
        shift = [b["lo"][i] - a["lo"][i] for i in range(3)]
        moved = any(abs(s) >= EPS for s in shift)
        points = sorted(k for k in set(a["points"]) | set(b["points"])
                        if a["points"].get(k) is None or b["points"].get(k) is None
                        or any(abs(p - q) >= EPS for p, q in zip(a["points"][k], b["points"][k])))
        if same_shape and not moved and not points:
            continue
        bad += 1
        if not same_shape:
            what = "reshaped: length %.4f -> %.4f, %d -> %d vertices: measure again" % (
                size(a)[1], size(b)[1], a["verts"], b["verts"])
        elif moved:
            what = "moved by x %+.4f, y %+.4f, z %+.4f: shift our points on it the same" % tuple(shift)
        else:
            what = "mesh as before"
        print("DRIFT %-28s %s" % (name, what))
        for k in points:
            print("      point %-22s %s -> %s" % (k, a["points"].get(k), b["points"].get(k)))
        for f in users(name):
            print("      named in %s" % f)

for ours, (gom, end) in sorted(COPIES.items()):
    if ours not in models or gom not in now:
        continue
    m = measure(ours)
    d = (m["lo"][1] - now[gom]["lo"][1]) if end == "rear" else (m["hi"][1] - now[gom]["hi"][1])
    if abs(d) >= EPS:
        bad += 1
        print("COPY  %-34s its %s is %+.4f from %s's: move the copy and its points by %+.4f" % (ours, end, d, gom, -d))

print("\n== GoM drift: %d models measured, %d reported ==" % (len(now), bad))
if "--update" in sys.argv:
    json.dump(now, open(SNAPSHOT, "w"), indent=1, sort_keys=True)
    print("snapshot written: %s" % os.path.relpath(SNAPSHOT, ROOT))
sys.exit(1 if bad else 0)
