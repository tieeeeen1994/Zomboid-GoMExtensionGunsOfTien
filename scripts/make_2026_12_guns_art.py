#!/usr/bin/env python3
"""Inventory icons of the guns added on 2026-12-02 (user: "m3 grease gun, ac-556, Makarov PM and Colt 635"), all in the
main mod (Python 3 + Pillow).

    py scripts/make_2026_12_guns_art.py [--sheet OUT.png]

32x32 RGBA icons (M/textures/item_GunsOfTien_<name>.png) drawn with make_mp7_art.py's renderer from the exported FBX
files and textures, with the cameras and lights fitted on GoM's own icons: the pistol and its magazine as the TT-33's
(fiveseven_icon_cameras.json "pistol" / "pistol_magazine"), the rifles with the SCARs' camera (scar_icon_cameras.json "rifle"). --sheet writes them at 8x beside GoM's closest icons.
"""

import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
sys.dont_write_bytecode = True
import make_mp7_art as A                   # noqa: E402
import make_fiveseven_art as F             # noqa: E402

MEDIA = os.path.join(A.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
ICONS = os.path.join(MEDIA, "textures")
FIRE = os.path.join(MEDIA, "models_X/weapons/firearms")
MAGS = os.path.join(MEDIA, "models_X/weapons/magazines")


def tex(name):
    return A.img(os.path.join(TEX, name + ".png"))


def scenes():
    """name -> (camera json, kind, [(tris, texture index)], [textures])"""
    pistol = json.load(open(F.CAMERAS_JSON))
    out = {}
    gun, mags = os.path.join(FIRE, "GunsOfTien_MAKAROV.fbx"), os.path.join(MAGS, "GunsOfTien_MAKAROV_magazines.fbx")
    mag = "9x18Magazine8_MAKAROV"
    out["MAKAROV"] = (pistol, "pistol", [(A.load_game(gun, "MAKAROV_BODY"), 0), (A.load_game(gun, "MAKAROV_SLIDE"), 0),
                                         (A.load_game(mags, mag), 1)], [tex("MAKAROV"), tex(mag)])
    out[mag] = (pistol, "pistol_magazine", [(A.load_game(mags, mag), 0)], [tex(mag)])
    # the Colt 635: GoM's XM177 parts at its points, the Uzi 32, the SCARs' rifle camera (fitted on GoM's M4A1)
    rifle = json.load(open(os.path.join(HERE, "post93/scar_icon_cameras.json")))
    pts = json.load(open(os.path.join(HERE, "colt635_points.json")))
    xm = os.path.join(A.G, "models_X/weapons/firearms/XM177.fbx")
    ar = os.path.join(A.G, "models_X/weapons/firearms/AR15.fbx")
    xtex = A.img(os.path.join(A.G, "textures/weapons/firearms/assault_rifles/XM177.png"))
    artex = A.img(os.path.join(A.G, "textures/weapons/firearms/assault_rifles/AR15.png"))
    uzi = os.path.join(MAGS, "GunsOfTien_UZI_magazines.fbx")
    out["COLT635"] = (rifle, "rifle", [(A.load_game(os.path.join(FIRE, "GunsOfTien_COLT635.fbx"), "COLT635_BODY"), 0),
                                       (A.load_game(xm, "XM177_BOLT"), 0), (A.load_game(xm, "XM177_STOCK"), 0),
                                       (A.load_game(ar, "AR15_CHARGING_HANDLE"), 1),
                                       (A.attach(A.load_game(uzi, "9x19Magazine32_UZI"), pts["magazine"]), 2)],
                      [xtex, artex, tex("9x19Magazine32_UZI")])
    # the AC-556: GoM's Mini-14 bolt and 30 at its points, the same camera
    pts = json.load(open(os.path.join(HERE, "ac556_points.json")))
    mini = os.path.join(A.G, "models_X/weapons/firearms/MINI_14.fbx")
    mtex = A.img(os.path.join(A.G, "textures/weapons/firearms/semi_rifles/MINI_14.png"))
    m30 = A.load_game(os.path.join(A.G, "models_X/weapons/magazines/semi_rifles.fbx"), "223Magazine30_Mini14")
    out["AC556"] = (rifle, "rifle", [(A.load_game(os.path.join(FIRE, "GunsOfTien_AC556.fbx"), "AC556_BODY"), 0),
                                     (A.load_game(mini, "MINI_14_BOLT"), 0), (A.attach(m30, pts["magazine"]), 1)],
                    [mtex, A.img(os.path.join(A.G, "textures/weapons/magazines/semi_rifles/223Magazine30_Mini14.png"))])
    # the M3: its stock out, its own 30, the same camera; the magazine as the PPSh-41's box (the SCARs' magazine
    # camera, the rifle's light)
    pts = json.load(open(os.path.join(HERE, "m3_points.json")))
    m3 = os.path.join(FIRE, "GunsOfTien_M3.fbx")
    m3mags = os.path.join(MAGS, "GunsOfTien_M3_magazines.fbx")
    mag = "45Magazine30_M3"
    out["M3"] = (rifle, "rifle", [(A.load_game(m3, "M3_BODY"), 0), (A.load_game(m3, "M3_STOCK"), 0),
                                  (A.attach(A.load_game(m3mags, mag), pts["magazine"]), 1)], [tex("M3"), tex(mag)])
    out[mag] = ({"m": {"camera": rifle["rifle_magazine"]["camera"], "light": rifle["rifle"]["light"]}}, "m",
                [(A.load_game(m3mags, mag), 0)], [tex(mag)])
    # the Galils (2026-12-02): stock out, the 35, the ARM's bipod folded, the M3's cameras; the magazines as the M3's
    pts = json.load(open(os.path.join(HERE, "galil_points.json")))
    gfbx = os.path.join(FIRE, "GunsOfTien_GALIL.fbx")
    gmags = os.path.join(MAGS, "GunsOfTien_GALIL_magazines.fbx")
    m35 = "556x45Magazine35_GALIL"
    for gun in ("GALIL_ARM", "GALIL_SAR"):
        objs = [(A.load_game(gfbx, gun + "_BODY"), 0), (A.load_game(gfbx, "GALIL_BOLT"), 0),
                (A.attach(A.load_game(gfbx, "GALIL_STOCK"), pts[gun]["stock"]), 0),
                (A.attach(A.load_game(gmags, m35), pts[gun]["magazine"]), 1)]
        if gun == "GALIL_ARM":
            objs.append((A.load_game(gfbx, "GALIL_BIPOD_FOLDED"), 0))
        out[gun] = (rifle, "rifle", objs, [tex("GALIL"), tex(m35)])
    for mag in (m35, "556x45Magazine50_GALIL"):
        out[mag] = ({"m": {"camera": rifle["rifle_magazine"]["camera"], "light": rifle["rifle"]["light"]}}, "m",
                    [(A.load_game(gmags, mag), 0)], [tex(m35)])
    # the PKM (2026-12-02): its box, the bipod folded, the M249's lmg camera; the box on the M249's box camera
    lmg = json.load(open(os.path.join(HERE, "m249_icon_cameras.json")))
    pts = json.load(open(os.path.join(HERE, "pkm_points.json")))
    pfbx = os.path.join(FIRE, "GunsOfTien_PKM.fbx")
    pbox = os.path.join(MAGS, "GunsOfTien_PKM_box.fbx")
    box = "762x54Box100_PKM"
    out["PKM"] = (lmg, "lmg", [(A.load_game(pfbx, "PKM_BODY"), 0), (A.load_game(pfbx, "PKM_BIPOD_FOLDED"), 0),
                               (A.attach(A.load_game(pbox, box), pts["magazine"]), 1)]
                  + [(A.load_game(pbox, "762x54_PKM_%d" % i), 1) for i in range(1, 10)], [tex("PKM"), tex(box)])
    out[box] = (lmg, "box", [(A.load_game(pbox, box), 0)], [tex(box)])
    # the Kiparis (2026-12-02): as the Skorpion's icons (make_skorpion_art.py): the MP7 cameras, stock folded, its 20,
    # turned back upright (it is modelled turned over, held like a pistol)
    mp7 = json.load(open(A.CAMERAS_JSON))
    pts = json.load(open(os.path.join(HERE, "kiparis_points.json")))
    kfbx = os.path.join(FIRE, "GunsOfTien_KIPARIS.fbx")
    kmags = os.path.join(MAGS, "GunsOfTien_KIPARIS_magazines.fbx")
    k20 = "9x18Magazine20_KIPARIS"
    up = {"offset": [0.0, 0.0, 0.0], "rotate": [0.0, 180.0, 0.0]}
    objs = [(A.load_game(kfbx, n), 0) for n in ("KIPARIS_BODY", "KIPARIS_BOLT", "KIPARIS_STOCK_FOLDED")]
    objs.append((A.attach(A.load_game(kmags, k20), pts["magazine"]), 1))
    out["KIPARIS"] = (mp7, "gun", [(A.attach(t, up), i) for t, i in objs], [tex("KIPARIS"), tex(k20)])
    for mag in (k20, "9x18Magazine30_KIPARIS"):
        out[mag] = (mp7, "magazine", [(A.load_game(kmags, mag), 0)], [tex(k20)])
    return out


def make_icons():
    made = {}
    for name, (fitted, kind, objs, texes) in scenes().items():
        icon = A.shade(objs, texes, dict(fitted[kind]["camera"]), fitted[kind]["light"])
        icon.save(os.path.join(ICONS, "item_GunsOfTien_%s.png" % name))
        made[name] = icon
    return made


def sheet(made, out):
    gom = [os.path.join(A.G, "textures", "Item_%s.png" % n) for n in ("GLOCK17", "M1911", "MP5", "MINI_14", "THOMPSON")]
    icons = [Image.open(p).convert("RGBA") for p in gom if os.path.exists(p)] + list(made.values())
    s = Image.new("RGBA", (len(icons) * 272, 272), (214, 214, 214, 255))
    for i, im in enumerate(icons):
        big = im.resize((256, 256), Image.NEAREST)
        s.paste(big, (i * 272 + 8, 8), big)
    s.save(out)


if __name__ == "__main__":
    made = make_icons()
    if "--sheet" in sys.argv:
        sheet(made, sys.argv[sys.argv.index("--sheet") + 1])
    print("icons:", ", ".join(made))
