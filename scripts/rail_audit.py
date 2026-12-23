"""
Rails modelled in our guns' bodies that no part uses (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/rail_audit.py -- <out.txt>

Written 2026-12-07 after the ASh-12's side rails turned out to be modelled since pass 3 but never wired (user: "our
model looks like it has rails tho?"). For every gun of both our mods, its sprite model and its other body models
(`<sprite>_...` models with attachment points: ASH12_SC, the HK416's sight states...) are searched for Picatinny /
M-LOK-style tooth rows: four or more loose blocks of the same size on one line along the barrel (Y), evenly spaced
3-12 mm (game 0.0018-0.0075). Each row is labelled top / bottom / left (+X) / right from the bore (`canon` or
`muzzle` point) and checked against the parent points of the gun's ModelWeaponPart lines: a row is used when some
part's point lies within 0.02 (X-Z) of the row's line and within 0.03 of its ends along Y. Only accessory points count
(RAIL_POINTS: the P50's magazine point, close above its bottom rail, hid that rail until 2026-12-24), and side points
(`..._left` / `..._right`) not for a row on the centre line. Unused rows are the error. Bodies whose teeth are welded to the rest of the mesh find no rows (listed as such): check those by eye.
The model / item parsing is scale_audit.py's.
"""

import statistics
import sys

_src = open(__file__.replace("rail_audit.py", "scale_audit.py")).read()
_src = _src[:_src.index("\nguns = {}")]
_g = {"__file__": __file__.replace("rail_audit.py", "scale_audit.py"), "__name__": "scale_audit_parse"}
exec(compile(_src, "scale_audit.py", "exec"), _g)
models, items, mesh_of = _g["models"], _g["items"], _g["mesh_of"]
OURS = ("GunsOfTien.", "GunsOfTienPost93.")
RAIL_POINTS = ("scope", "rail_", "laser_", "light_", "foregrip", "underbarrel", "bipod", "integrated_bipod")
# rows checked by hand (2026-12-07): (body prefix, side as labelled) -> why no part uses it
KNOWN = {
    ("GunsOfTienPost93.ASH12", "top"): "the receiver rail under the carrying handle (ASH12_SC's optics use it)",
    ("GunsOfTienPost93.HK416", "top"): "the handguard's top rail ahead of the receiver: one Scope slot, as GoM's",
    ("GunsOfTienPost93.HK417", "top"): "the handguard's top rail ahead of the receiver: one Scope slot, as GoM's",
    ("GunsOfTienPost93.MK11", "top"): "the handguard's top rail ahead of the receiver: one Scope slot, as GoM's",
    ("GunsOfTienPost93.HK416QR22", "bottom"): "(turned body) the handguard's top rail ahead of the receiver",
    ("GunsOfTienPost93.AN94", "top"): "not a rail: the upper handguard's 24 ribs",
    ("GunsOfTienPost93.AN94", "bottom"): "not a rail: the lower handguard's grooves",
    ("GunsOfTienPost93.F2000GL", "bottom"): "the LG1's bracket: its side strips take nothing on the real gun's kit either",
    ("GunsOfTienPost93.A91M", "bottom"): "not a rail: the handguard's 10 ribs",
    ("GunsOfTienPost93.VECTORCRB", "bottom"): "the receiver's bottom rail: one foregrip slot, on the handguard's rail",
    ("GunsOfTienPost93.AR57", "top"): "the front riser's short rail, under the folding front sight",
}


def components(verts, polys):
    parent = list(range(len(verts)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for p in polys:
        a = find(p[0])
        for v in p[1:]:
            b = find(v)
            if a != b:
                parent[b] = a
    groups = {}
    for p in polys:
        groups.setdefault(find(p[0]), set()).update(p)
    for vs in groups.values():
        pts = [verts[i] for i in vs]
        lo = [min(v[k] for v in pts) for k in range(3)]
        hi = [max(v[k] for v in pts) for k in range(3)]
        yield lo, hi


def rows(model):
    verts, polys = mesh_of(model)
    blocks = {}
    for lo, hi in components(verts, polys):
        d = [hi[k] - lo[k] for k in range(3)]
        if max(d) > 0.03 or min(d) < 0.0002:
            continue
        c = [(hi[k] + lo[k]) / 2 for k in range(3)]
        key = tuple(round(x / 0.0003) for x in d) + (round(c[0] / 0.001), round(c[2] / 0.001))
        blocks.setdefault(key, []).append((c, lo, hi))
    out = []
    for key, bl in blocks.items():
        if len(bl) < 4:
            continue
        ys = sorted(b[0][1] for b in bl)
        gaps = [b - a for a, b in zip(ys, ys[1:])]
        pitch = statistics.median(gaps)
        if not 0.0018 <= pitch <= 0.0075 or max(gaps) > pitch * 1.6:
            continue
        cx = statistics.mean(b[0][0] for b in bl)
        cz = statistics.mean(b[0][2] for b in bl)
        out.append(dict(n=len(bl), x=cx, z=cz, y0=min(b[1][1] for b in bl), y1=max(b[2][1] for b in bl)))
    # one rail can show as two rows (teeth and their slots, or a row split by a gap): merge rows on the same line
    out.sort(key=lambda r: (round(r["x"], 2), round(r["z"], 2), r["y0"]))
    merged = []
    for r in out:
        m = next((m for m in merged if abs(m["x"] - r["x"]) < 0.004 and abs(m["z"] - r["z"]) < 0.004
                  and r["y0"] <= m["y1"] + 0.01 and m["y0"] <= r["y1"] + 0.01), None)
        if m:
            m.update(n=m["n"] + r["n"], y0=min(m["y0"], r["y0"]), y1=max(m["y1"], r["y1"]))
        else:
            merged.append(r)
    return merged


def side(model, r):
    att = models[model]["att"]
    bore = (att.get("canon") or att.get("muzzle") or ([0, 0, 0],))[0]
    dx, dz = r["x"] - bore[0], r["z"] - bore[2]
    if abs(dz) >= abs(dx):
        return "top" if dz > 0 else "bottom"
    return "left" if dx > 0 else "right"


lines, flagged = [], 0
for full in sorted(f for f in items if f.startswith(OURS)):
    it = items[full]
    sprite = it["sprite"]
    if sprite not in models or not models[sprite]["mesh"]:
        continue
    bodies = [sprite] + sorted(m for m in models if m.startswith(sprite + "_") and models[m]["mesh"]
                               and len(models[m]["att"]) >= 3)
    for body in bodies:
        try:
            found = rows(body)
        except KeyError:
            continue
        att = models[body]["att"]
        used_pts = {}
        for part, _pm, _self, parent in it["parts"]:
            if parent in att and parent.startswith(RAIL_POINTS):
                used_pts.setdefault(parent, []).append(part.split(".")[-1])
        head = "== %s (%s)" % (full, body)
        if not found:
            lines.append(head + ": no tooth rows found (teeth welded, or no rails)")
            continue
        lines.append(head)
        for r in found:
            pts = sorted(pt for pt in used_pts
                         if ((att[pt][0][0] - r["x"]) ** 2 + (att[pt][0][2] - r["z"]) ** 2) ** 0.5 < 0.02
                         and r["y0"] - 0.03 <= att[pt][0][1] <= r["y1"] + 0.03
                         and not (abs(r["x"]) < 0.001 and pt.endswith(("_left", "_right"))))
            users = {p for pt in pts for p in used_pts[pt]}
            known = next((why for (pre, s), why in KNOWN.items() if body.startswith(pre) and s == side(body, r)), None)
            if users:
                tag = "used at %s (%d parts)" % ("/".join(pts), len(users))
            elif known:
                tag = "unused, known: " + known
            else:
                tag = "<- UNUSED"
                flagged += 1
            lines.append("  %-6s %2d teeth  x %+.4f z %+.4f  y %+.4f..%+.4f  %s" % (
                side(body, r), r["n"], r["x"], r["z"], r["y0"], r["y1"], tag))

out = sys.argv[sys.argv.index("--") + 1]
open(out, "w").write("\n".join(lines) + "\n")
print("rail_audit: %d unused rail rows -> %s" % (flagged, out))
