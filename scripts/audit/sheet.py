"""Contact sheet: py scripts/audit/sheet.py OUT.png COLUMNS CELL_W CELL_H FILE [FILE ...]   (names under the pictures)"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

out, n, w, h, files = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5:]
rows = -(-len(files) // n)
page = Image.new("RGB", (n * w, rows * (h + 18)), (205, 208, 212))
d, f = ImageDraw.Draw(page), ImageFont.truetype("arial.ttf", 13)
for i, p in enumerate(files):
    im = Image.open(p).convert("RGBA")
    im.thumbnail((w - 10, h - 6), Image.LANCZOS)
    x, y = i % n * w, i // n * (h + 18)
    page.paste(im, (x + (w - im.width) // 2, y + (h - im.height) // 2), im)
    d.text((x + 4, y + h), os.path.splitext(os.path.basename(p))[0][:int(w / 7)], (0, 0, 0), f)
page.save(out)
