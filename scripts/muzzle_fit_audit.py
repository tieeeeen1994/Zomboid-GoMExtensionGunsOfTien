"""
Is every muzzle part visible on every gun that takes it? (Blender 5.2, headless)

    py scripts/attachment_audit.py --muzzle-lines <lines.json> > <audit.md>
    blender -b --factory-startup -P scripts/muzzle_fit_audit.py -- <lines.json> [<out.json>] [--wide] [--render <dir> GUN:PART ...]

Found 2026-12-01 from a check render: a real-size muzzle device of ours (r ~0.006-0.009 game units, 0.026-0.053 long)
fitted on a mount device drawn as a sleeve of the same size or bigger sits inside it: invisible. A muzzle part and its
mount both hang at the gun's `canon` point and run along +Y, so a part shows only where it is wider than what is
around it, or reaches past its front.

Per gun and per muzzle device or can (PartType Canon) with each mount it can be fitted on (attachment_audit.py's
lines: the model each part is really drawn with on that gun, after every mod's Lua), from the meshes as the engine
draws them (scale_audit.py's parser: node transform x model script scale): radius (largest distance from the Y
axis) and front (largest y) of the part, of the mount, and of the gun's own mesh ahead of `canon` within GUN_R of its
axis (a flash hider or barrel end modelled into the gun, which a fitted part should cover).
    HIDDEN   no wider than the mount (or the gun's own muzzle) and no longer: nothing of it shows
    TIP      no wider but longer: only what reaches past shows (how much of its length is given)
    POKES    wider than the mount but shorter: the mount sticks out of the part's front (by how much is given)
    UPSIDE DOWN  a part with ports on top (muzzle_devices.py: the invented compensators, the Clark) whose ports face
             the gun's underside: guns held like a pistol are modelled turned over (TURNED), and a part at `canon`
             is drawn in the gun's frame, so such a gun needs the part's turned mesh
Exit code 1 when anything is reported.

`--render <dir> GUN:PART ...` (full types; PART fitted with its first mount) writes <dir>/<gun>__<part>.png: the
gun's muzzle end from the side and from three quarters, flat colours (gun grey, mount red, part green), so what shows
of each can be seen at a glance.
"""

import json
import math
import os
import sys

_src = open(__file__.replace("muzzle_fit_audit.py", "scale_audit.py")).read()
_src = _src[:_src.index("\nguns = {}")]
_g = {"__file__": __file__.replace("muzzle_fit_audit.py", "scale_audit.py"), "__name__": "scale_audit_parse"}
exec(compile(_src, "scale_audit.py", "exec"), _g)
models, mesh_of = _g["models"], _g["mesh_of"]

import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

ARGS = sys.argv[sys.argv.index("--") + 1:]
WIDE = "--wide" in ARGS                 # check renders framed for a long can (0.42 across instead of 0.22)
ARGS = [a for a in ARGS if a != "--wide"]
RENDER = ARGS[ARGS.index("--render") + 1:] if "--render" in ARGS else []
if RENDER:
    ARGS = ARGS[:ARGS.index("--render")]
data = json.load(open(ARGS[0]))
EPS = 0.0003                      # game units: a part this much wider or longer counts as showing
GUN_R = 0.013                     # the gun's own mesh this close to the canon axis counts as its muzzle
SHOWN_OK = 0.6                    # this share of a part's length clear of anything as wide is fine: a mount collar
                                  # at a can's rear, the barrel's threaded end inside a device
# Looked at and left (2026-12-01): GoM's AK-74 has its own brake modelled in (r 0.0093 x 0.0546 from canon), which
# covers a fitted AK-74 brake or booster: built-in devices stay cosmetic (CLAUDE.md "Real muzzle devices"). The MP7's
# receiver nose is within GUN_R of the bore, beside the barrel, not around the muzzle: its parts show (check render).
ACCEPTED = {("MarzGuns.AK74", "GunsOfTien.AK74_Muzzle_Brake"), ("MarzGuns.AK74", "GunsOfTien.AKS74U_Muzzle_Booster")}
ACCEPTED |= {("GunsOfTienPost93.MP7A%d" % n, "GunsOfTienPost93." + p) for n in (1, 2)
             for p in ("SF3P_Flash_Hider", "MP7_Suppressor")}
INVENTED6 = ("TB6_Muzzle_Brake", "TC6_Compensator", "TF6_Flash_Hider", "TS6_Suppressor")
ACCEPTED |= {("GunsOfTienPost93.MP7A%d" % n, "GunsOfTien." + p) for n in (1, 2) for p in INVENTED6}
# the TMP's front collar and the 9A-91's and VSK-94's muzzle nut stand round the first 18-20 of a 9mm class part
# (the real barrels' threads are inside them): it comes out of them, 35-48% of it clear
ACCEPTED |= {(g, "GunsOfTien." + p) for g in ("GunsOfTien.TMP", "GunsOfTienPost93.9A91", "GunsOfTienPost93.VSK94")
             for p in ("TB9_Muzzle_Brake", "TC9_Compensator", "TF9_Flash_Hider")}
# the invented small-bore parts behind the same modelled brake and booster (GoM's AK-74 and AKS-74U)
ACCEPTED |= {("MarzGuns." + g, "GunsOfTien." + p) for g in ("AK74", "AKS74U") for p in INVENTED6}
# looked at in --render pictures (2026-12-19) and left: GoM's MP5s draw both 9mm mounts as the three-lug adapter
# (Suppressors.lua), a collar round the first 17 mm of a part, the rest clear (39-47%); the M7 / M8 (own hider) and
# M250A1 (bipod collar within GUN_R) count gun parts beside the bore as their muzzle: every part shows whole
ACCEPTED |= {("MarzGuns." + g, "GunsOfTien." + p) for g in ("MP5", "MP5A2", "MP5K")
             for p in ("TB9_Muzzle_Brake", "TC9_Compensator", "TF9_Flash_Hider")}
ACCEPTED |= {("GunsOfTienPost93." + g, "GunsOfTien." + p) for g in ("M7", "M8")
             for p in ("TB30_Muzzle_Brake", "TC30_Compensator", "TF30_Flash_Hider")}
ACCEPTED |= {("GunsOfTienPost93.M250A1", "GunsOfTien." + p)
             for p in ("TBLMG_Muzzle_Brake", "TCLMG_Compensator", "TFLMG_Flash_Hider")}

sizes, own_cache = {}, {}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import muzzle_devices as MD  # noqa: E402
TOPPED = {MD.full_type(d) for d in MD.DEVICES
          if (d.get("shape") or [""])[0] == "comp" or d["node"].startswith("Clark_Compensator")}
side_cache = {}


def ports_up(model):
    """True when the model's ports are at +z: cut ports leave more vertices on their side of the bore."""
    if model not in side_cache:
        verts, _ = mesh_of(model)
        side_cache[model] = sum(1 for v in verts if v[2] > 0.0005) > sum(1 for v in verts if v[2] < -0.0005)
    return side_cache[model]


def size(model):
    """(radius, front) of a model in game units, as drawn at its origin along +Y."""
    if model not in sizes:
        verts, _ = mesh_of(model)
        sizes[model] = (max(math.hypot(v[0], v[2]) for v in verts), max(v[1] for v in verts))
    return sizes[model]


def canon_of(gun):
    """(sprite model, matrix of its `canon` point) or None: the script's point, or the one our Lua adds."""
    sprite = data["sprite"].get(gun)
    if not sprite:
        return None
    sprite = sprite if "." in sprite else gun.split(".")[0] + "." + sprite
    if sprite not in models:
        return None
    added = data.get("points", {}).get(sprite, {}).get("canon")
    if added:
        offset, rotate = added, (0.0, 0.0, 0.0)
    elif "canon" in models[sprite]["att"]:
        offset, rotate, _ = models[sprite]["att"]["canon"]
    else:
        return None
    rx, ry, rz = (math.radians(a) for a in rotate)
    return sprite, (Matrix.Translation(Vector(offset)) @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Rotation(ry, 4, 'Y')
                    @ Matrix.Rotation(rz, 4, 'Z'))


def own(gun):
    """(radius, front) of the gun's own mesh ahead of its canon point near its axis, (0, 0) when there is none."""
    if gun not in own_cache:
        own_cache[gun] = (0.0, 0.0)
        c = canon_of(gun)
        if c:
            inv = c[1].inverted()
            pts = [inv @ Vector(v) for v in mesh_of(c[0])[0]]
            near = [p for p in pts if p.y > 0.0015 and math.hypot(p.x, p.z) <= GUN_R]
            if near:
                own_cache[gun] = (max(math.hypot(p.x, p.z) for p in near), max(p.y for p in near))
    return own_cache[gun]


rows, bad = [], 0
for gun, parts in sorted(data["lines"].items()):
    for part, p in sorted(parts.items()):
        if p["kind"] != "Canon":
            continue
        for mount in p["mounts"]:
            if mount not in parts:
                continue
            pr, pf = size(p["model"])
            mr, mf = size(parts[mount]["model"])
            gr, gf = own(gun)
            # how far along the part something at least as wide covers it: the mount, the gun's own end
            cover = max(mf if pr <= mr + EPS else 0.0, gf if pr <= gr + EPS else 0.0)
            shown = max(0.0, pf - cover) / pf
            if cover == 0.0:
                verdict = "ok" if pf > mf - EPS else "POKES %.4f" % (mf - pf)
            elif shown >= SHOWN_OK:
                verdict = "ok"                                   # a collar or the barrel's end inside its rear
            elif pf > cover + EPS:
                verdict = "TIP %d%%" % round(100 * shown)
            else:
                verdict = "HIDDEN"
            if verdict != "ok" and (gun, part) in ACCEPTED:
                verdict = "ok"
            if part in TOPPED and ports_up(p["model"]) != (gun not in MD.TURNED):
                verdict = "UPSIDE DOWN"
            bad += verdict != "ok"
            rows.append(dict(gun=gun, part=part, mount=mount, verdict=verdict, part_model=p["model"],
                             part_r=round(pr, 4), part_front=round(pf, 4), mount_model=parts[mount]["model"],
                             mount_r=round(mr, 4), mount_front=round(mf, 4), gun_r=round(gr, 4), gun_front=round(gf, 4)))

print("\n== muzzle fit: %d gun / part / mount cases, %d not showing in full ==" % (len(rows), bad))
for r in rows:
    if r["verdict"] != "ok":
        print("FIT %-9s %-30s %-24s on %-28s part %.4f x %.4f | mount %.4f x %.4f (%s) | gun's own %.4f x %.4f" % (
            r["verdict"], r["gun"], r["part"].split(".", 1)[1], r["mount"].split(".", 1)[1], r["part_r"],
            r["part_front"], r["mount_r"], r["mount_front"], r["mount_model"].split(".", 1)[1], r["gun_r"], r["gun_front"]))
if len(ARGS) > 1:
    json.dump(rows, open(ARGS[1], "w"), indent=1)


# ---------------------------------------------------------------------------------------------------------------
# Check renders
# ---------------------------------------------------------------------------------------------------------------
def mesh_object(name, model, matrix, colour):
    verts, polys = mesh_of(model)
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(matrix @ Vector(v)) for v in verts], [], polys)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.color = colour
    return ob


def render(out, gun, part):
    lines = data["lines"][gun]
    mount = next((m for m in lines[part]["mounts"] if m in lines), None)
    sprite, canon = canon_of(gun)
    geo = [(sprite, Matrix.Identity(4), (0.55, 0.55, 0.55, 1)), (lines[part]["model"], canon, (0.1, 0.75, 0.2, 1))]
    if mount:
        geo.append((lines[mount]["model"], canon, (0.9, 0.15, 0.1, 1)))
    built = [(m, mesh_of(m), x, c) for m, x, c in geo]          # mesh_of may reset the scene: load every file first
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'STUDIO'
    sc.display.shading.color_type = 'OBJECT'
    sc.display.shading.show_cavity = True
    sc.display.shading.show_backface_culling = False
    sc.render.film_transparent = False
    sc.world = bpy.data.worlds.new("w")
    sc.world.color = (1, 1, 1)
    sc.view_settings.view_transform = 'Standard'
    sc.render.resolution_x, sc.render.resolution_y = 900, 500
    for i, (m, _, x, c) in enumerate(built):
        mesh_object("o%d" % i, m, x, c)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = 0.42 if WIDE else 0.22
    cam.data.clip_end = 10.0
    sc.collection.objects.link(cam)
    sc.camera = cam
    centre = canon @ Vector((0.0, 0.09 if WIDE else 0.03, 0.0))
    name = "%s__%s" % (gun.split(".", 1)[1], part.split(".", 1)[1])
    for tag, view in (("side", (1.0, 0.0, 0.0)), ("quarter", (0.6, -0.65, -0.45))):
        d = Vector(view).normalized()
        cam.location = centre - d * 2.0
        cam.rotation_euler = d.to_track_quat('-Z', 'Z').to_euler()
        sc.render.filepath = os.path.join(out, "%s_%s.png" % (name, tag))
        bpy.ops.render.render(write_still=True)


if RENDER:
    os.makedirs(RENDER[0], exist_ok=True)
    for spec in RENDER[1:]:
        g, p = spec.split(":")
        render(RENDER[0], g, p)
sys.exit(1 if bad else 0)
