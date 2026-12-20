"""Inventory icons of the KelTec P50 and the Banshee Mk57s (32x32 RGBA, textures/item_GunsOfTienPost93_<gun>.png),
make_ar57_icons.py's way. The P50 on the MP7's gun camera (mp7_icon_cameras.json "gun", fitted on GoM's MP5), turned
upright as the P90 TR's icon is, with the P90's magazine; the Banshees on the SCARs' rifle camera with the stock in
and the Five-seveN's 20-round magazine. The drum's icon: scripts/make_drum_art.py.

    python -I scripts/post93/make_p50_mk57_icons.py [OUT.png]     (OUT: an 8x sheet for review)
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
UPRIGHT = {"offset": [0.0, 0.0, 0.0], "rotate": [0.0, 180.0, 0.0]}


def main():
    gun_tex = A.img(GOM + "/textures/weapons/firearms/assault_rifles/M4A1.png")
    made = {}
    pts = json.load(open(os.path.join(HERE, "p50_points.json")))
    cam = json.load(open(os.path.join(HERE, "mp7_icon_cameras.json")))["gun"]
    mag = A.load_game(os.path.join(MAIN, "models_X/weapons/magazines/GunsOfTienPost93_P90_magazines.fbx"),
                      "57x28Magazine50_P90")
    objs = [(A.attach(A.load_game(FIRE % "P50", "P50_" + n), UPRIGHT), 0) for n in ("BODY", "HANDLE")]
    objs.append((A.attach(A.attach(mag, pts["magazine"]), UPRIGHT), 1))
    made["P50"] = A.shade(objs, [gun_tex, A.img(os.path.join(MAIN, "textures/weapons/GunsOfTienPost93/"
                                                              "57x28Magazine50_P90.png"))],
                          dict(cam["camera"]), cam["light"])
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    mag_tex = A.img(os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/57x28Magazine20_FIVESEVEN.png"))
    for gun in ("BANSHEE5", "BANSHEE8"):
        pts = json.load(open(os.path.join(HERE, gun.lower() + "_points.json")))
        mag = A.load_game(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_magazines.fbx"),
                          "57x28Magazine20_FIVESEVEN")
        objs = [(A.load_game(FIRE % gun, gun + "_BODY"), 0),
                (A.attach(A.load_game(FIRE % gun, gun + "_STOCK"), pts["stock_folded"]), 0),
                (A.attach(mag, pts["magazine"]), 1)]
        made[gun] = A.shade(objs, [gun_tex, mag_tex], dict(rifle["camera"]), rifle["light"])
    for n, im in made.items():
        im.save(os.path.join(MEDIA, "textures", "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size)
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
