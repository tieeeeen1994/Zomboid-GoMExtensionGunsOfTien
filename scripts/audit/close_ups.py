"""Trigger and guard of every gun, 230 mm wide from both sides, slits up to 3.5 mm in magenta (half a minute for all guns).

    py scripts/audit/close_ups.py ABS_OUT_DIR [GUN ...]

Writes <gun>_R.png / _L.png (5 px a mm) and sheet_NN.png: look at the sheets. A magenta spot is a fault unless a photo of
the real gun shows that opening; a notch where a curve meets a straight part and the trigger's tip over the guard are fine.
"""
import glob, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def blender():
    src = open(os.path.join(HERE, "render_guns.py"), encoding="utf-8").read()
    g = {"__file__": os.path.join(HERE, "render_guns.py"), "__name__": "lib"}
    exec(compile(src[:src.rindex("\nmain()")], "render_guns.py", "exec"), g)
    bpy, Matrix, Vector, K = g["bpy"], g["Matrix"], g["Vector"], 0.000603
    out, part, *only = sys.argv[sys.argv.index("--") + 1:]
    items = g["items"]
    guns = [n for n in items if n.startswith("GunsOfTien") and items[n]["sprite"] in g["models"] and not n.split(".")[1].startswith("FixedBayonet")
            and (not only or n.split(".")[1] in only)]
    for n in guns[int(part)::4]:
        g["_nodes"].clear(), g["_mats"].clear()
        cam = g["setup"]()
        g["assemble"](n)
        t = -1 if str(items[n]["two"]).lower() != "true" else 1      # pistol-held guns are modelled turned over
        for side, x in (("R", -1), ("L", 1)):
            d, up = Vector((x * t, 0, 0)), Vector((0, 0, t))
            m = Matrix((d.cross(up), up, -d)).transposed().to_4x4()
            m.translation = Vector((0, 75 * K, -12 * K * t)) - d * 2
            cam.matrix_world, cam.data.ortho_scale, cam.data.clip_end = m, 230 * K, 10
            r = bpy.context.scene.render
            r.resolution_x, r.resolution_y, r.filepath = 1150, 690, os.path.join(out, "%s_%s.png" % (n.split(".")[1], side))
            bpy.ops.render.render(write_still=True)


def thin(np, m, lim=17):
    out = np.zeros_like(m)
    for y, row in enumerate(m):
        q = np.diff(np.concatenate(([0], row.view(np.int8), [0])))
        for a, b in zip(np.nonzero(q == 1)[0], np.nonzero(q == -1)[0]):
            if a > 0 and b < len(row) and b - a <= lim:
                out[y, a:b] = True
    return out


def sheets(out):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    font, files = ImageFont.truetype("arial.ttf", 26), sorted(glob.glob(out + "/*_[RL].png"))
    for k in range(0, len(files), 12):
        sh = Image.new("RGB", (1920, 1536), "white")
        for i, f in enumerate(files[k:k + 12]):
            im = Image.open(f).convert("RGBA")
            bg = np.asarray(im)[..., 3] < 128
            a = np.array(Image.alpha_composite(Image.new("RGBA", im.size, (238, 140, 50, 255)), im).convert("RGB"))
            a = ((a / 255) ** .7 * 255).astype("uint8")
            a[thin(np, bg) | thin(np, bg.T.copy()).T] = (255, 0, 255)
            x, y = i % 3 * 640, i // 3 * 384
            sh.paste(Image.fromarray(a).resize((636, 380)), (x, y))
            ImageDraw.Draw(sh).text((x + 6, y + 4), os.path.basename(f)[:-4], fill="white", font=font, stroke_width=2, stroke_fill="black")
        sh.save(out + "/sheet_%02d.png" % (k // 12))


if "--" in sys.argv:
    blender()
else:
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    BL = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
    ps = [subprocess.Popen([BL, "-b", "--factory-startup", "--python-exit-code", "1", "-P", __file__, "--", out, str(p), *sys.argv[2:]], stdout=subprocess.DEVNULL) for p in range(4)]
    assert not any([p.wait() for p in ps])
    sheets(out)
