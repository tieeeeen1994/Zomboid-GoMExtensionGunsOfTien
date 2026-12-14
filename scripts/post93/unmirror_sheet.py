"""Flip every picture of a review sheet left-right in place (captions stay): the render scripts' views are the game's
mirror. Usage: unmirror.py SHEET OUT  CAPTION_Y:COLUMNS ..."""
import sys
from PIL import Image, ImageOps
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size
rows = [tuple(int(v) for v in a.split(':')) for a in sys.argv[3:]]
for i, (y, n) in enumerate(rows):
    y0 = y + 26; y1 = rows[i + 1][0] - 2 if i + 1 < len(rows) else H
    for c in range(n):
        box = (round(c * W / n), y0, round((c + 1) * W / n), y1)
        im.paste(ImageOps.mirror(im.crop(box)), box)
im.save(sys.argv[2])
