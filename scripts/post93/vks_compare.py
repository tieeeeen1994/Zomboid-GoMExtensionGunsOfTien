"""Photo over render for the VKS: M1 (references/vks/m1_assembled.png, or S1 levelled when asked) above the render of
its frame (render_vks.py's `vks_photo`, flipped: the scene is the mirror), cropped to a window in (L, H) mm and
scaled to PX a mm, a 10 mm grid on both.

    python -I scripts/post93/vks_compare.py RENDER.png OUT.png L0 L1 H0 H1 [PX]
"""
import sys

from PIL import Image, ImageDraw

S, X0, Y0 = 1.569, 1105.0, 308.5


def main():
    rp, out = sys.argv[1], sys.argv[2]
    l0, l1, h0, h1 = (float(v) for v in sys.argv[3:7])
    px = float(sys.argv[7]) if len(sys.argv) > 7 else 5.0
    photo = Image.open("references/vks/m1_assembled.png").convert("RGBA")
    bg = Image.new("RGBA", photo.size, (255, 255, 255, 255))
    photo = Image.alpha_composite(bg, photo)
    r = Image.open(rp).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT).resize(photo.size, Image.LANCZOS)
    r = Image.alpha_composite(Image.new("RGBA", r.size, (255, 255, 255, 255)), r)
    box = (int(X0 - l1 * S), int(Y0 - (h1 - 100) * S), int(X0 - l0 * S), int(Y0 - (h0 - 100) * S))
    f = px / S
    w, h = int((box[2] - box[0]) * f), int((box[3] - box[1]) * f)
    tiles = []
    for im in (photo, r):
        c = im.crop(box).resize((w, h), Image.LANCZOS).convert("RGB")
        d = ImageDraw.Draw(c)
        L = int(l0) - int(l0) % 10
        while L <= l1:
            x = (X0 - L * S - box[0]) * f
            d.line([(x, 0), (x, h)], fill=(255, 0, 0) if L % 50 == 0 else (255, 190, 190))
            if L % 50 == 0:
                d.text((x + 2, 2), str(L), fill=(255, 0, 0))
            L += 10
        H = int(h0) - int(h0) % 10
        while H <= h1:
            y = (Y0 - (H - 100) * S - box[1]) * f
            d.line([(0, y), (w, y)], fill=(0, 0, 255) if H % 50 == 0 else (190, 190, 255))
            if H % 50 == 0:
                d.text((2, y + 2), str(H), fill=(0, 0, 255))
            H += 10
        tiles.append(c)
    o = Image.new("RGB", (w, 2 * h + 6), (255, 255, 255))
    o.paste(tiles[0], (0, 0))
    o.paste(tiles[1], (0, h + 6))
    o.save(out)


main()
