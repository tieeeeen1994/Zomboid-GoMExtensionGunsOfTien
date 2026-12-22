"""Which photo shows a gun as our model stands, and how far the outlines agree.

    py scripts/audit/match_photos.py RENDER_DIR OUT.json [--deep MODEL.onnx] [GUN ...]

RENDER_DIR = render_guns.py's output. Every photo of references/<folder> with a plain background is masked by its
border colour (--deep: the others too, with the ISNet background model), then laid over the model's side mask at the
scale and place where they overlap best. Written per gun: the best photos, [IoU, path, flipped, scale, x, y].
The IoU is a filter, not the verdict: another magazine, stock state or optic on the photo lowers it.
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import cv2
import numpy as np

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FOLDERS = {"AUG": "aug", "AUGA3": "aug_variants", "AUGPARA": "aug_variants", "AUGHBAR": "aug_variants", "BIZON": "bizon", "BIZON201": "bizon",
           "BIZON207": "bizon", "FIVESEVEN": "fiveseven", "MP7A1": "mp7", "MP7A2": "mp7", "P90TR": "p90", "SCARL": "scar", "SCARH": "scar",
           "UMP45": "ump", "UMP9": "ump", "MINIUZI": "uzi", "MICROUZI": "uzi", "UZI_2H": "uzi", "TMP": "steyr_tmp", "TT33": "tt", "PPK": "ppk22",
           "VECTOR45": "vector", "VECTOR9": "vector", "VECTORCRB": "vector", "VECTORSDP": "vector", "MK11": "sr25", "MDR223": "mdr", "MDR308": "mdr",
           "HK416QR22": "hk416_22", "HK417S": "hk417", "RPK74": "rpk", "GALIL_ARM": "galil", "GALIL_SAR": "galil", "A91M": "a91", "A91M_GL": "a91",
           "A91MPROTO": "a91", "A91MPROTO_GL": "a91", "AR57ULTC": "ar57", "BANSHEE5": "mk57", "BANSHEE8": "mk57", "DEAGLEAUTO": "deagle",
           "GROZA1": "groza", "GROZA2": "groza", "GROZA4": "groza", "GROZAGL": "groza", "F2000TAC": "f2000", "F2000GL": "f2000", "M18": "m17",
           "M250A1": "m250", "R1022": "ruger1022", "R1022INTL": "ruger1022", "SA24": "sa26", "SP101_2": "sp101", "SP101_3": "sp101",
           "SP101_22": "sp101", "SKORPION": "skorpion"}
SAME = {"UZI_2H", "A91M_GL", "A91MPROTO_GL", "GROZAGL_GP25", "F2000GL_LG1"}      # the same body as another entry
W = 256
net = None


def crop(m):
    ys, xs = np.where(m)
    return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], (xs.min(), ys.min())


def photo_mask(path, deep=None):
    im = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_UNCHANGED)
    if im is None or im.ndim < 2 or min(im.shape[:2]) < 120 or max(im.shape[:2]) < 380 or max(im.shape[:2]) > 9000:
        return None
    if im.ndim == 2:
        im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if im.shape[2] == 4 and (im[..., 3] < 10).mean() > 0.15:
        m = im[..., 3] > 100
    else:
        im = im[..., :3]
        f = 700.0 / max(im.shape[:2])
        sm = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
        b = 4
        edge = np.concatenate([sm[:b].reshape(-1, 3), sm[-b:].reshape(-1, 3), sm[:, :b].reshape(-1, 3), sm[:, -b:].reshape(-1, 3)]).astype(float)
        bg = np.median(edge, 0)
        if (np.abs(edge - bg).max(1) < 22).mean() > 0.88:
            d = np.abs(sm.astype(float) - bg).max(2)
            m = d > 34
            m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        elif deep:
            global net
            if net is None:
                import onnxruntime as ort
                o = ort.SessionOptions()
                o.intra_op_num_threads = 4
                net = ort.InferenceSession(deep, o, providers=["CPUExecutionProvider"])
            x = cv2.resize(im[..., ::-1], (1024, 1024)).astype(np.float32) / 255.0 - 0.5
            y = net.run(None, {net.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0, 0]
            y = (y - y.min()) / (np.ptp(y) + 1e-6)
            m = cv2.resize(y, (sm.shape[1], sm.shape[0])) > 0.5
        else:
            return None
    m = m.astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    if n < 2:
        return None
    big = st[1:, 4].max()
    m = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 0.12 * big]).astype(np.uint8)
    if m.mean() < 0.02 or m.mean() > 0.85:
        return None
    return m


def small(m, w=W):
    c, _ = crop(m)
    f = w / max(c.shape)
    return cv2.resize(c.astype(np.float32), (max(8, round(c.shape[1] * f)), max(8, round(c.shape[0] * f))), interpolation=cv2.INTER_AREA) > 0.5


def align(photo, model, scales):
    """Best (IoU, scale, x, y) of `model` over `photo` (bool masks)."""
    N = 768
    P = np.zeros((N, N), np.float32)
    oy, ox = (N - photo.shape[0]) // 2, (N - photo.shape[1]) // 2
    P[oy:oy + photo.shape[0], ox:ox + photo.shape[1]] = photo
    F, ap, best = np.fft.rfft2(P), photo.sum(), (0, 1, 0, 0)
    for s in scales:
        g = cv2.resize(model.astype(np.float32), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        if max(g.shape) >= N:
            continue
        G = np.zeros((N, N), np.float32)
        G[:g.shape[0], :g.shape[1]] = g > 0.5
        c = np.fft.irfft2(F * np.conj(np.fft.rfft2(G)), (N, N))
        i = np.unravel_index(np.argmax(c), c.shape)
        inter = c[i]
        iou = inter / (ap + G.sum() - inter)
        if iou > best[0]:
            y, x = [(k - N if k > N // 2 + 200 else k) for k in i]
            best = (float(iou), float(s), int(x - ox), int(y - oy))
    return best


def job(a):
    path, guns, deep = a
    out = []
    try:
        m = photo_mask(path, deep)
        if m is None:
            return out
        p = small(m)
        if p.mean() > 0.9 or p.shape[1] < p.shape[0]:
            return out
        for g, mask in guns:
            for flip in (False, True):
                r = align(p[:, ::-1] if flip else p, mask, np.linspace(0.72, 1.36, 17))
                out.append((g, r[0], path, flip) + r[1:])
    except Exception as e:                       # a broken download is no reason to stop
        print("skip", path, e, file=sys.stderr)
    return out


def main():
    a = sys.argv[1:]
    rdir, outp, a = a[0], a[1], a[2:]
    deep = None
    if a and a[0] == "--deep":
        deep, a = a[1], a[2:]
    names = [f[:-10] for f in os.listdir(rdir) if f.endswith("_right.png") and not f.startswith("FixedBayonet")]
    names = [n for n in names if n not in SAME and (not a or n in a)]
    folders = {}
    for n in names:
        im = cv2.imread(os.path.join(rdir, n + "_right.png"), cv2.IMREAD_UNCHANGED)
        folders.setdefault(FOLDERS.get(n, n.lower()), []).append((n, small(im[..., 3] > 100)))
    jobs = []
    for d, guns in folders.items():
        for base, dirs, files in os.walk(os.path.join(ROOT, "references", d)):
            dirs[:] = [x for x in dirs if x not in ("grids", "passes")]
            for f in files:
                if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and not re_skip(f):
                    jobs.append((os.path.join(base, f), guns, deep))
    best = {n: [] for n in names}
    cv2.setNumThreads(1)
    with ProcessPoolExecutor(4 if deep else 12) as ex:
        for res in ex.map(job, jobs, chunksize=8):
            for g, iou, path, flip, s, x, y in res:
                best[g].append((round(iou, 3), os.path.relpath(path, ROOT).replace(os.sep, "/"), flip, s, x, y))
    old = json.load(open(outp)) if os.path.exists(outp) else {}
    for n in names:
        old[n] = sorted(best[n], reverse=True)[:12]
    json.dump(old, open(outp, "w"), indent=1)
    for n in sorted(names):
        print("%-11s" % n, " ".join("%.2f" % r[0] for r in old[n][:4]), old[n][0][1] if old[n] else "NO PHOTO")


def re_skip(f):
    return f.startswith(("sheet", "contact", "grid", "crop"))


if __name__ == "__main__":
    main()
