"""M250 / M250A1 inventory icons (32x32 RGBA, textures/item_GunsOfTienPost93_<name>.png), make_m7_icon.py's way: each
gun on the SCARs' rifle camera and light with its bolt handle, cover, bipod folded, stock pushed in and the 100-round
pouch; the two pouches on make_aug_art.py's magazine camera.

    python -I scripts/post93/make_m250_icon.py [OUT.png]     (OUT: an 8x sheet for review)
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
ALL = json.load(open(os.path.join(HERE, "m250_points.json")))
FBX_BOX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_M250_box.fbx")
BTEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/68x51Box_M250.png")
BOXES = ["68x51Box100_M250", "68x51Box50_M250"]


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    made = {}
    for gun in ("M250", "M250A1"):
        pts = ALL[gun]
        fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % gun)
        tex = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/%s.png" % gun)
        objs = [(A.load_game(fbx, gun + "_BODY"), 0), (A.load_game(fbx, gun + "_BOLT"), 0),
                (A.attach(A.load_game(fbx, gun + "_COVER"), pts["cover"]), 0),
                (A.attach(A.load_game(fbx, gun + "_BIPOD_FOLDED"), pts["bipod_folded"]), 0),
                (A.attach(A.load_game(fbx, gun + "_STOCK"), pts["stock_folded"]), 0),
                (A.attach(A.load_game(FBX_BOX, BOXES[0]), pts["box"]), 1)]
        made[gun] = A.shade(objs, [A.img(tex), A.img(BTEX)], dict(rifle["camera"]), rifle["light"])
    objs = {m: [(A.load_game(FBX_BOX, m), 0)] for m in BOXES}
    cams = AUG.mag_cameras(objs)
    for m in BOXES:
        made[m] = A.shade(objs[m], [A.img(BTEX)], cams[m], rifle["light"])
    for n, im in made.items():
        im.save(os.path.join(ICONS, "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size)
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
