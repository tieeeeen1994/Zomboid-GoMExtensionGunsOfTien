"""Review sheets for one remodel pass of the Sa vz. 26 (Pillow).

    python3 -I scripts/sa26_review_sheets.py RENDER_DIR      (RENDER_DIR = render_sa26.py's output folder)

Writes into RENDER_DIR: right_parts.jpg (four crops of the measuring photo beside the render), left.jpg (the
museum's left side and the folded photos over the renders), views.jpg (quarters, top, front), and cmp_all.jpg
through sa26_photo_compare.py. One sheet of each pass is kept in references/sa26/passes/.
"""
import os, sys, subprocess
sys.path.append(os.path.expanduser("~/ZomboidHub/tools/py"))
from PIL import Image
d = sys.argv[1].rstrip("/") + "/"
crops = [(1940, 480, 2360, 760, 2.0), (1200, 640, 1700, 900, 1.68), (860, 480, 1260, 760, 2.0), (1540, 590, 1960, 830, 2.0)]
ims = []
for c in crops:
    subprocess.run([sys.executable, "-I", "scripts/sa26_photo_compare.py", d] + [str(v) for v in c], check=True, stdout=subprocess.DEVNULL)
    ims.append(Image.open(d + "cmp_%d_%d.jpg" % (c[0], c[1])))
subprocess.run([sys.executable, "-I", "scripts/sa26_photo_compare.py", d], check=True, stdout=subprocess.DEVNULL)
w = max(i.width for i in ims)
s = Image.new("RGB", (w, sum(i.height for i in ims) + 12))
y = 0
for i in ims:
    s.paste(i, (0, y)); y += i.height + 4
s.save(d + "right_parts.jpg", quality=87)


def R(n, w, bgc=(235, 235, 235)):
    im = Image.open(d + n).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    bg = Image.new("RGBA", im.size, bgc + (255,))
    im = Image.alpha_composite(bg, im).convert("RGB")
    return im.resize((w, int(w * im.height / im.width)))


h26 = Image.open("references/sa26/search/samopal_vz_26_pohled_shora_detail/13.jpg").convert("RGB").crop((0, 60, 800, 330)).resize((1200, 405))
rl = R("sa26_open_left.png", 1200).crop((0, 60, 1200, 520))
mz = Image.open("references/sa26/raw/mz_004.jpg").convert("RGB").crop((0, 900, 3840, 2300)).resize((1200, 437))
fl = R("sa26_folded_left.png", 1200).crop((0, 150, 1200, 650))
mzr = Image.open("references/sa26/raw/mz_000.jpg").convert("RGB").crop((0, 900, 3840, 2300)).resize((1200, 437))
fr = R("sa26_folded_right.png", 1200).crop((0, 150, 1200, 650))
parts = (h26, rl, mz, fl, mzr, fr)
s = Image.new("RGB", (1200, sum(i.height for i in parts)))
y = 0
for im in parts:
    s.paste(im, (0, y)); y += im.height
s.save(d + "left.jpg", quality=86)
names = ["sa26_open_q_right.png", "sa26_open_q_left.png", "sa26_folded_q_front.png", "sa26_open_q_rear.png", "sa26_open_top.png", "sa26_front.png"]
vs = [R(n, 800, (150, 150, 150)) for n in names]
h = max(i.height for i in vs)
s = Image.new("RGB", (1600, h * 3), (150, 150, 150))
for i, im in enumerate(vs):
    s.paste(im, ((i % 2) * 800, (i // 2) * h))
s.save(d + "views.jpg", quality=86)
print("ok")
