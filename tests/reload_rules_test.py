"""Our guns that borrow a Guns of Marz reload play it by GoM's rules (static, no Lua needed).

GoM's ReloadAnims.lua gives some reload animations Gunworks rules (withRules); a gun of ours that takes the animation
without the rule reloads differently from GoM's own. Found 2026-12-22: the Colt 635 had missed its AR rule and the
SV-98 / SV-99 the bolt rifles' keepActionWhenStopped. Checked, per GoMReloads call in both mods' shared Lua:
- an animation GoM uses with rules: ours names the same rules (in the call or later in the file, as RSh12.lua);
- "boltaction" (GoM's nodes that no GoM gun uses): keepActionWhenStopped, as every GoM bolt rifle;
- "boltCatchAfterEmptyInsert": the file also registers its gun with HoldOpen.lua, or the rule never applies.

Run: py tests/reload_rules_test.py      Break (should print FAILED): py tests/reload_rules_test.py drop"""
import glob
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REL = "3722134990/mods/GunsOfMarz/42.16/media/lua/shared/MarzWeapons/Registries/ReloadsAndAnims/ReloadAnims.lua"
GOM = next(p for p in ("C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/" + REL,
                       os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/" + REL))
           if os.path.exists(p))

wanted = dict(re.findall(r'withRules\(\s*(?:nonM|m)agazineProfile\("(\w+)"[^)]*\),\s*"(\w+)"\)',
                         open(GOM, encoding="utf-8").read()))
assert wanted.get("ar15_rifle") and wanted.get("revolver_reload"), "GoM's ReloadAnims.lua changed shape: %s" % wanted
wanted["boltaction"] = "keepActionWhenStopped"

calls, bad = 0, 0
for f in glob.glob(os.path.join(ROOT, "Contents/mods/*/42/media/lua/shared/**/*.lua"), recursive=True):
    if os.path.basename(f) == "GoMReloads.lua":
        continue
    code = re.sub(r"--[^\n]*", "", re.sub(r"--\[\[.*?\]\]", "", open(f, encoding="utf-8").read(), flags=re.S))
    if "drop" in sys.argv:
        code = code.replace("boltCatchAfterEmptyInsert", "")
    for anim in re.findall(r'\.(?:nonMagazineP|p)rofile\(\s*"(\w+)"', code):
        calls += 1
        rule = wanted.get(anim)
        if rule and not re.search(r'rules\s*=\s*"%s"' % rule, code):
            bad += 1
            print("%s: %s without GoM's rules \"%s\"" % (os.path.basename(f), anim, rule))
    if '"boltCatchAfterEmptyInsert"' in code and "HoldOpen" not in code:
        bad += 1
        print("%s: the bolt catch rule, but not registered with HoldOpen" % os.path.basename(f))
assert calls > 30, "only %d reload calls found" % calls
print("%d reloads, %s" % (calls, "FAILED: %d" % bad if bad else "all follow GoM's rules"))
sys.exit(1 if bad else 0)
