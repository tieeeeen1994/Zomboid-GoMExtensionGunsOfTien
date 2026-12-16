"""VKS inventory icons (32x32 RGBA, textures/item_GunsOfTienPost93_<name>.png), make_m7_icon.py's way: the FBX files
build_vks.py exported, the gun on the SCARs' rifle camera and light (scar_icon_cameras.json, fitted on GoM's
item_M4A1.png) with its handle, folded bipod and magazine (the long can makes it read smaller than a carbine, as GoM's
VSS); the magazine on make_aug_art.py's magazine camera. Since the can comes off (2026-12-16) the gun is drawn with it
(found guns mostly carry it; the VKS reads as itself only with it) and the can alone on the MP7 suppressor camera.

    python -I scripts/post93/make_vks_icon.py [OUT.png]     (OUT: an 8x sheet for review)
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
from PIL import Image                      # noqa: E402

MEDIA = os.path.join(A.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
ICONS = os.path.join(MEDIA, "textures")
PTS = json.load(open(os.path.join(HERE, "vks_points.json")))["VKS"]
FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_VKS.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_VKS_magazines.fbx")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/VKS.png")
MAG = "127x55Magazine5_VKS"


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    made = {}
    objs = [(A.load_game(FBX, "VKS_BODY"), 0), (A.load_game(FBX, "VKS_BOLT"), 0),
            (A.load_game(FBX, "VKS_BIPOD_FOLDED"), 0), (A.attach(A.load_game(FBX_MAGS, MAG), PTS["magazine"]), 0),
            (A.attach(A.load_game(FBX, "VKS_SUPPRESSOR"), PTS["canon"]), 0)]
    made["VKS"] = A.shade(objs, [A.img(TEX)], dict(rifle["camera"]), rifle["light"])
    sup = json.load(open(os.path.join(HERE, "mp7_icon_cameras.json")))["suppressor"]
    made["VKS_Suppressor"] = A.shade([(A.load_game(FBX, "VKS_SUPPRESSOR"), 0)], [A.img(TEX)], dict(sup["camera"]),
                                     sup["light"])
    objs = {MAG: [(A.load_game(FBX_MAGS, MAG), 0)]}
    made[MAG] = A.shade(objs[MAG], [A.img(TEX)], AUG.mag_cameras(objs)[MAG], rifle["light"])
    for n, im in made.items():
        im.save(os.path.join(ICONS, "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size)
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
