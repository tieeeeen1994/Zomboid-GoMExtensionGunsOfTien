"""Mk 14 Mod 0 inventory icon (32x32 RGBA, textures/item_GunsOfTienPost93_MK14.png), make_an94_icon.py's way: the FBX
build_mk14.py exported, on the SCARs' rifle camera and light (scar_icon_cameras.json, fitted on GoM's item_M4A1.png),
the bolt forward, the stock pushed in (a found gun's) and GoM's M14 magazine at the builder's scale in the well.

    python -I scripts/post93/make_mk14_icon.py [OUT.png]     (OUT: a 8x copy for review)
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True
import make_mp7_art as A                   # noqa: E402
from PIL import Image                      # noqa: E402

MEDIA = os.path.join(A.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_MK14.fbx")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/MK14.png")
GOM_MAG_FBX = os.path.join(A.G, "models_X/weapons/magazines/battle_rifles.fbx")
GOM_MAG_TEX = os.path.join(A.G, "textures/weapons/magazines/battle_rifles/762x51Magazine20_M14.png")
ALL = json.load(open(os.path.join(HERE, "mk14_points.json")))
PTS, MAG_SCALE = ALL["MK14"], ALL["_extras"]["mag_scale"]


def scaled(tris, k):
    return [(tuple(tuple(c * k for c in p) for p in ps), uv) for ps, uv in tris]


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    # black anodised all over: lit a third brighter, as the AN-94's and 9A-91's icons
    light = dict(rifle["light"], coef=[[a * 1.35, b * 1.35] for a, b in rifle["light"]["coef"]])
    mag = A.attach(scaled(A.load_game(GOM_MAG_FBX, "762x51Magazine20_M14"), MAG_SCALE), PTS["magazine"])
    objs = [(A.load_game(FBX, "MK14_BODY"), 0), (A.load_game(FBX, "MK14_BOLT"), 0),
            (A.attach(A.load_game(FBX, "MK14_STOCK"), PTS["stock_folded"]), 0), (mag, 1)]
    icon = A.shade(objs, [A.img(TEX), A.img(GOM_MAG_TEX)], dict(rifle["camera"]), light)
    out = os.path.join(MEDIA, "textures/item_GunsOfTienPost93_MK14.png")
    icon.save(out)
    print(out)
    if len(sys.argv) > 1:
        icon.resize((256, 256), Image.NEAREST).save(sys.argv[1])


main()
