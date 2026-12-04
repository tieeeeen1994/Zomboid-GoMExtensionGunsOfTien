"""AN-94 inventory icon (32x32 RGBA, textures/item_GunsOfTienPost93_AN94.png), make_9a91_art.py's way: the FBX
build_an94.py exported, on the SCARs' rifle camera and light (scar_icon_cameras.json, fitted on GoM's item_M4A1.png),
with the charging handle forward, the stock deployed (a found gun's) and GoM's AK-74 30 at our size in the well.

    py -I scripts/post93/make_an94_icon.py [OUT.png]     (OUT: a 8x copy for review)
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
FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_AN94.fbx")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/AN94.png")
GOM_MAG_FBX = os.path.join(A.G, "models_X/weapons/magazines/assault_rifles.fbx")
GOM_MAG_TEX = os.path.join(A.G, "textures/weapons/magazines/assault_rifles/545x39Magazine30.png")
MAG_SCALE = 0.9349                         # the main mod's 545x39Magazine30_Bakelite_GoT (models_rpk.txt)
PTS = json.load(open(os.path.join(HERE, "an94_points.json")))["AN94"]


def scaled(tris, k):
    return [(tuple(tuple(c * k for c in p) for p in ps), uv) for ps, uv in tris]


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    # blued and black polymer all over (as the 9A-91): lit a third brighter so it reads as GoM's AK icons do
    light = dict(rifle["light"], coef=[[a * 1.35, b * 1.35] for a, b in rifle["light"]["coef"]])
    mag = A.attach(scaled(A.load_game(GOM_MAG_FBX, "mag 545 bak new.smd"), MAG_SCALE), PTS["magazine"])
    objs = [(A.load_game(FBX, "AN94_BODY"), 0), (A.load_game(FBX, "AN94_BOLT"), 0),
            (A.attach(A.load_game(FBX, "AN94_STOCK"), PTS["stock"]), 0), (mag, 1)]
    icon = A.shade(objs, [A.img(TEX), A.img(GOM_MAG_TEX)], dict(rifle["camera"]), light)
    out = os.path.join(MEDIA, "textures/item_GunsOfTienPost93_AN94.png")
    icon.save(out)
    print(out)
    if len(sys.argv) > 1:
        icon.resize((256, 256), Image.NEAREST).save(sys.argv[1])


main()
