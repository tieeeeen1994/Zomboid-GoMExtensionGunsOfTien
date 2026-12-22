"""The inventory icons of everything modelled again: old camera, old pose, new model (Python 3 + Pillow).

    py scripts/remodel/icons.py [--write] [--sheet DIR]

Runs the old icon scripts (scripts/make_*, scripts/post93/make_*) in a throwaway copy, so camera, stock, sights and
magazine are the shipped icon's (checked 2026-12-22: on the 3.37.2 models they give the shipped icons back). Two things
differ from running them by hand: a mesh that got a texture of its own (OWN_TEXTURE) is drawn with it (the old scripts
name the shared one), and the icon's brightness is brought down to the shipped one's (BASE), whose darkness the
user prefers. Only icons whose picture changes are written, and only with --write; --sheet writes old | new sheets.
"""
import glob
import io
import multiprocessing
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = "c7b9cb2a"                                             # 3.37.2: the icons the user wants matched
MODS = ("GoMExtensionGunsOfTien", "GoMExtensionGunsOfTienPost93")
# textures split off for the remodel: the old scripts still name the shared one
OWN_TEXTURE = re.compile(r"(BANSHEE[58]|BIZON207|VITYAZ|HK41[67]|P50|HARDPADS|(M7|ASH12)_magazines)\.png$")
SKIP = re.compile(r"workshop|loot|suppressor_preview|preview")
# brightness taken from another shipped icon: the AUG pad was nearly white, the real one is the P90 pad's black rubber
TONE_FROM = {"item_GunsOfTien_AUG_Stock_Pad.png": "item_GunsOfTien_P90_Stock_Pad.png"}
STEEL = re.compile(r"_Choke\.png$")                           # bare steel now: no blueing, own brightness
STEEL_TONE = 105.0


def script_textures(root):
    """{(mod, mesh file, node): texture path} from both mods' model scripts. A file kept in both mods (the SCAR's
    muzzle mount) has its own texture beside each copy, so the texture is looked for in the mesh's mod first."""
    out = {}
    for mod in MODS:
        for p in glob.glob(os.path.join(root, "Contents/mods", mod, "42/media/scripts/**/*.txt"), recursive=True):
            with open(p, encoding="utf8", errors="ignore") as fh:
                text = fh.read()
            for mesh, node, tex in re.findall(r"mesh\s*=\s*([\w/]+)\|(\w+)\s*,\s*texture\s*=\s*([\w/]+)", text):
                for home in MODS:
                    for m in (home,) + MODS:
                        png = os.path.join(root, "Contents/mods", m, "42/media/textures", tex + ".png")
                        if os.path.exists(png):
                            out.setdefault((home, mesh.rsplit("/", 1)[-1].lower(), node), png)
                            break
    return out


class Tris(list):
    src = None


def run(job):
    root, script = job
    sys.path[:0] = [os.path.join(root, "scripts"), os.path.join(root, "scripts", "post93")]
    sys.dont_write_bytecode = True
    os.chdir(root)
    import make_mp7_art as A
    if not hasattr(A, "_icons_textures"):
        A._icons_textures = textures = script_textures(root)
        load, attach, shade = A.load_game, A.attach, A.shade

        def load_game(path, node):
            t = Tris(load(path, node))
            stem = os.path.splitext(os.path.basename(path))[0].lower()
            t.src = (next((m for m in MODS if "/%s/" % m in path.replace(os.sep, "/")), None), stem, node)
            return t

        def attach_(tris, point):
            t = Tris(attach(tris, point))
            t.src = getattr(tris, "src", None)
            return t

        def shade_(objs, texes, *a, **k):
            texes, out = list(texes), []
            for tris, i in objs:
                png = textures.get(getattr(tris, "src", None))
                if png and OWN_TEXTURE.search(png):
                    texes.append(A.img(png))
                    i = len(texes) - 1
                out.append((tris, i))
            return shade(out, texes, *a, **k)
        A.load_game, A.attach, A.shade = load_game, attach_, shade_
    sys.argv = [script] + (["--icons"] if "hk417" in script else [])
    out, sys.stdout = sys.stdout, io.StringIO()
    try:
        runpy.run_path(script, run_name="__main__")
    except Exception as e:                                                   # reported and fatal in main()
        return "%s: %r" % (os.path.basename(script), e)
    finally:
        sys.stdout = out


def base_icon(name):
    mod = MODS["Post93" in name]
    for m in (mod,) + MODS:
        for ref in (BASE, "HEAD"):                                           # HEAD: icons younger than BASE
            r = subprocess.run(["git", "show", "%s:Contents/mods/%s/42/media/textures/%s" % (ref, m, name)], cwd=ROOT,
                               capture_output=True)
            if r.returncode == 0:
                return Image.open(io.BytesIO(r.stdout)).convert("RGBA")
    return None


def luminance(im):
    a = np.asarray(im).astype(float)
    solid = a[..., 3] > 200
    return (a[..., :3] @ [.299, .587, .114])[solid].mean()


def tone(im, name, old):
    a = np.asarray(im).astype(float)
    if STEEL.search(name):
        a[..., :3] = (a[..., :3] @ [.299, .587, .114])[..., None] * [1.0, .985, .95]
        want = STEEL_TONE
    else:
        want = luminance(base_icon(TONE_FROM[name]) if name in TONE_FROM else old)
    a[..., :3] *= min(1.0, want / luminance(Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA")))   # never lighter
    if "SLX68" in name:                                       # its black collar, blued by the light of GoM's all-black cans
        a[..., :3][a[..., 2] > a[..., 0]] *= .5
    return Image.fromarray(a.clip(0, 255).round().astype("uint8"), "RGBA")


def difference(a, b):
    a, b = (np.asarray(i).astype(float) for i in (a, b))
    if a.shape != b.shape:
        return 999.0
    return np.abs(a[..., :3] * a[..., 3:] / 255 - b[..., :3] * b[..., 3:] / 255).mean() + np.abs(a[..., 3] - b[..., 3]).mean()


def main():
    tmp = tempfile.mkdtemp(prefix="got_icons_")
    try:
        for d in ("scripts", "Contents", "docs"):
            shutil.copytree(os.path.join(ROOT, d), os.path.join(tmp, d), ignore=shutil.ignore_patterns("*.pyc", "*.jpg"))
        icons = {os.path.basename(p): p for p in glob.glob(tmp + "/Contents/mods/*/42/media/textures/*tem_*.png")}
        before = {n: os.stat(p).st_mtime_ns for n, p in icons.items()}
        jobs = []
        for s in glob.glob(tmp + "/scripts/make_*.py") + glob.glob(tmp + "/scripts/post93/make_*.py"):
            with open(s, encoding="utf8") as fh:
                text = fh.read()
            if re.search(r"make_mp7_art|make_2026_12_guns_art", text + s) and "make_ammo_art" not in text and not SKIP.search(
                    os.path.basename(s)):
                jobs.append((tmp, s))
        with multiprocessing.Pool(6, maxtasksperchild=1) as pool:
            errors = [e for e in pool.imap_unordered(run, jobs, 1) if e]
        if errors:
            sys.exit("\n".join(errors))
        changed = []
        for n, p in sorted(icons.items()):
            if os.stat(p).st_mtime_ns == before[n]:
                continue
            old, new = base_icon(n), Image.open(p).convert("RGBA")
            if old is None or difference(old, new) < 1.0:
                continue
            changed.append((n, old, tone(new, n, old)))
            if "--write" in sys.argv:
                changed[-1][2].save(os.path.join(ROOT, os.path.relpath(p, tmp)))
        print("%d icons %s" % (len(changed), "written" if "--write" in sys.argv else "would change (--write)"))
        if "--sheet" in sys.argv:
            sheets(changed, sys.argv[sys.argv.index("--sheet") + 1])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def sheets(changed, out):
    parts = r"Suppr|Muzzle|Hider|Brake|Comp|Choke|Mount|Stock|Cheek|Pad|Silencer|Booster|Riser|Magazine|Drum"
    font = ImageFont.truetype("arial.ttf", 13)
    for kind in ("guns", "parts"):
        rows = [c for c in changed if bool(re.search(parts, c[0])) == (kind == "parts")]
        rows.sort(key=lambda c: c[0].replace("Post93", "").lower())
        w, h, cols = 276, 156, 6
        im = Image.new("RGB", (cols * w, -(-len(rows) // cols) * h), (70, 72, 76))
        d = ImageDraw.Draw(im)
        for i, (n, a, b) in enumerate(rows):
            x, y = i % cols * w, i // cols * h
            for j, q in enumerate((a, b)):
                q = q.resize((128, 128), 0)
                im.paste(q, (x + 4 + j * 132, y + 2), q)
            d.text((x + w // 2, y + 142), re.sub(r"^item_GunsOfTien(Post93)?_|\.png$", "", n), fill=(235, 235, 235),
                   font=font, anchor="mm")
            d.line((x + w - 3, y, x + w - 3, y + h), fill=(40, 40, 40))
        im.save(os.path.join(out, "icons_new_%s.png" % kind))


if __name__ == "__main__":
    main()
