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
         "HK_Cheek_Piece": "CHEEKPAD_HK_G3", "P90_Cheek_Riser": "CHEEKPAD_P90_P90TR",
         "AUG_Cheek_Rest": "CHEEKPAD_AUG_AUG", "Cartridge_Holder": "ROUNDHOLDER_M24",
         "Nylon_Cheek_Rest": "CHEEKPAD_NYLON_MINI_14",
         "Universal_Cheek_Pad": "CHEEKPAD_UNIVERSAL_G3",
         "P90_Stock_Pad": "BUTTPAD_PS90", "AUG_Stock_Pad": "BUTTPAD_AUG"}
# the parts with files of their own (build_round_holders.py, build_nylon_rest.py): node prefix -> FBX, texture
FILES = {"ROUNDHOLDER": ("GunsOfTien_RoundHolders.fbx", "ROUNDHOLDERS.png"),
         "CHEEKPAD_NYLON": ("GunsOfTien_NylonRests.fbx", "NYLONREST.png"),
         "CHEEKPAD_UNIVERSAL": ("GunsOfTien_UniversalPads.fbx", "UNIVERSALPAD.png"),
         "BUTTPAD": ("GunsOfTien_ButtPads.fbx", "BUTTPADS.png")}
# pads of guns modelled upside down (the P90 TR): turned upright about the bore for the icon (it rendered upside down)
UPSIDE = {"P90_Cheek_Riser"}
CAMERA = {"yaw": 300.0, "pitch": 20.0, "roll": 0.0, "bbox": [1, 4, 31, 28]}
# the stock pads: the P90's teeth, the AUG's from the front as in the user's picture
CAMERAS = {"P90_Stock_Pad": {"yaw": 315.0, "pitch": 0.0}, "AUG_Stock_Pad": {"yaw": 228.0, "pitch": 15.0}}


def icon(node, camera, upside=False):
    light = json.load(open(A.CAMERAS_JSON))["mount"]["light"]
    if any(node.startswith(p) for p in FILES):          # cloth and brass: the mount's light, meant for steel, is blue
        light = dict(light, coef=[[1.35, 0.3] if "UNIVERSAL" in node or "BUTT" in node else [0.95, 0.19]] * 3)     # all black: lit up
    fbx, tex = next((f for p, f in FILES.items() if node.startswith(p)), (os.path.basename(FBX), "CHEEKPADS.png" if "_LEATHER_" in node else "HARDPADS.png"))
    tris = A.load_game(os.path.join(os.path.dirname(FBX), fbx), node)
    if upside:                               # 180 degrees about the bore (y): x and z flip
        tris = [([(-x, y, -z) for x, y, z in ps], uvs) for ps, uvs in tris]
    return A.shade([(tris, 0)], [A.img(os.path.join(TEX, tex))], dict(camera), light)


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
        icon(node, dict(CAMERA, **CAMERAS.get(item, {})), item in UPSIDE).save(path)
        print("wrote", os.path.relpath(path, A.ROOT))


main()
