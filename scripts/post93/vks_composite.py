"""The VKS's measuring image M1: the Kalashnikov magazine's field strip photo (references/vks/f1_fieldstrip.jpg, flat
and square to the camera) with its parts put back together in the upper receiver's frame, as references/vks/
m1_assembled.png (RGBA: alpha = the gun). Offsets in F1 pixels (see build_vks.py's docstring for how each was read).

    python -I scripts/post93/vks_composite.py [DX DY]
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
REF = os.path.join(ROOT, "references/vks")
LOWER_D = (-58, -232)        # the lower (stock, grip, trigger) in the upper's frame: lower x + dx, y + dy
CAN_D = (985 - 233, 269 - 69)  # the can: its body's rear face on the handguard's front, its axis on the bore
MAG_D = (-560, -175)         # the magazine, up into the lower's well (S1)
# the parts' boxes in F1: x0, y0, x1, y1
UPPER = (30, 165, 1000, 360)
LOWER = (10, 420, 800, 700)
CAN = (233, 0, 990, 140)   # the body only: its neck goes into the handguard
MAG = (805, 425, 1000, 640)
DX = 120                     # canvas margin left (the butt's toe is left of the upper's rear)
DY = 40


def main():
    f = np.asarray(Image.open(os.path.join(REF, "f1_fieldstrip.jpg")).convert("RGB"))
    fg = f.astype(int).sum(2) < 600
    lower_d = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else LOWER_D
    W, H = 1024 + 760 + DX, 600
    out = np.zeros((H, W, 4), np.uint8)
    out[..., :3] = 255
    for box, (dx, dy) in ((LOWER, lower_d), (MAG, MAG_D), (UPPER, (0, 0)), (CAN, CAN_D)):
        x0, y0, x1, y1 = box
        sub, m = f[y0:y1, x0:x1], fg[y0:y1, x0:x1]
        if box == LOWER:       # the loose lever piece over the lower's front; the watermark over the grip's foot
            yy, xx = np.mgrid[y0:y1, x0:x1]
            m = m & ~((xx > 640) & (yy < 434)) & ~((yy > 650) & (xx > 540))
        X0, Y0 = x0 + dx + DX, y0 + dy + DY
        reg = out[Y0:Y0 + (y1 - y0), X0:X0 + (x1 - x0)]
        reg[m, :3] = sub[m]
        reg[m, 3] = 255
    Image.fromarray(out).save(os.path.join(REF, "m1_assembled.png"))
    print("m1_assembled.png", W, H, "upper (0,0) at", DX, DY)


if __name__ == "__main__":
    main()
