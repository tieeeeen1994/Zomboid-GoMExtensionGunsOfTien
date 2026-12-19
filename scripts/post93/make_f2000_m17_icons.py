"""Inventory icons of the F2000 family and the M17 / M18 (32x32 RGBA, textures/item_GunsOfTienPost93_<name>.png),
make_vks_icon.py's way: the FBX files build_f2000.py / build_m17.py exported, the rifles on the SCARs' rifle camera and
light (scar_icon_cameras.json, fitted on GoM's item_M4A1.png) with their handle and a STANAG 30, the pistols and their
magazines on the cameras fitted on GoM's Glock 17 (fiveseven_icon_cameras.json), as the main mod's Glock 21.

    python -I scripts/post93/make_f2000_m17_icons.py [OUT.png]     (OUT: an 8x sheet for review)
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
ICONS = os.path.join(MEDIA, "textures")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")
FIRE = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx")
FBX_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M17_magazines.fbx")
GOM = "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media"
MAGS = ["9x19Magazine%d_M17" % n for n in (17, 21, 23)]


def main():
    rifle = json.load(open(os.path.join(HERE, "scar_icon_cameras.json")))["rifle"]
    cams = json.load(open(os.path.join(HERE, "fiveseven_icon_cameras.json")))
    made = {}
    stanag_tex = A.img(GOM + "/textures/weapons/magazines/assault_rifles/556x45Magazine30_STANAG.png")
    for gun in ("F2000", "F2000TAC", "F2000GL"):
        pts = json.load(open(os.path.join(HERE, gun.lower() + "_points.json")))
        fbx = FIRE % gun
        mag = A.load_game(GOM + "/models_X/weapons/magazines/assault_rifles.fbx", "556x45Magazine30_STANAG")
        objs = [(A.load_game(fbx, gun + "_BODY"), 0), (A.load_game(fbx, gun + "_BOLT"), 0),
                (A.load_game(fbx, gun + "_HANDLE"), 0), (A.attach(mag, pts["magazine"]), 1)]
        made[gun] = A.shade(objs, [A.img(os.path.join(TEX, gun + ".png")), stanag_tex], dict(rifle["camera"]),
                            rifle["light"])
    for gun in ("M17", "M18"):
        fbx = FIRE % gun
        objs = [(A.load_game(fbx, gun + "_BODY"), 0), (A.load_game(fbx, gun + "_SLIDE"), 0),
                (A.load_game(FBX_MAGS, MAGS[0]), 1)]
        made[gun] = A.shade(objs, [A.img(os.path.join(TEX, gun + ".png")), A.img(os.path.join(TEX, MAGS[0] + ".png"))],
                            dict(cams["pistol"]["camera"]), cams["pistol"]["light"])
    for mag in MAGS:
        made[mag] = A.shade([(A.load_game(FBX_MAGS, mag), 0)], [A.img(os.path.join(TEX, mag + ".png"))],
                            dict(cams["pistol_magazine"]["camera"]), cams["pistol_magazine"]["light"])
    for n, im in made.items():
        im.save(os.path.join(ICONS, "item_GunsOfTienPost93_%s.png" % n))
        print("item_GunsOfTienPost93_%s.png" % n, im.size)
    if len(sys.argv) > 1:
        sheet = Image.new("RGBA", (256 * len(made), 256), (150, 150, 150, 255))
        for i, im in enumerate(made.values()):
            sheet.alpha_composite(im.resize((256, 256), Image.NEAREST), (256 * i, 0))
        sheet.save(sys.argv[1])


main()
