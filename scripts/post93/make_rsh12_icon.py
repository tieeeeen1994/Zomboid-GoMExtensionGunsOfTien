"""RSh-12 / RSh-12M inventory icons (32 x 32 RGBA, textures/item_GunsOfTienPost93_<name>.png): the FBX files
build_rsh12.py exported, each gun (body, cylinder closed, hammer down) on the Five-seveN's pistol camera and light
(fiveseven_icon_cameras.json, fitted on GoM's pistols, as make_deagle_auto_art.py), the moon clip on its pistol magazine
camera.

    python -I scripts/post93/make_rsh12_icon.py [OUT.png]     (OUT: an 8x sheet for review)
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
sys.dont_write_bytecode = True
import make_mp7_art as A                   # noqa: E402
from PIL import Image                      # noqa: E402

MEDIA = os.path.normpath(os.path.join(HERE, "..", "..", "Contents/mods/GoMExtensionGunsOfTienPost93/42/media"))
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
CLIP = "127x55MoonClip5_RSH12"


def main():
    cams = json.load(open(os.path.join(HERE, "fiveseven_icon_cameras.json")))
    pistol = cams["pistol"]
    made = {}
    for gun, f in (("RSH12", "RSh12"), ("RSH12M", "RSh12M")):
        fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % f)
        objs = [(A.load_game(fbx, gun + n), 0) for n in ("_BODY", "_CYLINDER_READY", "_HAMMER_FIRED")]
        made[gun] = A.shade(objs, [A.img(os.path.join(TEX, f + ".png"))], dict(pistol["camera"], bbox=[0, 5, 32, 29]),
                            pistol["light"])
    clip = [(A.load_game(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_RSh12_clip.fbx"), CLIP), 0)]
    made[CLIP] = A.shade(clip, [A.img(os.path.join(TEX, CLIP + ".png"))], dict(cams["pistol_suppressor"]["camera"]),
                         cams["pistol_suppressor"]["light"])
    for n, im in made.items():
        im.save(os.path.join(MEDIA, "textures", "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size, im.getbbox())
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
