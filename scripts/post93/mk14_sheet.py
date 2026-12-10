"""A contact sheet of review renders (transparent PNGs on grey): python -I scripts/post93/mk14_sheet.py OUT.jpg COLS CELL_W CELL_H FILE [FILE ...]"""
import sys
from PIL import Image
out, cols, cw, ch = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
files = sys.argv[5:]
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw, rows * ch), (150, 150, 150))
for i, f in enumerate(files):
    im = Image.open(f).convert("RGBA")
    bg = Image.new("RGBA", im.size, (150, 150, 150, 255))
    bg.alpha_composite(im)
    bg.thumbnail((cw, ch))
    sheet.paste(bg.convert("RGB"), ((i % cols) * cw + (cw - bg.width) // 2, (i // cols) * ch + (ch - bg.height) // 2))
sheet.save(out, quality=88)
print(out, sheet.size)
