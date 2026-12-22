"""Texture painter of the remodel pass (called by core.py): packs one flat projection a side of every node, draws the
shells' materials with a height map, engraves the spec's details into it and shades edges, cracks and grain.

    py -I paint.py JOB.pkl      writes the PNG and JOB.pkl.uv
"""
import math
import pickle
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# name: (colour, grain, sheen) grain: speck | brush | wood | plain
MATS = {"steel": ((76, 77, 80), "speck"), "dark": ((42, 43, 45), "speck"), "black": ((24, 24, 25), "plain"), "park": ((70, 71, 70), "speck"),
        "alu": ((64, 65, 68), "speck"), "bare": ((112, 112, 110), "brush"), "poly": ((46, 47, 48), "pebble"), "rubber": ((34, 34, 35), "pebble"),
        "olive": ((88, 95, 80), "pebble"), "green": ((34, 84, 66), "pebble"), "tan": ((146, 122, 88), "pebble"), "fde": ((138, 116, 86), "pebble"),
        "wood": ((122, 74, 40), "wood"), "redwood": ((112, 52, 30), "wood"), "plum": ((74, 36, 34), "pebble"), "bakelite": ((142, 62, 28), "wood"),
        "orange": ((168, 62, 28), "pebble"), "brass": ((170, 130, 62), "brush"), "glass": ((26, 34, 44), "plain"), "clear": ((96, 82, 66), "plain"),
        "red": ((170, 40, 34), "plain"), "white": ((200, 200, 196), "plain"), "flat": (None, "speck"), "old": (None, "old")}
SS = 2
VIEWS = "LRTBFK"


def project(V, view):
    """(u right, v down, d towards the viewer) in mm."""
    x, y, z = V[..., 0], V[..., 1], V[..., 2]
    return {"L": (-y, -z, x), "R": (y, -z, -x), "T": (y, x, z), "B": (y, -x, -z), "F": (x, -z, y), "K": (-x, -z, -y)}[view]


def dec_uv(p, view):
    a, b = np.asarray(p, float).T
    return {"L": (-a, -b), "R": (a, -b), "T": (a, b), "B": (a, -b), "F": (a, -b), "K": (-a, -b)}[view]


def blur(a, m, s):
    """Gaussian blur over the mask only."""
    if s < .3:
        return a
    r = int(3 * s + 1)
    k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * s * s))
    k /= k.sum()

    def conv(q):
        for ax in (0, 1):
            pad = [(0, 0), (0, 0)]
            pad[ax] = (r, r)
            c = np.pad(q, pad)
            out = np.zeros_like(q)
            for i, w in enumerate(k):
                sl = [slice(None), slice(None)]
                sl[ax] = slice(i, i + q.shape[ax])
                out += w * c[tuple(sl)]
            q = out
        return q
    w = conv(m.astype(np.float32))
    return conv(np.where(m, a, 0).astype(np.float32)) / np.maximum(w, 1e-4)


def noise(shape, scale, rng, ay=1.0):
    h, w = shape
    n = rng.random((int(h / scale / ay) + 3, int(w / scale) + 3)).astype(np.float32)
    im = Image.fromarray(n).resize((w + int(2 * scale), h + int(2 * scale * ay)), Image.BICUBIC)
    return np.asarray(im)[:h, :w] - .5


def raster(uvd, attrs, w, h):
    """z-buffer of triangles: uvd (T, 3, 3) in pixels + depth, attrs (T, 3, A). Returns depth, tri index, attributes."""
    D = np.full((h, w), -1e9, np.float32)
    I = np.full((h, w), -1, np.int32)
    A = np.zeros((h, w, attrs.shape[2]), np.float32)
    for t in range(len(uvd)):
        (x0, y0, d0), (x1, y1, d1), (x2, y2, d2) = uvd[t]
        det = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(det) < 1e-9:
            continue
        a, b = max(0, int(min(x0, x1, x2) - .5)), min(w, int(max(x0, x1, x2) + 1.5))
        c, d = max(0, int(min(y0, y1, y2) - .5)), min(h, int(max(y0, y1, y2) + 1.5))
        if a >= b or c >= d:
            continue
        X, Y = np.meshgrid(np.arange(a, b) + .5, np.arange(c, d) + .5)
        l0 = ((y1 - y2) * (X - x2) + (x2 - x1) * (Y - y2)) / det
        l1 = ((y2 - y0) * (X - x2) + (x0 - x2) * (Y - y2)) / det
        l2 = 1 - l0 - l1
        z = l0 * d0 + l1 * d1 + l2 * d2
        m = (l0 >= -.002) & (l1 >= -.002) & (l2 >= -.002) & (z > D[c:d, a:b])
        if m.any():
            D[c:d, a:b][m] = z[m]
            I[c:d, a:b][m] = t
            A[c:d, a:b][m] = (l0[..., None] * attrs[t, 0] + l1[..., None] * attrs[t, 1] + l2[..., None] * attrs[t, 2])[m]
    return D, I, A


def pack(rects, W, H, s, gap=3):
    """Shelf packing of [(key, w mm, h mm)] at s px a mm; None when it does not fit."""
    out, x, y, row = {}, gap, gap, 0
    items = sorted(((k, w, h) for k, w, h in rects), key=lambda r: -r[2])
    todo = [(k, int(math.ceil(w * s)) + 1, int(math.ceil(h * s)) + 1) for k, w, h in items]
    free = [(0, 0, W, H)]                                            # guillotine: best short side fit
    for k, w, h in sorted(todo, key=lambda r: -max(r[1], r[2])):
        best = None
        for i, (fx, fy, fw, fh) in enumerate(free):
            if w + gap <= fw and h + gap <= fh:
                sc = min(fw - w, fh - h)
                if best is None or sc < best[0]:
                    best = (sc, i)
        if best is None:
            return None
        fx, fy, fw, fh = free.pop(best[1])
        out[k] = (fx + 1, fy + 1, w, h)
        w, h = w + gap, h + gap
        if fw - w < fh - h:
            free += [(fx + w, fy, fw - w, h), (fx, fy + h, fw, fh - h)]
        else:
            free += [(fx + w, fy, fw - w, fh), (fx, fy + h, w, fh - h)]
    return out


def behind(T, v, gap=9.0):
    """Which of these triangles (all facing v) lie more than gap mm behind another part over most of their face."""
    U, V, D = project(T, v)
    a, b = U.min(), V.min()
    P = np.stack([U - a, V - b, D], -1)
    w, h = int(U.max() - a) + 2, int(V.max() - b) + 2
    top, _, _ = raster(P, P[..., 2:], w, h)
    out = np.zeros(len(T), bool)
    for i, t in enumerate(P):
        (x0, y0, _), (x1, y1, _), (x2, y2, _) = t
        l = np.array([(a_, b_, 1 - a_ - b_) for a_ in np.linspace(.01, .97, 9) for b_ in np.linspace(.01, .98 - a_, 8)])
        q = l @ t
        hid = top[np.clip(q[:, 1].astype(int), 0, h - 1), np.clip(q[:, 0].astype(int), 0, w - 1)] - q[:, 2] > gap
        out[i] = hid.mean() > (0 if v in "FK" else .4) and abs((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)) > 8
    return out


def main():
    job = pickle.load(open(sys.argv[1], "rb"))
    W, H = job["size"]
    mats = dict(MATS)
    mats.update(job["mats"])
    rects, faces = [], {}
    SW = 10.0
    swatches = {}
    for name, n in job["nodes"].items():
        T = n["V"][n["F"]]
        nr = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        ln = np.linalg.norm(nr, axis=1)
        nr /= np.maximum(ln, 1e-9)[:, None]
        ax = np.where(np.abs(nr[:, 0]) > .42, 0, np.where(np.abs(nr[:, 2]) >= np.abs(nr[:, 1]) * .9, 2, 1))
        sg = nr[np.arange(len(nr)), ax] > 0
        view = np.where(ax == 0, np.where(sg, 0, 1), np.where(ax == 2, np.where(sg, 2, 3), np.where(sg, 4, 5)))
        n.update(tri=T, N=nr, view=view, area=ln / 2)
        n["sheets"] = []
        for vi, v in enumerate(VIEWS):
            sel = np.nonzero(view == vi)[0]
            if not len(sel):
                continue
            sheets = [(sel, 1.0, (name, v))]
            back = behind(T[sel], v)                                  # far behind other parts: painted on its own
            if back.any():
                sheets = [(sel[~back], 1.0, (name, v))]
                sheets += [(q, .6, (name, v, int(i))) for i in np.unique(n["S"][sel[back]]) for q in [sel[back & (n["S"][sel] == i)]]]
            for q, f, key in sheets:
                u, w, _ = project(T[q], v)
                n["sheets"].append((vi, v, q, f, key, (u.min(), w.min(), u.max() - u.min(), w.max() - w.min())))
                rects.append((key, (u.max() - u.min()) * f, (w.max() - w.min()) * f))
    used = sorted({(m, tuple(c or ())) for n in job["nodes"].values() for m, c in zip(n["mats"], n["rgbs"]) if m not in ()})
    keys = {}
    for m, c in used:
        keys[(m, c if m in ("old", "flat") else ())] = None
    for i, kk in enumerate(sorted(keys)):
        rects.append((("swatch", kk), 5.0, 5.0))
    lo, hi = .05, 12.0
    for _ in range(24):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pack(rects, W, H, mid) else (lo, mid)
    s, place = lo, pack(rects, W, H, lo)
    canvas = np.zeros((H * SS, W * SS, 3), np.float32)
    cover = np.zeros((H * SS, W * SS), bool)
    rng = np.random.default_rng(7)

    def base(mat, rgb, shape):
        c, grain = mats[mat][:2]
        c = np.array(c if c is not None else rgb, np.float32)
        q = np.ones(shape + (3,), np.float32) * c
        px = s * SS
        if grain == "wood":
            g = noise(shape, 26 * px, rng, .05) * .30 + noise(shape, 60 * px, rng, .035) * .34 + noise(shape, 5 * px, rng, .12) * .16
            q *= (1 + g)[..., None]
        elif grain == "pebble":
            q *= (1 + noise(shape, .8 * px, rng) * .16 + noise(shape, 18 * px, rng) * .10)[..., None]
        elif grain == "speck":
            q *= (1 + noise(shape, 1.0 * px, rng) * .08 + noise(shape, 24 * px, rng) * .14)[..., None]
        elif grain == "brush":
            q *= (1 + noise(shape, 14 * px, rng, .06) * .16)[..., None]
        return q

    olds = {}
    uvs = {}
    for name, n in job["nodes"].items():
        T, F, S = n["tri"], n["F"], n["S"]
        uv = np.zeros((len(F), 3, 2))
        if n["old"] not in olds:
            olds[n["old"]] = np.asarray(Image.open(n["old"]).convert("RGB")).astype(np.float32)
        old = olds[n["old"]]
        for vi, v, sel, scale, key, (u0, v0, wmm, hmm) in n["sheets"]:
            rx, ry, rw, rh = place[key]
            px = s * SS * scale
            pad = int(4 * px) if job.get("round") else 0              # round parts: shaded over the neighbouring views' faces too
            u0, v0 = u0 - pad / px, v0 - pad / px
            w, h = rw * SS + 2 * pad, rh * SS + 2 * pad
            U, Vv, Dd = project(T, v)
            P = np.stack([(U - u0) * px, (Vv - v0) * px, Dd], -1)
            D, I, A = raster(P[sel], n["UV"][sel], w, h)
            m = I >= 0
            tri = np.where(m, sel[np.maximum(I, 0)], 0)
            sh = np.where(m, S[tri], -1)
            col = np.zeros((h, w, 3), np.float32)
            for si in np.unique(sh[m]):
                q = sh == si
                mat = n["mats"][si]
                if mat == "old":
                    oh, ow = old.shape[:2]
                    uu, vv = A[q, 0] % 1 * ow - .5, (1 - A[q, 1] % 1) * oh - .5
                    a, b = np.floor(uu).astype(int), np.floor(vv).astype(int)
                    fu, fv = (uu - a)[:, None], (vv - b)[:, None]
                    g = lambda i, j: old[np.clip(j, 0, oh - 1), np.clip(i, 0, ow - 1)]
                    col[q] = (g(a, b) * (1 - fu) * (1 - fv) + g(a + 1, b) * fu * (1 - fv) + g(a, b + 1) * (1 - fu) * fv + g(a + 1, b + 1) * fu * fv)
                else:
                    ys, xs = np.nonzero(q)
                    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
                    col[y0:y1, x0:x1][q[y0:y1, x0:x1]] = base(mat, n["rgbs"][si], (y1 - y0, x1 - x0))[q[y0:y1, x0:x1]]
            # details
            bump = np.zeros((h, w), np.float32)
            gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
            for d in job["decals"]:
                if d["node"] != name or v not in d["view"] or (scale < 1 and not d.get("on")):
                    continue
                a, b = dec_uv(d["pts"], v)
                pts = [((p - u0) * px, (q - v0) * px) for p, q in zip(a, b)]
                im = Image.new("L", (w, h), 0)
                dr = ImageDraw.Draw(im)
                if d["kind"] == "poly":
                    dr.polygon(pts, fill=255)
                elif d["kind"] == "line":
                    lw = max(1, int(round(d["w"] * px)))
                    dr.line(pts, fill=255, width=lw, joint="curve")
                    if lw > 2:
                        for p in pts:
                            dr.ellipse((p[0] - lw / 2, p[1] - lw / 2, p[0] + lw / 2, p[1] + lw / 2), fill=255)
                elif d["kind"] == "text":
                    f = ImageFont.truetype("arialbd.ttf", max(4, int(d["h"] * px * 1.38)))
                    x0, y0, x1, y1 = dr.textbbox((0, 0), d["text"], font=f)
                    dr.text((pts[0][0] - (x0 + x1) / 2, pts[0][1] - (y0 + y1) / 2), d["text"], font=f, fill=255)
                    if d.get("flip"):                                # on a part the gun draws upside down
                        im = im.rotate(180, center=pts[0])
                k = np.asarray(im, np.float32) / 255 * m
                if d.get("on"):
                    ok = np.isin(sh, [i for i, q in enumerate(n["mats"]) if q in d["on"]])
                    k = k * ok
                if d.get("deep") is not None:                        # only on what lies at least this far out
                    k = k * (D >= d["deep"])
                if d.get("rgb"):
                    al = k[..., None] * d.get("alpha", .85)
                    col = col * (1 - al) + np.array(d["rgb"], np.float32) * al
                if d.get("mul"):
                    col *= (1 + k * (d["mul"] - 1))[..., None]
                if d.get("mat"):
                    q = k > .5
                    if q.any():
                        ys, xs = np.nonzero(q)
                        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
                        col[y0:y1, x0:x1][q[y0:y1, x0:x1]] = base(d["mat"], None, (y1 - y0, x1 - x0))[q[y0:y1, x0:x1]]
                amp = d.get("d", 0.0)
                if d.get("ribs"):
                    pitch, duty, ang = d["ribs"]
                    ang = math.radians(ang)
                    # the rib's own direction: 0 = ribs run up and down, 90 = along the gun
                    t = ((gx * math.cos(ang) + gy * math.sin(ang)) / px + (u0 * math.cos(ang) + v0 * math.sin(ang))) / pitch
                    t = (t if v != "L" else -t) % 1
                    k = k * np.clip((duty / 2 - np.abs(t - .5)) * pitch / .35 + .5, 0, 1)
                elif d.get("dots") or d.get("check"):
                    pitch = d.get("dots") or d.get("check")
                    a_ = (gx + gy) / px / pitch / math.sqrt(2) % 1
                    b_ = (gx - gy) / px / pitch / math.sqrt(2) % 1
                    k = k * (np.maximum(np.abs(a_ - .5), np.abs(b_ - .5)) * 2)
                elif d.get("stipple"):
                    k = k * np.clip(noise((h, w), d["stipple"] * px, rng) * 3 + .5, 0, 1)
                bump += amp * k
            mcol = m
            if pad:
                N = n["N"] @ np.array({"L": (1, 0, 0), "R": (-1, 0, 0), "T": (0, 0, 1), "B": (0, 0, -1), "F": (0, 1, 0), "K": (0, -1, 0)}[v])
                D2, _, _ = raster(P[N > .02], n["UV"][N > .02], w, h)
                m = m | (D2 > -1e8)
                D = np.where(D2 > -1e8, D2, D)
            # shading: contact shadow and edge light from the height map, relief from the details
            far = blur(np.where(m, D, 0), m, 3.2 * px)
            near = blur(np.where(m, D, 0), m, .9 * px)
            dd = np.where(m, D, 0)
            ao = np.clip((far - dd) / 6.0, 0, 1) * .42 + np.clip((near - dd) / 2.0, 0, 1) * .30
            mm = m.astype(np.float32)
            solid = blur(mm, np.ones_like(m), .8 * px)
            edge = np.clip((dd - near) / 1.2, 0, 1) * .46 + np.clip(1 - solid, 0, .5) * .42
            sm = blur(bump, np.ones_like(m), max(.3, .22 * px))
            gv = np.zeros_like(sm)
            gv[1:-1] = (sm[2:] - sm[:-2]) * px / 2
            gu = np.zeros_like(sm)
            gu[:, 1:-1] = (sm[:, 2:] - sm[:, :-2]) * px / 2
            # light from above and a little from the muzzle end
            relief = np.clip(gv * .85 + np.abs(gu) * .10 - np.where(v == "L", gu, -gu) * .22, -.75, .95)
            sink = np.clip(-sm / 1.0, 0, 1) * .52
            lift = np.clip(sm, 0, 1) * .14
            col *= np.clip(1 - ao - sink + edge + lift + relief * 1.05, .16, 2.3)[..., None]
            m = mcol
            cy, cx = ry * SS, rx * SS
            cr = (slice(pad, h - pad), slice(pad, w - pad))
            canvas[cy:cy + rh * SS, cx:cx + rw * SS][m[cr]] = col[cr][m[cr]]
            cover[cy:cy + rh * SS, cx:cx + rw * SS] |= m[cr]
            # corners: this rectangle, or the material's swatch when other shells hide most of the face
            uv[sel, :, 0] = rx + (P[sel, :, 0] - pad) / SS
            uv[sel, :, 1] = ry + (P[sel, :, 1] - pad) / SS
            seen = np.bincount(I[m], minlength=len(sel)) if m.any() else np.zeros(len(sel))
            want = n["area"][sel] * np.abs(n["N"][sel][:, [0, 0, 2, 2, 1, 1][vi]]) * px * px
            hid = np.nonzero((seen < .35 * want) & (want > 3))[0]
            for i in hid:                                             # hidden: what covers it, is it another material?
                p = P[sel[i], :, :2].mean(0).astype(int)
                if not (0 <= p[1] < h and 0 <= p[0] < w) or sh[p[1], p[0]] < 0:
                    continue
                if pad and D[p[1], p[0]] - P[sel[i], :, 2].mean() < 1.5 * px:   # flush under it: what shows is its own
                    continue
                a, b = n["mats"][sh[p[1], p[0]]], n["mats"][S[sel[i]]]
                ca, cb = n["rgbs"][sh[p[1], p[0]]], n["rgbs"][S[sel[i]]]
                ca = mats[a][0] or ca
                cb = mats[b][0] or cb
                if np.abs(np.subtract(ca, cb)).max() > 14:
                    kk = (b, tuple(n["rgbs"][S[sel[i]]] or ()) if b in ("old", "flat") else ())
                    sx, sy, sw_, sh_ = place[("swatch", kk)]
                    uv[sel[i]] = [(sx + 1, sy + 1), (sx + sw_ - 1, sy + 1), (sx + sw_ - 1, sy + sh_ - 1)]
        uvs[name] = np.stack([uv[..., 0] / W, 1 - uv[..., 1] / H], -1)
    for key, (x, y, w, h) in place.items():
        if key[0] == "swatch":
            mat, rgb = key[1]
            canvas[y * SS:(y + h) * SS, x * SS:(x + w) * SS] = base("flat" if mat == "old" else mat, rgb or (60, 60, 60), (h * SS, w * SS))
            cover[y * SS:(y + h) * SS, x * SS:(x + w) * SS] = True
    for _ in range(4 * SS):                                          # bleed over the gaps
        c = np.zeros_like(canvas)
        k = np.zeros(cover.shape, np.float32)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            r = np.roll(cover, (dy, dx), (0, 1))
            c += np.roll(canvas, (dy, dx), (0, 1)) * r[..., None]
            k += r
        new = ~cover & (k > 0)
        canvas[new] = c[new] / k[new][:, None]
        cover |= new
    canvas[~cover] = canvas[cover].mean(0)
    im = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8)).resize((W, H), Image.BOX)
    im.save(job["out"], optimize=True)
    pickle.dump(uvs, open(sys.argv[1] + ".uv", "wb"))
    print("  painted %.2f px/mm" % s)


main()
