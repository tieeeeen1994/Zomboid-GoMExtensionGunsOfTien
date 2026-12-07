"""Photo | render (| blend) of the Sa vz. 26 against its measuring photo, for the remodel passes (Pillow).

    python3 -I scripts/sa26_photo_compare.py RENDER_DIR                     the whole gun: photo, render, 50 % blend
    python3 -I scripts/sa26_photo_compare.py RENDER_DIR X0 Y0 X1 Y1 ZOOM    a crop in the photo's pixels, side by side

Reads RENDER_DIR/sa26_photo_right_full.png (render_sa26.py: the photo's own frame) and writes cmp_*.jpg there.
"""
import os, sys
sys.path.append(os.path.expanduser("~/ZomboidHub/tools/py"))
from PIL import Image, ImageChops
d = sys.argv[1]
ph = Image.open("references/sa26/search/samopal_vz_26_top_view/02.jpg").convert("RGB")
r = Image.open(os.path.join(d, "sa26_photo_right_full.png")).convert("RGBA")
r = r.transpose(Image.FLIP_LEFT_RIGHT)      # game space is the mirror image of the real gun
if r.size != ph.size:
    r = r.resize(ph.size)
bg = Image.new("RGBA", ph.size, (234, 129, 48, 255))
rr = Image.alpha_composite(bg, r).convert("RGB")
if len(sys.argv) > 2:
    x0, y0, x1, y1, z = [float(v) for v in sys.argv[2:7]]
    box = (int(x0), int(y0), int(x1), int(y1))
    ph, rr = ph.crop(box), rr.crop(box)
    sz = (int(ph.width * z), int(ph.height * z))
    ph, rr = ph.resize(sz, Image.LANCZOS), rr.resize(sz, Image.LANCZOS)
    out = Image.new("RGB", (sz[0] * 2 + 6, sz[1]), (0, 0, 0))
    out.paste(ph, (0, 0)); out.paste(rr, (sz[0] + 6, 0))
    name = "cmp_%d_%d.jpg" % (box[0], box[1])
else:
    sz = (1280, 853)
    ph, rr = ph.resize(sz, Image.LANCZOS), rr.resize(sz, Image.LANCZOS)
    bl = Image.blend(ph, rr, 0.5)
    crop = (60, 230, 1200, 680)
    ph, rr, bl = ph.crop(crop), rr.crop(crop), bl.crop(crop)
    out = Image.new("RGB", (ph.width, ph.height * 3 + 8), (0, 0, 0))
    out.paste(ph, (0, 0)); out.paste(rr, (0, ph.height + 4)); out.paste(bl, (0, 2 * ph.height + 8))
    name = "cmp_all.jpg"
out.save(os.path.join(d, name), quality=88)
print(os.path.join(d, name), out.size)
