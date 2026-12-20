#!/usr/bin/env python3
"""Inventory icons of the drums added on 2026-12-02 (scripts/drums.py), both mods (Python 3 + Pillow).

    py scripts/make_drum_art.py [--sheet OUT.png]

32x32 RGBA icons (<mod media>/textures/item_<module>_<item>.png) drawn with make_mp7_art.py's renderer from the
exported FBX files and textures, every drum as the RPD's: a three-quarter view of its front face (every drum faces
forward), seen a little from above, in the MP7 drum's light (mp7_icon_cameras.json "drum", fitted on GoM's).
The pistol drums are drawn from their pistol-space models (GoM's pistols are modelled upside down: rolled upright here). --sheet writes the icons at 8x
beside GoM's own drum icons, for review.
"""

import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
sys.dont_write_bytecode = True
import make_mp7_art as A                   # noqa: E402

MODS = os.path.join(A.ROOT, "Contents/mods")
MAIN = os.path.join(MODS, "GoMExtensionGunsOfTien/42/media")
P93 = os.path.join(MODS, "GoMExtensionGunsOfTienPost93/42/media")
VECTOR_MAGS = "models_X/weapons/magazines/GunsOfTienPost93_VECTOR_magazines.fbx"
# item -> (media, module, fbx, model, roll): the roll turns an upside-down pistol-space model upright
DRUMS = {
    "556x45Magazine100_AUG": (MAIN, "GunsOfTien", "models_X/weapons/magazines/GunsOfTien_AUG_magazines.fbx",
                              "556x45Magazine100_AUG", 0.0),
    "9x19Magazine100_UZI": (MAIN, "GunsOfTien", "models_X/weapons/magazines/GunsOfTien_UZI_magazines.fbx",
                            "9x19Magazine100_UZI", 0.0),
    "223Magazine100_Mini14": (MAIN, "GunsOfTien", "models_X/weapons/magazines/GunsOfTien_MINI14_drum.fbx",
                              "223Magazine100_Mini14", 0.0),
    "45Magazine40_DRUM": (P93, "GunsOfTienPost93", VECTOR_MAGS, "45Magazine40_GLOCK21", 180.0),
    "9x19Magazine50_D50": (P93, "GunsOfTienPost93", VECTOR_MAGS, "9x19Magazine50_GLOCK17", 180.0),
    "9x19Magazine100_CMAG": (P93, "GunsOfTienPost93", VECTOR_MAGS, "9x19Magazine100_GLOCK17", 180.0),
    "762x51Magazine50_HK417": (P93, "GunsOfTienPost93",
                               "models_X/weapons/magazines/GunsOfTienPost93_HK417_drum.fbx",
                               "762x51Magazine50_HK417", 0.0),
    "223Magazine65_Mini14": (P93, "GunsOfTienPost93", "models_X/weapons/magazines/GunsOfTienPost93_MINI14_drum.fbx",
                             "223Magazine65_Mini14", 0.0),
    "50Magazine30_DEAGLE": (P93, "GunsOfTienPost93", "models_X/weapons/magazines/GunsOfTienPost93_DEAGLE_drum.fbx",
                            "50Magazine30_DEAGLE", 180.0),
    "57x28Magazine55_FIVESEVEN": (P93, "GunsOfTienPost93",
                                  "models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_drum.fbx",
                                  "57x28Magazine55_FIVESEVEN", 180.0),
}


PITCH = 16.0                       # a little from above (tried -16: flatter)


def make_icons():
    light = json.load(open(os.path.join(HERE, "post93/mp7_icon_cameras.json")))["drum"]["light"]
    made = {}
    for item, (media, module, fbx, model, roll) in DRUMS.items():
        cam = {"yaw": 320.0, "pitch": PITCH, "roll": roll, "bbox": [1, 1, 31, 31]}
        tex = A.img(os.path.join(media, "textures/weapons", module, model + ".png"))
        icon = A.shade([(A.load_game(os.path.join(media, fbx), model), 0)], [tex], cam, light)
        icon.save(os.path.join(media, "textures", "item_%s_%s.png" % (module, item)))
        made[item] = icon
    return made


def sheet(made, out):
    gom = [os.path.join(A.G, "textures", "Item_%s.png" % n) for n in
           ("556x45Magazine100_CMAG", "9x19Magazine50_M92FS", "545x39Magazine100", "9x19Magazine100_MP5")]
    icons = [Image.open(p).convert("RGBA") for p in gom if os.path.exists(p)] + list(made.values())
    s = Image.new("RGBA", (len(icons) * 272, 272), (214, 214, 214, 255))
    for i, im in enumerate(icons):
        big = im.resize((256, 256), Image.NEAREST)
        s.paste(big, (i * 272 + 8, 8), big)
    s.save(out)


if __name__ == "__main__":
    made = make_icons()
    if "--sheet" in sys.argv:
        sheet(made, sys.argv[sys.argv.index("--sheet") + 1])
    print("icons:", ", ".join(made))
