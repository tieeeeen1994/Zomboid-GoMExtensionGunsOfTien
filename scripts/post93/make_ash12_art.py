#!/usr/bin/env python3
"""ASh-12 inventory icons (Python 3 + Pillow), make_9a91_art.py's way.

    py scripts/post93/make_ash12_art.py

Icons (32x32 RGBA, textures/item_GunsOfTienPost93_<name>.png) rendered from the FBX files build_ash12.py exported, with
make_mp7_art.py's renderer: the gun (handle on, the 20 in) on the SCARs' rifle camera and light (scar_icon_cameras.json,
fitted on GoM's item_M4A1.png), lit a third brighter as the 9A-91's (blued black all over); the magazines on
make_aug_art.py's magazine camera; the cans, the brake and the mount device (a 31 mm collar, a flat square on the
mount camera) on the MP7's suppressor camera (mp7_icon_cameras.json).
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True
import make_mp7_art as A                   # noqa: E402
import make_aug_art as AUG                 # noqa: E402

MEDIA = os.path.join(A.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
ICONS = os.path.join(MEDIA, "textures")
PTS = json.load(open(os.path.join(HERE, "ash12_points.json")))
FBX_GUN = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_ASH12.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_ASH12_magazines.fbx")
FBX_PARTS = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_ASH12_parts.fbx")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/ASH12.png")
PTEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/ASH12_parts.png")
MAGS = ["127x55Magazine20_ASH12", "127x55Magazine10_ASH12"]
PARTS = [("ASH12_Suppressor", "suppressor"), ("ASH12_Suppressor_Long", "suppressor"),
         ("ASH12_Muzzle_Brake", "suppressor"), ("ASH12_Muzzle_Mount_Device", "suppressor")]


def make_icons():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    mp7 = json.load(open(os.path.join(HERE, "mp7_icon_cameras.json")))
    gun_light = dict(rifle["light"], coef=[[a * 1.35, b * 1.35] for a, b in rifle["light"]["coef"]])
    made = {}
    mag = A.attach(A.load_game(FBX_MAGS, MAGS[0]), PTS["ASH12"]["magazine"])
    objs = [(A.load_game(FBX_GUN, n), 0) for n in ("ASH12_BODY", "ASH12_BOLT")] + [(mag, 1)]
    made["ASH12"] = A.shade(objs, [A.img(TEX), A.img(PTEX)], dict(rifle["camera"]), gun_light)
    objs = {m: [(A.load_game(FBX_MAGS, m), 0)] for m in MAGS}
    cams = AUG.mag_cameras(objs)
    light = dict(rifle["light"], coef=[[a * 1.15, b * 1.15] for a, b in rifle["light"]["coef"]])
    for m in MAGS:
        made[m] = A.shade(objs[m], [A.img(PTEX)], cams[m], light)
    for n, kind in PARTS:
        made[n] = A.shade([(A.load_game(FBX_PARTS, n), 0)], [A.img(PTEX)], dict(mp7[kind]["camera"]),
                          mp7[kind]["light"])
    for n, im in made.items():
        im.save(os.path.join(ICONS, "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size)
    return made


if __name__ == "__main__":
    make_icons()
