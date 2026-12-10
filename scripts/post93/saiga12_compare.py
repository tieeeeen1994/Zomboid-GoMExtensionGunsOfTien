"""The Saiga-12K's measuring photo over a pass's render, part by part (Pillow): the photo's (L, H) window (lifted, so
the black gun reads) above the render's crop of the same window, both at ZOOM px a mm, a 10 mm grid on both.

    python -I scripts/post93/saiga12_compare.py PASS_DIR OUT.png CROP [L_FROM L_TO H_FROM H_TO] [--zoom 8]

CROP: one of render_saiga12.py's CROPS (nose, handguard, receiver, magazine, grip, guard, stock); the four numbers
take a smaller window out of it. The render is mirrored (the review scene is the gun's mirror).
"""
import sys
from PIL import Image, ImageDraw

S, X0, Y0 = 1.8516, 1756.0, 591.0
CROPS = {"nose": (-10, 210, 60, 150, 5.0), "handguard": (180, 420, 55, 150, 5.0), "receiver": (380, 680, 40, 150, 5.0),
         "magazine": (380, 520, -85, 80, 5.0), "grip": (500, 680, -50, 70, 6.5), "guard": (510, 610, 20, 72, 14.0),
         "stock": (640, 915, -15, 145, 5.0)}
args = [a for a in sys.argv[1:] if not a.startswith("--")]
zoom = 8.0
if "--zoom" in sys.argv:
    zoom = float(sys.argv[sys.argv.index("--zoom") + 1])
    args.remove(sys.argv[sys.argv.index("--zoom") + 1])
d, out, name = args[:3]
la, lb, ha, hb, px = CROPS[name]
wa, wb, wc, wd = [float(v) for v in args[3:7]] if len(args) > 6 else (la, lb, ha, hb)
size = (int((wb - wa) * zoom), int((wd - wc) * zoom))
photo = Image.open("references/saiga12/r1_saygakz_right.jpg").convert("RGB")
photo = photo.point([min(255, int(255.0 * (v / 255.0) ** 0.42 * 1.25)) for v in range(256)] * 3)   # lift the blacks
p = photo.crop((int(X0 - wb * S), int(Y0 + (100 - wd) * S), int(X0 - wa * S), int(Y0 + (100 - wc) * S))).resize(size, Image.LANCZOS)
r = Image.open("%s/saiga12_crop_%s.png" % (d, name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
bg = Image.new("RGBA", r.size, (205, 205, 205, 255))
bg.alpha_composite(r)
# the render crop: L from lb (left) to la (right), H from hb (top) to ha
r = bg.convert("RGB").crop((int((lb - wb) * px), int((hb - wd) * px), int((lb - wa) * px), int((hb - wc) * px))).resize(size, Image.LANCZOS)
sheet = Image.new("RGB", (size[0], size[1] * 2 + 6), (255, 0, 255))
sheet.paste(p, (0, 0))
sheet.paste(r, (0, size[1] + 6))
dr = ImageDraw.Draw(sheet)
for oy in (0, size[1] + 6):
    L = (int(wa) // 10 + 1) * 10
    while L < wb:
        x = (wb - L) * zoom
        dr.line((x, oy, x, oy + size[1]), fill=(255, 90, 90), width=1)
        dr.text((x + 2, oy + 2), str(L), fill=(200, 0, 0))
        L += 10
    H = (int(wc) // 10 + 1) * 10
    while H < wd:
        y = oy + (wd - H) * zoom
        dr.line((0, y, size[0], y), fill=(90, 90, 255), width=1)
        dr.text((2, y + 2), str(H), fill=(0, 0, 200))
        H += 10
sheet.save(out)
print(out, sheet.size)
