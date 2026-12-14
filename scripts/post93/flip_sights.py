"""Flip-up iron sights for a builder, and their folded states (Blender; user, 2026-12-14, on the M7s and M250s built
with their sights folded flat: "M250 should have an iron sight too. where is it?", "even the M7 doesn't have iron
sights").

The rule is CLAUDE.md "Iron sights under optics": a gun with flip-up sights shows them UP with no optic, the rear
folded under a red dot (`_RD`), both folded under a magnified scope (`_FD`), through Gunworks' ConditionalModel
(shared/GunsOfTienPost93/IronSights.lua). The body is built, unwrapped and painted with the sights up; each other
state is a copy of that mesh with the sight's leaf moved (same UVs, so it keeps its paint), build_sight_states.py's
way: `collapse` lays the leaf as a low block on its base, `turn` swings it about its hinge (a sight that folds
forward over the barrel).
"""
import bpy


def build(slab, La, face, top, kind, base=9.2, mat="black", length=15.0, leaf=1.0):
    """A sight on a rail whose mounting face is at H `face`: its base L La..La+length up to face + base, and its leaf
    (`leaf` times as thick along the gun) up to `top`: `front` = a post between two wings, `rear` = an aperture plate. slab(outline, half=, bevel=, res=,
    mat=, x0=) is the builder's. Returns the spec `fold` needs."""
    Lb, bt, c, t = La + length, face + base, La + length / 2.0, 1.7 * leaf
    slab([(La, face + 2.2), (La, bt - 1.5), (La + 2.5, bt), (Lb - 2.5, bt), (Lb, bt - 1.5), (Lb, face + 2.2)],
         half=7.0, bevel=0.8, res=0, mat=mat)
    if kind == "front":
        for side in (1, -1):
            slab([(c - 3.6, bt - 0.6), (c - 3.6, top - 4.0), (c - 2.0, top), (c + 2.0, top), (c + 3.6, top - 4.0),
                  (c + 3.6, bt - 0.6)], half=1.1, bevel=0.3, res=0, mat=mat, x0=side * 4.7)
        slab([(c - 1.0, bt - 0.6), (c - 1.0, top - 4.5), (c + 1.0, top - 4.5), (c + 1.0, bt - 0.6)], half=0.9,
             bevel=0.2, res=0, mat=mat)
        slab([(c - 3.6, bt - 0.6), (c - 3.6, bt + 5.0), (c + 3.6, bt + 5.0), (c + 3.6, bt - 0.6)], half=5.7,
             bevel=0.5, res=0, mat=mat)
    else:
        slab([(c - t, bt - 0.6), (c - t, top - 5.0), (c - 0.7, top), (c + 0.7, top), (c + t, top - 5.0),
              (c + t, bt - 0.6)], half=6.2, bevel=0.5, res=0, mat=mat)
    return {"L": (La - 0.6, Lb + 0.6), "above": bt + 0.15, "to": bt, "kind": "collapse", "aperture": (c, top - 7.0)}


def copy(ob, name):
    o = ob.copy()
    o.data = ob.data.copy()
    o.name = o.data.name = name
    bpy.context.scene.collection.objects.link(o)
    return o


def fold(ob, spec, K, L0, H0, half=9.0):
    """Fold one sight of `ob` (mesh data: x, y = (L0 - L) K, z = -(H - H0) K)."""
    La, Lb = spec["L"]
    for v in ob.data.vertices:
        L, H, x = L0 - v.co.y / K, H0 - v.co.z / K, v.co.x / K
        if not (La <= L <= Lb and H > spec["above"] and abs(x) <= half):
            continue
        if spec["kind"] == "collapse":
            H2, L2 = spec["to"] + (H - spec["to"]) * 0.035, L
        else:                                       # turn a quarter about the hinge, its top towards the muzzle
            hL, hH = spec["hinge"]
            L2, H2 = hL - (H - hH), hH + (L - hL)
        v.co.y, v.co.z = (L0 - L2) * K, -(H2 - H0) * K
    ob.data.update()


def states(body, specs, K, L0, H0):
    """body (sights up) -> [body, <name>_RD (rear folded), <name>_FD (both folded)]. specs = {"front": ..,
    "rear": ..}."""
    rd = copy(body, body.name + "_RD")
    fold(rd, specs["rear"], K, L0, H0)
    fd = copy(body, body.name + "_FD")
    fold(fd, specs["rear"], K, L0, H0)
    fold(fd, specs["front"], K, L0, H0)
    return [body, rd, fd]
