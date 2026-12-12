"""Desert Eagle Auto Prototype: the gun's texture, 512 x 256: GoM's DEAGLE layout twice side by side (build_deagle_auto.py
splits the faces), copper plating on the left (user, 2026-12-13: "coated in copper"; GoM's black, the grips, kept), the
small controls dark on the right. And its inventory icon (32 x 32): the gun on the Five-seveN's pistol camera and light
(fiveseven_icon_cameras.json, fitted on GoM's pistols), with GoM's 8-round magazine.

    py scripts/post93/make_deagle_auto_art.py
"""

import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
sys.dont_write_bytecode = True
import make_mp7_art as A                   # noqa: E402

MEDIA = os.path.normpath(os.path.join(HERE, "..", "..", "Contents/mods/GoMExtensionGunsOfTienPost93/42/media"))
GOM = next(p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                          "3722134990/mods/GunsOfMarz/42.16/media"),
                       "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                       "42.16/media") if os.path.isdir(p))
KEEP = 52                                                  # GoM's blacks: grips, bores, seams
RAMP = [(52, (60, 26, 14)), (82, (122, 58, 34)), (108, (192, 99, 58)), (132, (228, 135, 88)), (165, (248, 178, 134)),
        (255, (255, 222, 194))]


def copper(v):
    if v <= KEEP:
        return (v, v, v)
    for (a, ca), (b, cb) in zip(RAMP, RAMP[1:]):
        if v <= b:
            t = (v - a) / (b - a)
            return tuple(round(x + (y - x) * t) for x, y in zip(ca, cb))


gom = Image.open(os.path.join(GOM, "textures/weapons/firearms/pistols/DEAGLE.png")).convert("L")
w, h = gom.size
out = Image.new("RGB", (w * 2, h))
for y in range(h):
    for x in range(w):
        v = gom.getpixel((x, y))
        out.putpixel((x, y), copper(v))
        out.putpixel((x + w, y), tuple(round(v * k) for k in (0.40, 0.39, 0.39)))
out.save(os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/DEAGLEAUTO.png"))

FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_DEAGLEAUTO.fbx")
MAGS = "weapons/magazines/pistols"
pistol = json.load(open(os.path.join(HERE, "fiveseven_icon_cameras.json")))["pistol"]
objs = [(A.load_game(FBX, "DEAGLEAUTO_BODY"), 0), (A.load_game(FBX, "DEAGLEAUTO_SLIDE"), 0),
        (A.load_game(os.path.join(GOM, "models_X", MAGS + ".fbx"), "50Magazine8_DEAGLE"), 1)]
icon = A.shade(objs, [A.img(os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93/DEAGLEAUTO.png")),
                      A.img(os.path.join(GOM, "textures", MAGS, "50Magazine8_DEAGLE.png"))],
               dict(pistol["camera"], bbox=[1, 5, 31, 30]), pistol["light"])
icon.save(os.path.join(MEDIA, "textures/item_GunsOfTienPost93_DEAGLEAUTO.png"))
print("written", out.size, icon.size, icon.getbbox())
