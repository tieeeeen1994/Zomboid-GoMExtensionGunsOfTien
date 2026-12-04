"""AN-94 remodel-pass sheets (Pillow): every crop of render_an94.py laid over references/an94/raw/c_002.jpg with
scripts/photo_overlay.py (photo | model | outline), stacked into DIR/remodel_sheet.png; DIR/views.png = the 3/4, top,
front and rear renders; then scripts/openings.py on the photo-framed render.

    py -I scripts/post93/an94_sheets.py DIR
"""
import os
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
D = sys.argv[1]
PHOTO = os.path.join(ROOT, "references/an94/raw/c_002.jpg")
CROPS = [("trig", 570, 650, 25, 90), ("grip", 630, 720, -40, 70), ("front", 0, 240, 50, 150),
         ("mid", 240, 470, 40, 140), ("recv", 430, 710, -100, 145), ("rear", 690, 945, -10, 110),
         ("muzzle", 0, 140, 80, 150), ("sight", 560, 670, 100, 150)]
ZOOM = {"trig": 4.0, "grip": 3.0, "front": 2.4, "mid": 2.4, "recv": 1.6, "rear": 1.6, "muzzle": 3.6, "sight": 3.6}
rows = []
for name, la, lb, ha, hb in CROPS:
    out = os.path.join(D, "ov_%s.png" % name)
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts/photo_overlay.py"), PHOTO, "1911", "557",
                    "2.012", str(la), str(lb), str(ha), str(hb), os.path.join(D, "an94_crop_%s.png" % name), out,
                    "--flip", "--mirror", "--zoom", str(ZOOM[name])], check=True, capture_output=True)
    rows.append(Image.open(out))
W = max(r.width for r in rows)
sheet = Image.new("RGB", (W, sum(r.height + 12 for r in rows)), (30, 30, 30))
y = 0
for r in rows:
    sheet.paste(r, (0, y))
    y += r.height + 12
sheet.save(os.path.join(D, "remodel_sheet.png"))
views = [Image.open(os.path.join(D, "an94_%s.png" % n)).convert("RGBA") for n in
         ("q_left", "q_right", "q_front_close", "q_recv_close", "q_recv_close_l", "q_hg_close", "front", "rear")]
cw, ch = 800, 450
vs = Image.new("RGB", (cw * 2, ch * 4), (150, 150, 150))
for i, v in enumerate(views):
    v.thumbnail((cw, ch))
    vs.paste(v, ((i % 2) * cw, (i // 2) * ch), v)
vs.save(os.path.join(D, "views.png"))
r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts/openings.py"), PHOTO,
                    os.path.join(D, "an94_photo.png"), "--mirror"], capture_output=True, text=True)
print(r.stdout[-1500:])
print(os.path.join(D, "remodel_sheet.png"), sheet.size)
