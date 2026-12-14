"""The measuring photo over the render, the same (L, H) window of both with a 10 mm grid (Pillow).

    python -I scripts/post93/m250_compare.py KEY RENDER_photo.png L0 L1 H0 H1 PX_PER_MM OUT.png

KEY: m250 (references/m250/a1_level.png) or m250a1 (t1_rectified.png), as scripts/post93/photo_edges.py PHOTOS.
RENDER: render_m250.py's `*_photo.png` of that gun (the photo's own frame; mirrored here when the key says so).
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photo_edges as pe  # noqa: E402

key, render, out = sys.argv[1], sys.argv[2], sys.argv[8]
La, Lb, Ha, Hb, z = map(float, sys.argv[3:8])
p = pe.PHOTOS[key]
S, X0, Y0, D = p["s"], p["x0"], p["y0"], p["dir"]
ph = Image.open(os.path.join(pe.ROOT, p["file"])).convert("RGB")
r = Image.open(render).convert("RGBA")
if p.get("mirror"):
    r = r.transpose(Image.FLIP_LEFT_RIGHT)
r = r.resize(ph.size, Image.LANCZOS)
bg = Image.new("RGBA", r.size, (205, 210, 215, 255))
bg.alpha_composite(r)
xa, xb = sorted((X0 + D * La * S, X0 + D * Lb * S))
ya, yb = Y0 + (100.0 - Hb) * S, Y0 + (100.0 - Ha) * S
box = (int(xa), int(ya), int(xb), int(yb))
w, h = int((Lb - La) * z), int((Hb - Ha) * z)
sheet = Image.new("RGB", (w, h * 2 + 6), (0, 0, 0))
for i, im in enumerate((ph, bg.convert("RGB"))):
    c = im.crop(box).resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(c, "RGBA")
    L = (La // 10) * 10
    while L <= Lb:
        x = ((X0 + D * L * S) - xa) / S * z
        d.line([(x, 0), (x, h)], fill=(255, 0, 0, 120 if L % 50 == 0 else 40))
        if L % 50 == 0:
            d.text((x + 2, 2), "%d" % L, fill=(220, 0, 0, 255))
        L += 10
    H = (Ha // 10) * 10
    while H <= Hb:
        y = ((Y0 + (100.0 - H) * S) - ya) / S * z
        d.line([(0, y), (w, y)], fill=(0, 0, 255, 120 if H % 50 == 0 else 40))
        if H % 50 == 0:
            d.text((2, y + 1), "%d" % H, fill=(0, 0, 220, 255))
        H += 10
    sheet.paste(c, (0, i * (h + 6)))
sheet.save(out)
print(out, sheet.size)
