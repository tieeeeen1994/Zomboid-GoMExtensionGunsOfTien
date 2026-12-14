"""M7 / M8 inventory icons (32x32 RGBA, textures/item_GunsOfTienPost93_<name>.png), make_ash12_art.py's way: the FBX
files build_m7.py exported, each gun on the SCARs' rifle camera and light (scar_icon_cameras.json, fitted on GoM's
item_M4A1.png) with its bolt, handle, the 20-round magazine and (the M7) its stock out; the magazines on
make_aug_art.py's magazine camera; the two cans and the mount device on the MP7's suppressor camera.

    python -I scripts/post93/make_m7_icon.py [OUT.png]     (OUT: an 8x sheet for review)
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
ALL = json.load(open(os.path.join(HERE, "m7_points.json")))
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M7_magazines.fbx")
FBX_PARTS = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_M7_parts.fbx")
PTEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/M7_parts.png")
MAGS = ["68x51Magazine20_M7", "68x51Magazine25_M7"]
PARTS = ["SLX68_Suppressor", "SLX68_Suppressor_Short", "68x51_Muzzle_Mount_Device"]


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    mp7 = json.load(open(os.path.join(HERE, "mp7_icon_cameras.json")))
    made = {}
    for gun in ("M7", "M8"):
        pts = ALL[gun]
        fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % gun)
        tex = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/%s.png" % gun)
        objs = [(A.load_game(fbx, gun + "_BODY"), 0), (A.load_game(fbx, gun + "_BOLT"), 0),
                (A.load_game(fbx, gun + "_CHARGING_HANDLE"), 0),
                (A.attach(A.load_game(FBX_MAGS, MAGS[0]), pts["magazine"]), 1)]
        if "stock" in pts:
            objs.append((A.attach(A.load_game(fbx, gun + "_STOCK"), pts["stock"]), 0))
        made[gun] = A.shade(objs, [A.img(tex), A.img(PTEX)], dict(rifle["camera"]), rifle["light"])
    objs = {m: [(A.load_game(FBX_MAGS, m), 0)] for m in MAGS}
    cams = AUG.mag_cameras(objs)
    for m in MAGS:
        made[m] = A.shade(objs[m], [A.img(PTEX)], cams[m], rifle["light"])
    for n in PARTS:
        made[n] = A.shade([(A.load_game(FBX_PARTS, n), 0)], [A.img(PTEX)], dict(mp7["suppressor"]["camera"]),
                          mp7["suppressor"]["light"])
    for n, im in made.items():
        im.save(os.path.join(ICONS, "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size)
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
