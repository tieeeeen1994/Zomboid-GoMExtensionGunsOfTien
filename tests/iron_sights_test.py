"""IronSights.lua on Gunworks' real ConditionalModel: no optic = the gun's own model, any optic (GoM's red dots and
scopes, another mod's too) = both sights folded (`_FD`, or `_FDX` where the optic's mount takes the rear sight's
spot), and every model the rules name exists in Post-93's model scripts.

    py tests/iron_sights_test.py <lupa dir>
"""
import glob
import os
import re
import sys

sys.path.insert(0, sys.argv[1])
import lupa  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
POST = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
GUNWORKS = glob.glob("C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722064198/mods/*/42.13/media/"
                     "lua/shared/WeaponSystems/Utils/ConditionalModel.lua") + glob.glob(os.path.expanduser(
                         "~/Library/Application Support/Steam/steamapps/workshop/content/108600/3722064198/mods/*/"
                         "42.13/media/lua/shared/WeaponSystems/Utils/ConditionalModel.lua"))
lua = lupa.LuaRuntime(unpack_returned_tuples=True)
lua.execute("""
local mods = { ["WeaponSystems/Utils/StatsFactory"] = { RegisterModifierLayer = function() end, Set = function() end } }
function require(name) return mods[name] end
function define(name, path) mods[name] = assert(loadfile(path))() return mods[name] end
function gun(fullType, optic)
    return { getFullType = function() return fullType end,
             getWeaponPart = function(_, slot)
                 if slot == "Scope" and optic then return { getFullType = function() return optic end } end
             end }
end
""")
g = lua.globals()
cm = g.define("WeaponSystems/Utils/ConditionalModel", GUNWORKS[0].replace("\\", "/"))
sights = g.define("IronSights", os.path.join(POST, "lua/shared/GunsOfTienPost93/IronSights.lua").replace("\\", "/"))
for extra in ("M7", "M8", "M250", "M250A1", "HK417", "HK417S", "HK416QR22", "AR57", "AR57ULTC", "BANSHEE5", "BANSHEE8"):        # registered in their own files
    sights.Register("GunsOfTienPost93." + extra)

models = set()
for path in glob.glob(os.path.join(POST, "scripts/GunsOfTienPost93/models_*.txt")):
    models.update(re.findall(r"^\s*model\s+(\S+)", open(path, encoding="utf-8").read(), re.M))
optics = list(sights.RED_DOTS.values()) + list(sights.SCOPES.values()) + ["OtherMod.Some_Sight"]
bad = []
for full in sorted(cm.Registry):
    name = full.split(".")[1]
    if cm.ResolveModel(g.gun(full, None)) != full:
        bad.append("%s: no optic gives %s" % (name, cm.ResolveModel(g.gun(full, None))))
    for optic in optics:
        got = cm.ResolveModel(g.gun(full, optic))
        if got not in (full + "_FD", full + "_FDX"):
            bad.append("%s + %s: %s" % (name, optic, got))
        elif got.split(".")[1] not in models:
            bad.append("%s + %s: no model %s" % (name, optic, got))
print("\n".join(bad) or "all passed (%d guns x %d optics)" % (len(list(cm.Registry)), len(optics)))
sys.exit(1 if bad else 0)
