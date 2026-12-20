"""The AR-57's render in its measuring photo's frame, and photo_edges.py on the pair (Pillow, numpy).

    py -I scripts/post93/ar57_edges.py WORLD_RENDER.png OUT_PHOTO_FRAME.png [photo_edges.py arguments after the key]

WORLD_RENDER: render_ar57.py's `<gun>_world` view (the gun's left side in world mm, mirrored). The builder maps the
photo's L to GoM's y with a stretch behind the pivot pin (build_ar57.py `Y`), so the render is resampled column by
column into the photo's (L, H): OUT is then framed exactly as references/ar57/o1_left.jpg, for photo_edges.py,
photo_overlay.py, gap_scan.py and openings.py. With more arguments: runs photo_edges.py "ar57" with them and OUT, e.g.
    py -I scripts/post93/ar57_edges.py R/ar57_world.png R/ar57_photo.png 60 560 5 --diff 2
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WORLD, PX = (-250.0, 680.0, -130.0, 110.0), 3.0        # render_ar57.py's
S, X0, Y0, SIZE = 1.961, 22.0, 324.0, (1536, 864)      # photo_edges.py "ar57"
PIVOT_L, PIVOT_Y, STRETCH, BORE = 347.8, 211.35, 1.0568, 42.74     # build_ar57.py's


def main():
    src, out = sys.argv[1], sys.argv[2]
    r = np.asarray(Image.open(src).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT))    # muzzle to the left
    y0, y1, z0, z1 = WORLD
    xs = np.arange(SIZE[0])
    L = (xs - X0) / S
    y = PIVOT_Y + (PIVOT_L - L) * np.where(L <= PIVOT_L, 1.0, STRETCH)
    col = np.clip(np.round((y1 - y) * PX).astype(int), 0, r.shape[1] - 1)
    ok = (y >= y0) & (y <= y1)
    ys = np.arange(SIZE[1])
    z = BORE + (100.0 - (ys - Y0) / S) - 100.0
    row = np.clip(np.round((z1 - z) * PX).astype(int), 0, r.shape[0] - 1)
    okr = (z >= z0) & (z <= z1)
    img = r[row][:, col].copy()
    img[~okr] = 0
    img[:, ~ok] = 0
    Image.fromarray(img, "RGBA").save(out)
    if len(sys.argv) > 3:
        subprocess.run([sys.executable, "-I", os.path.join(HERE, "photo_edges.py"), "ar57"] + sys.argv[3:6]
                       + ["-120", "160", out] + sys.argv[6:])


if __name__ == "__main__":
    main()
