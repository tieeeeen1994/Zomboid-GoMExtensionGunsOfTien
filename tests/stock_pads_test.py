"""StockPads.lua against Gunworks' real RateOfFire.lua: the pads cut the spread of automatic fire by 10%, and the item
scripts' MountOn lists are the guns the Lua draws them on.

    py tests/stock_pads_test.py <lupa dir>
"""
import os
import re
import sys

sys.path.insert(0, sys.argv[1])
import lupa  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
ROF = ("C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722064198/mods/Gunworks_gang_framework/42.13/"
       "media/lua/shared/WeaponSystems/Utils/RateOfFire.lua")
lua = lupa.LuaRuntime()
lua.execute("""
hits, tools, G = {}, {}, { POINTS = {}, LINES = {}, apply = function() end }
local SF = { Adjust = function(s, v) return { s, v } end, Set = function() end, RegisterModifierLayer = function() end }
package.preload["WeaponSystems/Utils/StatsFactory"] = function() return SF end
package.preload["WeaponSystems/Utils/CustomStatsAttachments"] = function()
    return { RegisterPart = function(p, m) hits[p] = m[1] end } end
package.preload["GunsOfTien/GoMAttachments"] = function() return G end
Gunworks_AttachAndDetach = { Check = { Screwdriver = "screwdriver" }, RegisterPartTools = function(t) tools = t end }
package.preload["GunworksUtils/GunworksAttachAndDetach"] = function() return true end
""")
src = open(ROF, encoding="utf-8").read()
head = src[:src.index("function RateOfFire.getMoodleSpreadMult")]
lua.execute("R = (function()\n" + re.sub(r"(?m)^.*require.*$", "", head) + "\nreturn RateOfFire end)()\n"
            'package.preload["WeaponSystems/Utils/RateOfFire"] = function() return R end')
pads = lua.execute(open(os.path.join(MEDIA, "lua/shared/GunsOfTien/StockPads.lua"), encoding="utf-8").read())
lua.execute('R.RegisterWeapon("gun", { enableSpread = true, sustainedSpread = 0.1, maxSpread = 2 })')
spread = lua.eval("""function(part)
    local list = { size = function() return part and 1 or 0 end, get = function() return { getFullType = function() return part end } end }
    local sp = R.getSpreadProfile({ getFullType = function() return "gun" end, getAllWeaponParts = function() return list end,
        getAmmoType = function() return { getItemKey = function() end } end }, { getVariableBoolean = function() return false end })
    return sp.sustainedSpread, sp.maxSpread end""")
assert spread(None) == (0.1, 2)
items = open(os.path.join(MEDIA, "scripts/GunsOfTien/items_butt_pads.txt"), encoding="utf-8").read()
for pad, guns in pads.PADS.items():
    a, b = spread(pad)
    assert abs(a - 0.09) < 1e-9 and abs(b - 1.8) < 1e-9, (pad, a, b)
    assert tuple(lua.globals().hits[pad].values()) == ("HitChance", 2)
    mount = re.search(r"item %s \{.*?MountOn\s*=\s*([^,]+)," % pad.split(".")[1], items, re.S).group(1)
    assert set(mount.split(";")) == set(guns.keys()), (pad, mount)
    for gun, model in guns.items():
        line = lua.globals().G.LINES[gun][1]
        assert (line[1], line[2], line[3]) == (pad, model, "recoilpad") and lua.globals().G.POINTS[gun].recoilpad
assert lua.eval('tools.RecoilPad[1] == "screwdriver"')
print("all passed")
