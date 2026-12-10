#!/usr/bin/env python3
"""Inventory icons for the cheek pads (Python 3 + Pillow).

    python3 scripts/make_cheekpad_art.py [--try OUT.png]

Writes item_GunsOfTien_<item>.png (32x32 RGBA) for every item of gen_scripts.py CHEEKPADS from its first gun's model
(the FBX and texture scripts/build_cheekpads.py exported), with make_mp7_art.py's renderer and the MP7's mount light,
as our other parts. The camera shows the cheek side, slightly from above and behind, so the molded panel and the
lace row read. --try writes a sheet of camera candidates instead (to pick CAMERA again for a new kind).
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import json                                # noqa: E402
import make_mp7_art as A                   # noqa: E402

MEDIA = os.path.join(A.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
FBX = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTien_CheekPads.fbx")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
ITEMS = {"Leather_Cheek_Pad": "CHEEKPAD_LEATHER_MOSIN", "UP1_Cheek_Riser": "CHEEKPAD_UP1_AK74",
         "Cartridge_Cuff": "CHEEKPAD_CUFF_W1894", "Shell_Holder_Cheek_Pad": "CHEEKPAD_SHELL_REMINGTON_870",
         "Nylon_Cheek_Rest": "CHEEKPAD_NYLON_MINI_14", "AR_Cheek_Riser": "CHEEKPAD_AR_M16A2",
         "HK_Cheek_Piece": "CHEEKPAD_HK_G3", "P90_Cheek_Riser": "CHEEKPAD_P90_P90TR",
         "AUG_Cheek_Rest": "CHEEKPAD_AUG_AUG"}
# the cuff, shell holder and nylon rest show their right side (loops, pouch); the rest the cheek side
YAW = {"Cartridge_Cuff": 120.0, "Shell_Holder_Cheek_Pad": 120.0, "Nylon_Cheek_Rest": 120.0}       # item -> the node its icon shows
CAMERA = {"yaw": 300.0, "pitch": 20.0, "roll": 0.0, "bbox": [1, 4, 31, 28]}


def icon(node, camera):
    light = json.load(open(A.CAMERAS_JSON))["mount"]["light"]
    return A.shade([(A.load_game(FBX, node), 0)], [A.img(os.path.join(TEX, "CHEEKPADS.png"))], dict(camera), light)


def main():
    if "--try" in sys.argv:
        from PIL import Image
        out = sys.argv[sys.argv.index("--try") + 1]
        node = next(iter(ITEMS.values()))
        cams = [dict(CAMERA, yaw=float(y), pitch=float(p)) for y in (60, 90, 120, 240, 270, 300) for p in (-20, 0, 20)]
        sheet = Image.new("RGBA", (len(cams) * 136, 136), (60, 60, 60, 255))
        for i, cam in enumerate(cams):
            im = icon(node, cam).resize((128, 128), Image.NEAREST)
            sheet.alpha_composite(im, (i * 136 + 4, 4))
            print(i, cam["yaw"], cam["pitch"])
        sheet.save(out)
        return
    for item, node in ITEMS.items():
        path = os.path.join(MEDIA, "textures", "item_GunsOfTien_%s.png" % item)
        icon(node, dict(CAMERA, yaw=YAW.get(item, CAMERA["yaw"]))).save(path)
        print("wrote", os.path.relpath(path, A.ROOT))


main()
