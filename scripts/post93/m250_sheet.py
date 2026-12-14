"""docs/post93_m250_preview.png from render_m250.py's pictures.

    py -I scripts/post93/m250_sheet.py RENDER_DIR

RENDER_DIR holds a full run of each gun (`render_m250.py -- DIR M250`, `... M250A1`) and a `sides` run of each state
named in ROWS (the flags in the file name's order: `M250 folded out sides`, `M250 fd Aimpoint_Sight sides`...).
Every picture is mirrored: a render is the game's mirror (CLAUDE.md "The preview sheets were the game's mirror").
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "..", "docs", "post93_m250_preview.png"))
SRC = sys.argv[1]
W, CAPTION, BG = 2400, 44, (150, 156, 162)
ROWS = [    # (picture height, [(file, caption)])
    (520, [("m250_right", "M250: right, iron sights up (stock in, bipod down, 100-round pouch)"),
                  ("m250a1_right", "M250A1: right (stock out)")]),
    (520, [("m250_left", "M250: left, the belt"), ("m250a1_left", "M250A1: left")]),
    (600, [("m250_q_right", "M250"), ("m250a1_q_right", "M250A1")]),
    (600, [("m250_q_left", "M250"), ("m250a1_q_rear_right", "M250A1")]),
    (380, [("m250_folded_out_right", "M250: bipod folded, stock out"),
                  ("m250_open_belt5_left", "M250: cover open, five rounds"),
                  ("m250_belt1_box50_left", "M250: 50-round pouch, one round")]),
    (380, [("m250a1_folded_in_right", "M250A1: bipod folded, stock in"),
                  ("m250a1_open_nobox_left", "M250A1: cover open, no pouch"),
                  ("m250_belt2_left", "M250: two rounds")]),
    (380, [("m250_fd_Aimpoint_Sight_left", "M250: red dot, both sights folded"),
                  ("m250_fd_TA28_Scope_left", "M250: scope, both sights folded"),
                  ("m250a1_fd_Aimpoint_Sight_left", "M250A1: red dot, both sights folded")]),
    (460, [("m250_tg_right", "M250: guard"), ("m250a1_tg_right", "M250A1: guard"),
                  ("m250_mz_q_right", "M250: muzzle"), ("m250a1_mz_q_right", "M250A1: muzzle, barrel handle")]),
]


def main():
    font = ImageFont.truetype("arial.ttf", 24)
    sheet = Image.new("RGB", (W, sum(h + CAPTION for h, _ in ROWS)), BG)
    draw = ImageDraw.Draw(sheet)
    y = 0
    for h, tiles in ROWS:
        w = W // len(tiles)
        for i, (name, text) in enumerate(tiles):
            im = ImageOps.mirror(Image.open(os.path.join(SRC, name + ".png")).convert("RGBA"))
            im = im.crop(im.getbbox())
            im.thumbnail((w - 16, h - 8), Image.LANCZOS)
            sheet.paste(im, (i * w + (w - im.width) // 2, y + CAPTION + (h - im.height) // 2), im)
            draw.text((i * w + 8, y + 10), text, fill=(0, 0, 0), font=font)
        y += h + CAPTION
    sheet.save(OUT)
    print(OUT, sheet.size)


main()
