"""A side photo in the frame the specs are written in: real mm, y forward (muzzle right), z up, with a grid.

    PYTHONPATH=<opencv-headless, scipy> py rectify.py DUMP.pkl PHOTO OUT.png [--flip] [--skip NODE,..] [--only y0,y1,z0,z1]
        [--map "px,py=y,z px,py=y,z"] [--view y0,y1,z0,z1] [--scale PX_A_MM] [--rot DEG] [--bg]

DUMP.pkl comes from core.py --dump. Without --map the photo's outline (plain background) is fitted over the committed
model's by overlap (--skip leaves nodes out, --only fits over a part of the gun). The model's outline is drawn in red.
"""
import argparse
import pickle

import cv2
import numpy as np
from scipy.optimize import minimize

A = argparse.ArgumentParser()
A.add_argument("dump"), A.add_argument("photo"), A.add_argument("out")
A.add_argument("--flip", action="store_true"), A.add_argument("--skip", default=""), A.add_argument("--only"), A.add_argument("--map")
A.add_argument("--view"), A.add_argument("--scale", type=float, default=3.0), A.add_argument("--thr", type=int, default=30)
A.add_argument("--rot", type=float), A.add_argument("--quiet", action="store_true"), A.add_argument("--gain", type=float, default=1.0)
a = A.parse_args()
nodes = pickle.load(open(a.dump, "rb"))
polys = [np.asarray(V)[list(f)][:, 1:] for n, sh in nodes.items() if n not in a.skip.split(",") for V, F in sh for f in F]
allp = np.concatenate(polys)
y0, z0 = allp.min(0) - 15
y1, z1 = allp.max(0) + 15
im = cv2.imdecode(np.fromfile(a.photo, np.uint8), cv2.IMREAD_UNCHANGED)
if im.ndim == 2:
    im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
if im.shape[2] == 4:
    al = im[..., 3:] / 255.0
    im = (im[..., :3] * al + 255 * (1 - al)).astype(np.uint8)
if a.flip:
    im = im[:, ::-1].copy()


def model(s, box):
    q = np.zeros((int((box[3] - box[2]) * s), int((box[1] - box[0]) * s)), np.uint8)
    for p in polys:
        cv2.fillPoly(q, [np.round(np.stack([(p[:, 0] - box[0]) * s, (box[3] - p[:, 1]) * s], 1) * 8).astype(np.int32)], 255, cv2.LINE_8, 3)
    return q


def warp(M, img, s, box, border=(255, 255, 255)):
    """M maps photo px -> (y, z) mm; to pixels of the output."""
    T = np.array([[s, 0, -box[0] * s], [0, -s, box[3] * s], [0, 0, 1]])
    return cv2.warpAffine(img, (T @ np.vstack([M, [0, 0, 1]]))[:2], (int((box[1] - box[0]) * s), int((box[3] - box[2]) * s)), flags=cv2.INTER_AREA if s * abs(M[0, 0]) < 1 else cv2.INTER_CUBIC, borderValue=border)


box = (y0, y1, z0, z1)
if a.map:
    P = [tuple(map(float, q.split(","))) for t in a.map.split() for q in t.split("=")]
    (p1, m1, p2, m2) = P[:4]
    dp, dm = complex(p2[0] - p1[0], -(p2[1] - p1[1])), complex(m2[0] - m1[0], m2[1] - m1[1])
    r = dm / dp                                                      # similarity: scale and turn
    M = np.array([[r.real, r.imag, 0], [r.imag, -r.real, 0]])
    M[:, 2] = np.array(m1) - M[:, :2] @ np.array(p1)
else:
    b = np.median(np.concatenate([im[0], im[-1], im[:, 0], im[:, -1]]), 0)
    mask = (np.abs(im.astype(int) - b).max(2) > a.thr).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(mask)
    big = 1 + np.argmax(st[1:, 4])
    mask = (lab == big).astype(np.uint8) * 255
    X, Y, W, H = st[big][:4]
    s = 1.0
    m = model(s, box) > 0
    om = np.zeros_like(m)
    if a.only:
        q = list(map(float, a.only.split(",")))
        om[int((z1 - q[3]) * s):int((z1 - q[2]) * s), int((q[0] - y0) * s):int((q[1] - y0) * s)] = True
    else:
        om[:] = True

    def mat(p):
        k, r = p[0], np.radians(p[3])
        c, d = k * np.cos(r), k * np.sin(r)
        return np.array([[c, d, p[1]], [d, -c, p[2]]])

    def cost(p):
        w = warp(mat(p), mask, s, box, 0) > 127
        return 1 - (w & m & om).sum() / max(1, ((w | m) & om).sum())
    best = None
    ry0, rz0 = allp.min(0)
    ry1, rz1 = allp.max(0)
    for k in (ry1 - ry0) / W * np.array([.8, .87, .94, 1, 1.07, 1.15, 1.25]):
        for fy in (0, .5, 1):
            for fz in (0, .5, 1):
                p = [k, ry0 - k * X + fy * ((ry1 - ry0) - k * W), rz1 + k * Y - fz * ((rz1 - rz0) - k * H), 0]
                c = cost(p)
                if best is None or c < best[0]:
                    best = (c, p)
    p = best[1]
    for step in (1, .3):
        simplex = np.array([p] + [np.add(p, d) for d in np.diag([p[0] * .04 * step, 12 * step, 12 * step, 1.5 * step])])
        p = minimize(cost, p, method="Nelder-Mead", options=dict(initial_simplex=simplex, maxiter=160, xatol=1e-4, fatol=1e-5)).x
    M = mat(p)
    print("overlap %.3f, %.4f mm/px, turn %.2f" % (1 - cost(p), p[0], p[3]))
print("map:", " ".join("%.1f,%.1f=%.1f,%.1f" % (*q, *(M @ np.array([*q, 1]))) for q in ((0, 0), (im.shape[1], 0))))
s = a.scale
if a.view:
    box = tuple(map(float, a.view.split(",")))
out = warp(M, im, s, box)
if a.gain != 1:
    out = np.clip(255 * (out / 255.0) ** (1 / a.gain), 0, 255).astype(np.uint8)
if not a.quiet:
    g = out.copy()
    for step, al in ((10, .25), (50, .7)):
        for v in np.arange(np.ceil(box[0] / step) * step, box[1], step):
            cv2.line(g, (int((v - box[0]) * s), 0), (int((v - box[0]) * s), out.shape[0]), (255, 120, 0) if step == 50 else (200, 170, 60), 1)
        for v in np.arange(np.ceil(box[2] / step) * step, box[3], step):
            cv2.line(g, (0, int((box[3] - v) * s)), (out.shape[1], int((box[3] - v) * s)), (255, 120, 0) if step == 50 else (200, 170, 60), 1)
        out = (out * (1 - al) + g * al).astype(np.uint8) if step == 10 else (out * .45 + g * .55).astype(np.uint8)
    cs, _ = cv2.findContours(model(s, box), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(out, cs, -1, (0, 0, 255), 1)
    st = 20 if s >= 2.4 else 50
    for v in np.arange(np.ceil(box[0] / st) * st, box[1], st):
        for yy in (12, out.shape[0] - 4):
            cv2.putText(out, "%d" % v, (int((v - box[0]) * s) + 1, yy), 0, .42, (180, 0, 160), 1, cv2.LINE_AA)
    for v in np.arange(np.ceil(box[2] / st) * st, box[3], st):
        for xx in (1, out.shape[1] - 30):
            cv2.putText(out, "%d" % v, (xx, int((box[3] - v) * s) - 1), 0, .42, (180, 0, 160), 1, cv2.LINE_AA)
cv2.imencode(".png", out)[1].tofile(a.out)
