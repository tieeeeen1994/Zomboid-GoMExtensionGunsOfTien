"""Inventory icons of the SP101s and the 10/22s (user, 2026-12-22), their speedloaders and magazines (32 x 32 RGBA,
textures/item_<module>_<name>.png), as make_rsh12_icon.py (revolvers on the Five-seveN's pistol camera, loaders on its
suppressor camera) and make_2026_12_guns_art.py (rifles on the SCARs' rifle cameras).

    python -I scripts/make_2026_12_22_art.py [OUT.png]     (OUT: an 8x sheet for review)
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "post93"), HERE]
sys.dont_write_bytecode = True
import make_mp7_art as A                   # noqa: E402
from make_rsh12_icon import brass          # noqa: E402
from PIL import Image                      # noqa: E402

MODS = {"GunsOfTien": "GoMExtensionGunsOfTien", "GunsOfTienPost93": "GoMExtensionGunsOfTienPost93"}


def media(module, *path):
    return os.path.normpath(os.path.join(HERE, "..", "Contents/mods", MODS[module], "42/media", *path))


def tex(name, module="GunsOfTien"):
    return A.img(media(module, "textures/weapons", module, name + ".png"))


def node(file, name, module="GunsOfTien"):
    return A.load_game(media(module, "models_X/weapons", file + ".fbx"), name)


def scenes():
    """(module, name) -> (camera, light, [(tris, texture index)], [textures])"""
    pistol = json.load(open(os.path.join(HERE, "post93/fiveseven_icon_cameras.json")))
    rifle = json.load(open(os.path.join(HERE, "post93/scar_icon_cameras.json")))
    pts = json.load(open(os.path.join(HERE, "ruger1022_points.json")))
    cam, light = pistol["pistol"]["camera"], pistol["pistol"]["light"]
    out = {}
    for gun in ("SP101_2", "SP101_3", "SP101_22"):
        out["GunsOfTien", gun] = (dict(cam, bbox=[2, 5, 30, 28]), light,
                                  [(node("firearms/GunsOfTien_" + gun, gun + n), 0)
                                   for n in ("_BODY", "_CYLINDER_READY", "_HAMMER_FIRED")], [tex(gun)])
    cam, light = pistol["pistol_suppressor"]["camera"], pistol["pistol_suppressor"]["light"]
    for loader in ("38357SpeedLoader5_SP101", "22LRSpeedLoader6_SP101"):
        out["GunsOfTien", loader] = (cam, light, [(node("magazines/GunsOfTien_SP101_loaders", loader), 0)], [tex(loader)])
    light, mags = rifle["rifle"]["light"], "magazines/GunsOfTien_R1022_magazines"
    for gun in ("R1022", "R1022INTL"):
        f = "firearms/GunsOfTien_" + gun
        out["GunsOfTien", gun] = (rifle["rifle"]["camera"], light, [
            (node(f, gun + "_BODY"), 0), (node(f, gun + "_BOLT"), 0),
            (A.attach(node(mags, "22LRMagazine10_R1022"), pts[gun]["magazine"]), 1)], [tex(gun), tex("22LRMagazines_R1022")])
    cam = rifle["rifle_magazine"]["camera"]
    for mag in ("22LRMagazine10_R1022", "22LRMagazine25_R1022", "22LRMagazine30_R1022"):
        out["GunsOfTien", mag] = (cam, light, [(node(mags, mag), 0)], [tex("22LRMagazines_R1022")])
    bx, m = "22LRMagazine25_BX25", "GunsOfTienPost93"
    out[m, bx] = (cam, light, [(node("magazines/GunsOfTienPost93_R1022_BX25", bx, m), 0)], [tex(bx, m)])
    return out


def main():
    made = []
    for (module, name), (cam, light, objs, texes) in scenes().items():
        im = A.shade(objs, texes, dict(cam), light)
        if "SpeedLoader" in name:
            im = brass(im)
        im.save(media(module, "textures", "item_%s_%s.png" % (module, name)))
        print(name, im.size, im.getbbox())
        made.append(im)
    if len(sys.argv) > 1:
        gom = [os.path.join(A.G, "textures", "Item_%s.png" % n) for n in ("PYTHON", "DETECTIVE_38", "MINI_14",
                                                                          "357SpeedLoader6_PYTHON", "223Magazine10_Mini14")]
        made = [Image.open(p).convert("RGBA") for p in gom if os.path.exists(p)] + made
        sheet = Image.new("RGBA", (256 * 8, 256 * ((len(made) + 7) // 8)), (150, 150, 150, 255))
        for i, im in enumerate(made):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * (i % 8), 256 * (i // 8)))
        sheet.save(sys.argv[1])


main()
