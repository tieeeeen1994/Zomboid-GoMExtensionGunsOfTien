"""docs/post93_vks_vs_real.png: real photo left, our render right, same side and same scale where a scale is known.
Renders by render_vks.py (references/vks/passes/final) and vks_vs_real_render.py (references/vks/passes/vs_real).

    python -I scripts/post93/vks_vs_real.py
"""
import os

from PIL import Image, ImageDraw

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
REF = os.path.join(ROOT, "references/vks")
VS = os.path.join(REF, "passes/vs_real")
FINAL = os.path.join(REF, "passes/final")


def on_white(im, flip=False):
    im = im.convert("RGBA")
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)        # the review scene is the gun's mirror
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    bg.alpha_composite(im)
    return bg.convert("RGB")


def pair(a, b, label, w=900):
    h = max(int(a.height * w / a.width), int(b.height * w / b.width))
    out = Image.new("RGB", (2 * w + 10, h + 26), "white")
    d = ImageDraw.Draw(out)
    d.text((6, 6), label, fill=(0, 0, 0))
    for i, im in enumerate((a, b)):
        im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
        out.paste(im, (i * (w + 10), 26))
    return out


def main():
    rows = []
    # 1: the measuring photo (F1's parts put back together, the right side) against our render in its own frame
    m1 = on_white(Image.open(os.path.join(REF, "m1_assembled.png")))
    r1 = on_white(Image.open(os.path.join(FINAL, "vks_photo.png")), True).resize(m1.size, Image.LANCZOS)
    rows.append(pair(m1, r1, "Right side, same frame and scale (1.569 px a mm): F1 field strip reassembled | ours, sights up, "
                             "bipod folded (F1's front sight is folded)"))
    # 2: Lazarev's side photo, bipod down (the right side), against ours at the same mm a px (1.08 vs 3.138)
    d1 = Image.open(os.path.join(REF, "search/вкс_снайперская_винтовка_12_7/05.jpg")).convert("RGB").crop((20, 220, 1130, 640))
    sr = on_white(Image.open(os.path.join(VS, "side_right_deployed.png")), True)
    sr = sr.resize((int(sr.width * 1.08 / 3.138), int(sr.height * 1.08 / 3.138)), Image.LANCZOS)
    rows.append(pair(d1, sr, "Right side, bipod deployed, same scale (1.08 px a mm): Lazarev | ours (the photo's gun is "
                             "tilted up on its bipod and butt)"))
    # 3: the expo 3/4 from the front-left with the bipod deployed
    r2 = Image.open(os.path.join(REF, "search/вкс_снайперская_винтовка_12_7/09.jpg")).convert("RGB")
    q = on_white(Image.open(os.path.join(VS, "q_front_left.png")), True)
    rows.append(pair(r2, q, "Left side 3/4 from the front, bipod deployed: Army expo | ours (framing by eye; "
                            "the photo carries a scope)"))
    # 4: the bipod alone from the muzzle (B1, 2.155 px a mm) against ours in the same frame, the can clipped away
    b1 = Image.open(os.path.join(REF, "b1_bipod_front.jpg")).convert("RGB").crop((0, 20, 460, 700))
    bf = on_white(Image.open(os.path.join(VS, "b1_front.png")), True).resize(b1.size, Image.LANCZOS)
    rows.append(pair(b1, bf, "From the muzzle, same scale (2.155 px a mm): the bipod alone, column extended | ours, "
                             "column as Lazarev's (44 mm), the handguard behind", w=520))
    W = max(r.width for r in rows)
    sheet = Image.new("RGB", (W, sum(r.height + 10 for r in rows)), "white")
    y = 0
    for r in rows:
        sheet.paste(r, (0, y))
        y += r.height + 10
    sheet.save(os.path.join(ROOT, "docs/post93_vks_vs_real.png"))
    print("docs/post93_vks_vs_real.png", sheet.size)


main()
