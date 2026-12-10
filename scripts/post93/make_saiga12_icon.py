"""Saiga-12K inventory icons (32x32 RGBA, textures/item_GunsOfTienPost93_<name>.png), make_ash12_art.py's way: the FBX
files build_saiga12.py exported, the gun on the SCARs' rifle camera and light (scar_icon_cameras.json, fitted on GoM's
item_M4A1.png), lit a third brighter as the AN-94's (black all over), the bolt forward, the stock deployed (a found
gun's) and the five round magazine in the well; the magazines on make_aug_art.py's magazine camera, the drum on the
MP7 drum's (mp7_icon_cameras.json, fitted on GoM's MP5 drum) with the magazines' light, as the SCAR-H's drum.

    python -I scripts/post93/make_saiga12_icon.py [OUT.png]     (OUT: an 8x sheet of the four for review)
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
PTS = json.load(open(os.path.join(HERE, "saiga12_points.json")))["SAIGA12"]
FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_SAIGA12.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_SAIGA12_magazines.fbx")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/SAIGA12.png")
PTEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/SAIGA12_parts.png")
DTEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/SAIGA12_drum.png")
MAGS = ["12GMagazine5_SAIGA12", "12GMagazine8_SAIGA12"]
DRUM = "12GMagazine20_SAIGA12"


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    light = dict(rifle["light"], coef=[[a * 1.35, b * 1.35] for a, b in rifle["light"]["coef"]])
    made = {}
    mag = A.attach(A.load_game(FBX_MAGS, MAGS[0]), PTS["magazine"])
    objs = [(A.load_game(FBX, "SAIGA12_BODY"), 0), (A.load_game(FBX, "SAIGA12_BOLT"), 0),
            (A.attach(A.load_game(FBX, "SAIGA12_STOCK"), PTS["stock"]), 0), (mag, 1)]
    made["SAIGA12"] = A.shade(objs, [A.img(TEX), A.img(PTEX)], dict(rifle["camera"]), light)
    objs = {m: [(A.load_game(FBX_MAGS, m), 0)] for m in MAGS}
    cams = AUG.mag_cameras(objs)
    mlight = dict(rifle["light"], coef=[[a * 1.25, b * 1.25] for a, b in rifle["light"]["coef"]])
    for m in MAGS:
        made[m] = A.shade(objs[m], [A.img(PTEX)], cams[m], mlight)
    drum_cam = json.load(open(os.path.join(HERE, "mp7_icon_cameras.json")))["drum"]["camera"]
    made[DRUM] = A.shade([(A.load_game(FBX_MAGS, DRUM), 0)], [A.img(DTEX)], dict(drum_cam), mlight)
    for n, im in made.items():
        im.save(os.path.join(ICONS, "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size)
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
