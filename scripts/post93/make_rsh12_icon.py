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


def brass(im):
    """The pistol magazine light leaves the cases dark olive (hue 60-70, value 0.2-0.3; the texture's brass is hue 40,
    value 0.7): turn those pixels back to brass and lift them (2026-12-16, the review's weak spot "the moon clip
    icon's brass reads olive"). The copper tips (hue 10-20) and the steel clip (grey) are left alone."""
    import colorsys
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            if a and s > 0.1 and 0.1 < h < 0.34:
                r, g, b = colorsys.hsv_to_rgb(0.11, 0.6, min(v * 2.1, 0.8))
                px[x, y] = (int(r * 255), int(g * 255), int(b * 255), a)
    return im


def main():
    cams = json.load(open(os.path.join(HERE, "fiveseven_icon_cameras.json")))
    pistol = cams["pistol"]
    made = {}
    for gun, f in (("RSH12", "RSh12"),):     # the RSH12M was dropped
        fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % f)
        objs = [(A.load_game(fbx, gun + n), 0) for n in ("_BODY", "_CYLINDER_READY", "_HAMMER_FIRED")]
        made[gun] = A.shade(objs, [A.img(os.path.join(TEX, f + ".png"))], dict(pistol["camera"], bbox=[0, 5, 32, 29]),
                            pistol["light"])
    clip = [(A.load_game(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_RSh12_clip.fbx"), CLIP), 0)]
    made[CLIP] = A.shade(clip, [A.img(os.path.join(TEX, CLIP + ".png"))], dict(cams["pistol_suppressor"]["camera"]),
                         cams["pistol_suppressor"]["light"])
    made[CLIP] = brass(made[CLIP])
    # the MTs-569 stock (2026-12-16): turned upright (it is exported upside down with the gun) and centred, on the MP7's
    # gun camera as make_tokmak_art.py draws the APS's holster-stock
    mp7 = json.load(open(os.path.join(HERE, "mp7_icon_cameras.json")))["gun"]
    stock = A.load_game(os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_RSh12_stock.fbx"), "RSH12_STOCK")
    made["RSH12_Stock"] = A.shade([(A.attach(stock, {"offset": [0.0, 0.092, -0.042], "rotate": [0.0, 180.0, 0.0]}), 0)],
                                  [A.img(os.path.join(TEX, "RSh12_Stock.png"))], dict(mp7["camera"]), mp7["light"])
    for n, im in made.items():
        im.save(os.path.join(MEDIA, "textures", "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size, im.getbbox())
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


if __name__ == "__main__":
    main()
