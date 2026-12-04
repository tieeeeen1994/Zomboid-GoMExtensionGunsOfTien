"""Recover the camera of an AN-94 photo from landmarks, and measure the magazine's cant on it.

    py -I scripts/post93/an94_camfit.py PHOTO_KEY OUT.npy

PHOTO_KEY is a key of PHOTOS below. Fits a pinhole camera (rotation, position, focal length; principal point at the
image centre) to landmark pairs: pixel in the photo <-> (lat, L, H) mm on the gun, lat + to the gun's RIGHT (a
right-handed frame x right, y forward = -L, z up), L / H as in build_an94.py (c_002's frame, bore at H 100). Then
projects the magazine's front-top at the well and its floorplate centre for cants 0-30 degrees about the bore line
through the feed lips (L 546, H 103) and prints the image direction of the well -> floorplate vector beside the
photo's. The vector cancels the fit's local offset, which the absolute position does not.

Two traps (2026-12-04): landmarks that all sit on the gun's centre plane cannot tell the camera's side (the mirror
solution fits as well): check the printed camera centre against the side the photo shows. And the Blender review
scene is the MIRROR image of the real gun (its +X is the gun's left with +Y forward and +Z up), so
an94_camrender.py mirrors it back. OUT.npy feeds an94_camrender.py.
"""

import sys

import numpy as np

# key: (photo, (w, h), [((u, v), (lat right, L, H)), ...], well px, floorplate centre px)
PHOTOS = {
    # references/an94/search/an_94_airsoft/10.jpg: studio, the right side from the front and a little below (a
    # dummy with another stock and handguard: only parts shared with c_002's gun are used)
    "a10": ("references/an94/search/an_94_airsoft/10.jpg", (2560, 1707), [
        ((2380, 592), (0, 4, 100)),            # muzzle lug
        ((1965, 460), (0, 120.5, 134)),        # front sight ring centre
        ((2271, 571), (11.5, 28, 102)),        # brake chambers' right faces, centre holes
        ((2165, 585), (11.5, 55.5, 102)),
        ((1812, 868), (4, 163, 61.5)),         # bayonet bracket's foot
        ((742, 1250), (13, 665, -22)),         # grip bottom, front and rear corners of its right face
        ((642, 1267), (13, 708, -24)),
        ((742, 662), (0, 613, 137)),           # rear sight top
        ((572, 922), (17, 692.3, 86.1)),       # hinge pin head
        ((768, 992), (12, 586.5, 61.2)),       # magazine catch pivot
        ((778, 1047), (0, 594.5, 35))],        # trigger guard's front foot
        (908, 910), (920, 1475)),
    # references/an94/search/an_94_airsoft/04.jpg: rusmilitary, a production gun (c_002's stock) from the front
    # left and below; all its landmarks are on the centre plane, the fit came out on the left as the photo shows
    "a04": ("references/an94/search/an_94_airsoft/04.jpg", (1000, 604), [
        ((38, 560), (0, 4, 100)), ((144, 392), (0, 120.5, 134)), ((905, 210), (0, 700, -26)),
        ((882, 20), (0, 926, 86)), ((985, 85), (0, 940, -3)),
        ((66, 518), (-11.5, 28, 102)), ((110, 490), (-11.5, 55.5, 102)),   # brake chambers' left faces
        ((276, 472), (0, 163, 61.5))],                                     # bayonet bracket's foot
        (675, 185), (832, 431)),
}
LIPS_L, LIPS_H = 546.0, 103.0
WELL, FOOT = (524.0, 78.6), (485.0, -67.0)       # c_002: the magazine's front-top at the well, floorplate centre


def rot(r):
    th = np.linalg.norm(r)
    if th < 1e-12:
        return np.eye(3)
    k = r / th
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K


def proj(p, X, W, H):
    c = X @ rot(p[:3]).T + p[3:6]
    return np.c_[p[6] * c[:, 0] / c[:, 2] + W / 2, p[6] * c[:, 1] / c[:, 2] + H / 2], c[:, 2]


def fit(uv, X, W, H):
    res = lambda p: (proj(p, X, W, H)[0] - uv).ravel()
    best, rng = None, np.random.default_rng(1)
    for _ in range(400):
        p = np.r_[rng.normal(0, 2, 3), rng.normal(0, 300, 2), rng.uniform(800, 4000), rng.uniform(2000, 12000)]
        for _ in range(200):
            r = res(p)
            J = np.empty((r.size, 7))
            for j in range(7):
                d = np.zeros(7)
                d[j] = 1e-6 * max(1, abs(p[j]))
                J[:, j] = (res(p + d) - r) / d[j]
            A = J.T @ J
            step = np.linalg.lstsq(A + 1e-3 * np.diag(np.diag(A)), -J.T @ r, rcond=None)[0]
            p = p + step
            if np.linalg.norm(step) < 1e-9:
                break
        r = res(p)
        if np.all(proj(p, X, W, H)[1] > 0) and p[6] > 0 and (best is None or r @ r < best[0]):
            best = (r @ r, p.copy())
    return best


def mag_point(L, H, cant):
    a, d = np.radians(cant), LIPS_H - H
    return [d * np.sin(a), -L, LIPS_H - d * np.cos(a)]


def main():
    key, out = sys.argv[1], sys.argv[2]
    _, (W, H), pairs, well, foot = PHOTOS[key]
    uv = np.array([q for q, _ in pairs], float)
    X = np.array([[lat, -L, h] for _, (lat, L, h) in pairs], float)
    e, p = fit(uv, X, W, H)
    print("rms %.1f px, f %.0f px, camera centre (right, forward, up) mm %s" % (
        np.sqrt(e / len(pairs)), p[6], np.round(-rot(p[:3]).T @ p[3:6])))
    for (q, m), r in zip(pairs, (proj(p, X, W, H)[0] - uv)):
        print("  ", q, m, np.round(r, 1))
    v = np.subtract(foot, well)
    print("photo well -> floorplate: %.1f deg" % np.degrees(np.arctan2(v[0], v[1])))
    for cant in range(0, 31, 2):
        a, b = proj(p, np.array([mag_point(*WELL, cant), mag_point(*FOOT, cant)]), W, H)[0]
        print("  cant %2d: %.1f deg" % (cant, np.degrees(np.arctan2(*(b - a)))))
    np.save(out, p)


main()
