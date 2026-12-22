"""Rebuild every gun that has a spec here (or the ones named), 4 at a time. Guns that write the same mesh or texture
file go in one Blender, and naming one of them builds them all: a gun left out would get its old model back.
py scripts/remodel/build_all.py [GUN...]"""
import concurrent.futures as cf, os, re, subprocess, sys

BL = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
CORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "core.py")


def run(*a):
    r = subprocess.run([BL, "-b", "--factory-startup", "--python-exit-code", "1", "-P", CORE, "--", *a], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout + r.stderr


code, out = run("--files")
groups = []
for name, files in re.findall(r"^FILES (\S+) (.+)$", out, re.M):
    names, have = [name], set(files.strip().split("|"))
    for g in [g for g in groups if g[1] & have]:
        groups.remove(g)
        names, have = g[0] + names, have | g[1]
    groups.append((names, have))
want = set(sys.argv[1:])
assert groups and not code and want <= {n for g in groups for n in g[0]}, out[-3000:]
groups = [g for g in groups if not want or want & set(g[0])]
bad = 0
with cf.ThreadPoolExecutor(4) as ex:
    for (names, _), (code, out) in zip(groups, ex.map(lambda g: run(*g[0]), groups)):
        print("FAILED" if code else "ok", ",".join(names), out[-1500:] if code else "", flush=True)
        bad += bool(code)
sys.exit(bad)
