"""StockAmmo.lua against vanilla's real setReloadSpeed: a gun with ammunition on its stock loads 15% faster, racks as
before, on top of an ammo strap; the holder and the cheek pads exclude each other.

    py tests/stock_ammo_test.py <lupa dir>
"""
import os
import re
import sys

sys.path.insert(0, sys.argv[1])
import lupa  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PZ = r"C:/Program Files (x86)/Steam/steamapps/common/ProjectZomboid/media/lua/shared/TimedActions/ISReloadWeaponAction.lua"
src = open(PZ, encoding="utf-8").read()
vanilla = src[src.index("function ISReloadWeaponAction.setReloadSpeed"):src.index("-- Add some vars we gonna use")]
ours = open(os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media/lua/shared/GunsOfTien/StockAmmo.lua"),
            encoding="utf-8").read()
lua = lupa.LuaRuntime()
lua.execute("""
ISReloadWeaponAction, Perks, MoodleType, AmmoType = {}, {}, {}, { SHOTGUN_SHELLS = 1 }
ItemBodyLocation, ItemTag = { AMMO_STRAP = 1 }, { RELOAD_FAST_BULLETS = 1, RELOAD_FAST_SHELLS = 2, RELOAD_FAST_MAGAZINES = 3 }
function instanceof() return true end
pairsOf, G = {}, { POINTS = {}, LINES = {}, apply = function() end }
package.preload["TimedActions/ISReloadWeaponAction"] = function() return true end
package.preload["GunsOfTien/GoMAttachments"] = function() return G end
package.preload["GunsOfTien/CheekPads"] = function() return { PADS = { pad = {} } } end
package.preload["WeaponSystems/Utils/UpgradeExclusives"] = function()
    return { SetExclusives = function(a, b) pairsOf[a .. "/" .. b] = true end } end
package.preload["MarzWeapons/OnCreate/AttachmentPointsTable"] = function()
    return { weaponAttachmentTablesAndChances = { ["MarzGuns.M24"] = { optionals = {} } } } end
function chr(holder, strap)
    local v = {}
    local gun = { getAmmoType = function() return 2 end, getMagazineType = function() end,
        getWeaponPart = function(_, t) return t == "Shellholder" and holder or nil end }
    return { getPerkLevel = function() return 5 end, getMoodles = function() return { getMoodleLevel = function() return 0 end } end,
        getPrimaryHandItem = function() return gun end, getWornItem = function() end, getVehicle = function() end,
        hasEquippedTag = function(_, t) return strap and t == 1 end, hasWornTag = function() return false end,
        setVariable = function(_, k, x) v[k] = x end, getVariableFloat = function(_, k, d) return v[k] or d end }
end
""")
lua.execute(vanilla)
lua.execute(ours)
speed = lua.eval("function(h, s, rack) local c = chr(h, s) ISReloadWeaponAction.setReloadSpeed(c, rack) return c:getVariableFloat('ReloadSpeed', 0) end")
for holder, strap, rack, want in ((None, False, False, 1.3), (True, False, False, 1.3 * 1.15), (True, True, False, 1.3 * 1.15 ** 2),
                                  (None, False, True, 1.0), (True, False, True, 1.0)):
    got = speed(holder, strap, rack)
    assert abs(got - want) < 1e-9, (holder, strap, rack, got, want)
assert lua.eval('pairsOf["GunsOfTien.Cartridge_Holder/pad"]')
assert lua.eval('require("MarzWeapons/OnCreate/AttachmentPointsTable").weaponAttachmentTablesAndChances["MarzGuns.M24"].optionals[1]') == "GunsOfTien.Cartridge_Holder:5"
assert lua.eval('#G.LINES["MarzGuns.MOSIN"]') == 1 and lua.eval('G.POINTS["GunsOfTien.MOSIN_SAWNBARREL"].shellholder ~= nil')
print("all passed")
