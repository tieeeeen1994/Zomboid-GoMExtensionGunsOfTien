# the model's outline (yellow) over the MD-20 on a gun (search/md_arms_20_round_drum_saiga_12/18.jpg), the render beside it:
#   python -I references/saiga12/drum_cmp.py RENDER_DIR OUT.jpg     (RENDER_DIR: render_saiga12.py ... drum)
import sys
from PIL import Image, ImageFilter, ImageChops
pas = sys.argv[1]
S, X0, Y0 = 1.8516, 1756.0, 591.0
ph = Image.open('references/saiga12/search/md_arms_20_round_drum_saiga_12/18.jpg').convert('RGB')
rd = Image.open('%s/saiga12_out_drum_photo.png' % pas).convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT)
La, Lb, Ha, Hb = 350.0, 580.0, -150.0, 120.0
Z = 3.0  # px per mm out
W, H = int((Lb - La) * Z), int((Hb - Ha) * Z)
s18 = 1.235
# out (i, j) -> L = Lb - i/Z ; H = Hb - j/Z ; photo x = 272 + (472 - L)*s18 ; y = 296 + (83 - H)*s18
a = s18 / Z; c = 272 + (472 - Lb) * s18
e = s18 / Z; f = 296 + (83 - Hb) * s18
p = ph.transform((W, H), Image.AFFINE, (a, 0, c, 0, e, f), Image.BICUBIC)
# render: X = X0 - L*S ; Y = Y0 - (H-100)*S
a2 = S / Z; c2 = X0 - Lb * S
e2 = S / Z; f2 = Y0 - (Hb - 100) * S
r = rd.transform((W, H), Image.AFFINE, (a2, 0, c2, 0, e2, f2), Image.BICUBIC)
bg = Image.new('RGBA', (W, H), (150, 150, 150, 255)); bg.alpha_composite(r)
al = r.split()[3].point(lambda v: 255 if v > 128 else 0)
edge = ImageChops.difference(al.filter(ImageFilter.MaxFilter(3)), al.filter(ImageFilter.MinFilter(3)))
po = p.copy(); po.paste((255, 255, 0), mask=edge)
out = Image.new('RGB', (W * 2, H)); out.paste(po, (0, 0)); out.paste(bg.convert('RGB'), (W, 0))
out.save(sys.argv[2], quality=90)
print(out.size)
