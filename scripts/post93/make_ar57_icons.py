"""Inventory icons of the AR-57 family (32x32 RGBA, textures/item_GunsOfTienPost93_<gun>.png), make_f2000_m17_icons.py's
way: the FBX files build_ar57.py exported on the SCARs' rifle camera and light (scar_icon_cameras.json, fitted on GoM's
item_M4A1.png), with the handle, GoM's M4 stock pushed in and the P90's magazine on top.

    python -I scripts/post93/make_ar57_icons.py [OUT.png]     (OUT: an 8x sheet for review)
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
MAIN = os.path.join(A.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
FIRE = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx")
GOM = "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media"
MAG = "57x28Magazine50_P90"


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    tex = [A.img(GOM + "/textures/weapons/firearms/assault_rifles/M4A1.png"),
           A.img(os.path.join(MAIN, "textures/weapons/GunsOfTienPost93/%s.png" % MAG))]
    made = {}
    for gun in ("AR57", "AR57ULTC"):
        pts = json.load(open(os.path.join(HERE, gun.lower() + "_points.json")))
        fbx = FIRE % gun
        mag = A.load_game(os.path.join(MAIN, "models_X/weapons/magazines/GunsOfTienPost93_P90_magazines.fbx"), MAG)
        objs = [(A.load_game(fbx, gun + "_BODY"), 0), (A.load_game(fbx, gun + "_HANDLE"), 0),
                (A.attach(A.load_game(fbx, gun + "_STOCK"), pts["stock_folded"]), 0),
                (A.attach(mag, pts["magazine"]), 1)]
        made[gun] = A.shade(objs, tex, dict(rifle["camera"]), rifle["light"])
        made[gun].save(os.path.join(MEDIA, "textures", "item_GunsOfTienPost93_%s.png" % gun))
        print("item_GunsOfTienPost93_%s.png" % gun, made[gun].size)
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
