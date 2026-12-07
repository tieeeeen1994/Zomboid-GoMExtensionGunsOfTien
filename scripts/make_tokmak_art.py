#!/usr/bin/env python3
"""Inventory icons of the Sa vz. 26 / vz. 24, PM-63 RAK and APS Stechkin (2026-12-08), main mod (Python 3 + Pillow).

    py scripts/make_tokmak_art.py [--sheet OUT.png]

32x32 RGBA icons (M/textures/item_GunsOfTien_<name>.png), drawn as make_2026_12_guns_art.py draws its guns (the same
renderer, cameras and lights): the Sa guns on the SCARs' rifle camera with their magazine on its magazine camera
(the M3's way), the PM-63 as the Kiparis (the MP7 cameras, stock in, foregrip up, its 15), the APS as the Makarov
(the pistol cameras), its holster-stock on the MP7 gun camera. The submachine guns are modelled turned over (held
like a pistol) and are turned back upright here. --sheet writes them at 8x beside GoM's closest icons.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import make_2026_12_guns_art as B          # noqa: E402
A, F, tex, FIRE, MAGS = B.A, B.F, B.tex, B.FIRE, B.MAGS
PARTS = os.path.join(B.MEDIA, "models_X/weapons/parts")
UP = {"offset": [0.0, 0.0, 0.0], "rotate": [0.0, 180.0, 0.0]}


def scenes():
    out = {}
    rifle = json.load(open(os.path.join(HERE, "post93/scar_icon_cameras.json")))
    mp7 = json.load(open(A.CAMERAS_JSON))
    pistol = json.load(open(F.CAMERAS_JSON))
    rmag = {"m": {"camera": rifle["rifle_magazine"]["camera"], "light": rifle["rifle"]["light"]}}
    # the Sa guns: the vz. 26 with its stock open (it reads as itself), the vz. 24's wood is its body
    pts = json.load(open(os.path.join(HERE, "sa26_points.json")))
    sfbx, smags, m32 = os.path.join(FIRE, "GunsOfTien_SA26.fbx"), os.path.join(MAGS, "GunsOfTien_SA26_magazines.fbx"), "762x25Magazine32_SA26"
    mag = (A.attach(A.load_game(smags, m32), pts["magazine"]), 1)
    objs = [(A.load_game(sfbx, n), 0) for n in ("SA26_BODY", "SA26_BOLT", "SA26_STOCK_DEPLOYED")] + [mag]
    out["SA26"] = (rifle, "rifle", [(A.attach(t, UP), i) for t, i in objs], [tex("SA26"), tex(m32)])
    objs = [(A.load_game(os.path.join(FIRE, "GunsOfTien_SA24.fbx"), "SA24_BODY"), 0), (A.load_game(sfbx, "SA26_BOLT"), 2), mag]
    out["SA24"] = (rifle, "rifle", [(A.attach(t, UP), i) for t, i in objs], [tex("SA24"), tex(m32), tex("SA26")])
    out[m32] = (rmag, "m", [(A.load_game(smags, m32), 0)], [tex(m32)])
    # the PM-63
    pts = json.load(open(os.path.join(HERE, "pm63_points.json")))
    pfbx, pmags, m15 = os.path.join(FIRE, "GunsOfTien_PM63.fbx"), os.path.join(MAGS, "GunsOfTien_PM63_magazines.fbx"), "9x18Magazine15_PM63"
    objs = [(A.load_game(pfbx, n), 0) for n in ("PM63_BODY", "PM63_SLIDE", "PM63_FOLDED")]
    objs.append((A.attach(A.load_game(pmags, m15), pts["magazine"]), 1))
    out["PM63"] = (mp7, "gun", [(A.attach(t, UP), i) for t, i in objs], [tex("PM63"), tex(m15)])
    for m in (m15, "9x18Magazine25_PM63"):
        out[m] = (mp7, "magazine", [(A.load_game(pmags, m), 0)], [tex(m15)])
    # the APS and its holster-stock
    afbx, amags, m20 = os.path.join(FIRE, "GunsOfTien_APS.fbx"), os.path.join(MAGS, "GunsOfTien_APS_magazines.fbx"), "9x18Magazine20_APS"
    out["APS"] = (pistol, "pistol", [(A.load_game(afbx, "APS_BODY"), 0), (A.load_game(afbx, "APS_SLIDE"), 0),
                                     (A.load_game(amags, m20), 1)], [tex("APS"), tex(m20)])
    out[m20] = (pistol, "pistol_magazine", [(A.load_game(amags, m20), 0)], [tex(m20)])
    stock = A.load_game(os.path.join(PARTS, "GunsOfTien_APS_Stock.fbx"), "APS_STOCK")
    out["APS_Holster_Stock"] = (mp7, "gun", [(A.attach(stock, {"offset": [0.0, 0.10, -0.03], "rotate": [0.0, 0.0, 0.0]}), 0)],
                                [tex("APS_Stock")])
    return out


if __name__ == "__main__":
    B.scenes = scenes
    made = B.make_icons()
    if "--sheet" in sys.argv:
        B.sheet(made, sys.argv[sys.argv.index("--sheet") + 1])
    print("icons:", ", ".join(made))
