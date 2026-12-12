"""One Gun Pool (server/GunsOfTien/OneGunPool.lua) against GoM's real spawner code and the real loot tables, set up by
scripts/loot/audit.lua: one kit per gun, the guns a zombie gets by where they hang and a gun case by its size, GoM's lists back afterwards.

    py tests/one_gun_pool_test.py <lupa dir> [--kits]      (--kits prints every gun's kit)
"""
import glob
import os
import re
import sys
import tempfile

sys.path.insert(0, sys.argv[1])
import lupa  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOMS = r"C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media/scripts"
PZS = r"C:/Program Files (x86)/Steam/steamapps/common/ProjectZomboid/media/scripts"
guns = {}
items = {}
for f in glob.glob(PZS + "/**/*.txt", recursive=True):
    for name in re.findall(r"\n\s*item\s+(\S+)", open(f, encoding="utf-8", errors="replace").read()):
        items["Base." + name] = True
for f in glob.glob(GOMS + "/**/*.txt", recursive=True) + glob.glob(ROOT + "/Contents/mods/*/42/media/scripts/**/*.txt",
                                                                  recursive=True):
    text = open(f, encoding="utf-8", errors="replace").read()
    module = re.search(r"module\s+(\w+)", text)
    if module:
        items.update({module.group(1) + "." + name: True for name in re.findall(r"\n\s*item\s+(\S+)", text)})
    for item in re.finditer(r"\n\s*item\s+(\w+)\s*\{(.*?)\n\s*\}", text, re.S):
        if re.search(r"SubCategory\s*=\s*Firearm", item.group(2)):
            guns[module.group(1) + "." + item.group(1)] = re.search(r"AttachmentType\s*=\s*(\w+)", item.group(2)).group(1)

TEST = r'''
local HOLDS, PRINT = ...
local map = require("MarzWeapons/OnCreate/ItemSpawnerTable").ItemSpawnerMap
local vanilla = require("MarzWeapons/OnCreate/VanillaReplacerTable").VanillaWeaponMap
local function fire(event) for _, f in ipairs(__handlers[event]) do f() end end
local function isClientStub() return false end
isClient, isServer = isClientStub, isClientStub
function instanceof(object, class) return object.class == class end
local luaType = type                    -- a Java item is no table (GoM's splitNewItems asks)
function type(v) return luaType(v) == "table" and rawget(v, "getFullType") and "userdata" or luaType(v) end
function instanceItem(name)
  local modData = {}
  return { getFullType = function() return name end, getModData = function() return modData end,
           getContainer = function(self) return self.container end, getWorldItem = function(self) return self.worldItem end, setWorldItem = function() end,
           getAttachmentType = function() return HOLDS[name] end }
end
local function zombie(name, location)
  local z = { class = "IsoZombie", atDeath = {} }
  local entry = { item = instanceItem(name) }
  function entry:getItem() return self.item end
  function entry:getLocation() return location end
  local list = { isEmpty = function() return false end, size = function() return 1 end, get = function() return entry end,
                 getLocation = function(_, item) return item == entry.item and location or nil end }
  function z:getAttachedItems() return list end
  function z:setAttachedItem(_, item) entry.item = item end
  function z:addItemToSpawnAtDeath(item) self.atDeath[#self.atDeath + 1] = item end
  return z, entry
end

-- the pool: one kit per gun, the same list everywhere, other spawners left alone
local pool = map["MarzGuns.World_Russian_Rifle_Spawner"]
assert(pool == map["MarzGuns.Zombie_Police_SMG_Spawner"] and pool == vanilla["Base.Pistol"])
for _, key in ipairs({ "World_Ordnance_Spawner", "World_Suppressor_Spawner", "World_HighCap_AR_Magazine_Spawner",
                       "World_Optics_Reflex_Spawner", "World_Bayonet_Spawner" }) do
  assert(map["MarzGuns." .. key] and map["MarzGuns." .. key] ~= pool, key)
end
local seen = {}
for _, kit in ipairs(pool) do
  local gun = kit[1].items[1]
  assert(#kit[1].items == 1 and HOLDS[gun] and not seen[gun], gun)
  seen[gun] = true
  assert(#kit >= 2, gun .. " has no ammunition")
  local text = {}
  for i = 2, #kit do
    local group = kit[i]
    assert(group.minAmountChance <= group.maxAmountChance and group.amountChance == group.maxAmountChance, gun)
    for _, item in ipairs(group.items) do assert(not HOLDS[item], gun .. " kit gives the gun " .. item) end
    text[#text + 1] = table.concat(group.items, ",") .. " " .. group.minAmountChance .. "-" .. group.maxAmountChance
  end
  if PRINT then print(gun, table.concat(text, " | ")) end
end
for _, gun in ipairs({ "GunsOfTien.PKM", "GunsOfTienPost93.SAIGA12", "MarzGuns.AK47", "MarzGuns.PYTHON" }) do
  assert(seen[gun], gun)
end

-- zombies, through GoM's own SyncZombieAttachments: spawners and vanilla guns alike
for _, case in ipairs({ { "Holster Right", { Holster = true, HolsterSmall = true } }, { "Holster Ankle", { HolsterSmall = true } },
                        { "Rifle On Back", { Rifle = true } }, { "Big Weapon On Back", { Rifle = true } } }) do
  for _, name in ipairs({ "MarzGuns.World_Russian_Rifle_Spawner", "Base.Pistol" }) do
    local got, count = {}, 0
    for _ = 1, 3000 do
      local z, entry = zombie(name, case[1])
      MarzGuns_OnCreate.SyncZombieAttachments(z)
      local gun = entry.item:getFullType()
      assert(case[2][HOLDS[gun]], case[1] .. " holds " .. gun)
      if not got[gun] then got[gun] = true; count = count + 1 end
    end
    local want = 0
    for gun in pairs(seen) do if case[2][HOLDS[gun]] then want = want + 1 end end
    assert(count == want, case[1] .. ": " .. count .. " of " .. want .. " guns")
  end
end
assert(map["MarzGuns.World_Russian_Rifle_Spawner"] == pool and vanilla["Base.Pistol"] == pool)

-- containers, through GoM's own SelectItem / VanillaReplace: { bag (nil = a crate), capacity, gun kinds }
local SMALL = { Holster = true, HolsterSmall = true }
for _, case in ipairs({ { "PistolCase1", 4, SMALL }, { "Bag_ProtectiveCaseSmall_Revolver2", 4, SMALL }, { "Purse", 6, SMALL },
                        { "RifleCase3", 7, { Rifle = true } }, { "Bag_ShotgunCaseCloth", 7, { Rifle = true } },
                        { "Bag_ALICEpack_Army", 25, { Holster = true, HolsterSmall = true, Rifle = true } },
                        { nil, 5, SMALL, "GloveBox" }, { nil, 20, SMALL, "sidetable" }, { nil, 50, SMALL, "inventorymale" },
                        { nil, 50, { Holster = true, HolsterSmall = true, Rifle = true } } }) do
  for name, spawn in pairs({ ["MarzGuns.World_Army_Rifle_Spawner"] = "SelectItem", ["Base.Pistol"] = "VanillaReplace" }) do
    local got, count = {}, 0
    for _ = 1, 4000 do
      local content = {}
      local bag = case[1] and { getType = function() return case[1] end } or nil
      local container = { getParent = function() return nil end, getContainingItem = function() return bag end,
        getCapacity = function() return case[2] end, getType = function() return case[4] or "crate" end, setDirty = function() end, setDrawDirty = function() end,
        AddItem = function(_, item) content[#content + 1] = item; return item end, DoRemoveItem = function() end }
      local item = instanceItem(name)
      item.container = container
      MarzGuns_OnCreate[spawn](item)
      local gun = content[1]:getFullType()
      assert(case[3][HOLDS[gun]], tostring(case[1]) .. " holds " .. gun)
      if not got[gun] then got[gun] = true; count = count + 1 end
    end
    local want = 0
    for gun in pairs(seen) do if case[3][HOLDS[gun]] then want = want + 1 end end
    assert(count == want, tostring(case[1]) .. ": " .. count .. " of " .. want .. " guns")
  end
end

-- pockets, through GoM's ResolveZombieInventorySpawners, and guns lying in the world
for _ = 1, 500 do
  local item, got = instanceItem("Base.AssaultRifle"), nil
  local z = zombie("Base.Crowbar", "Rifle On Back")
  function z:removeAttachedItem() end
  function z:getInventory()
    return { getItems = function() return { size = function() return 1 end, get = function() return item end } end,
      AddItem = function(_, new) got = got or new; return new end, DoRemoveItem = function() end,
      setDirty = function() end, setDrawDirty = function() end }
  end
  MarzGuns_OnCreate.ResolveZombieInventorySpawners(z)
  assert(SMALL[HOLDS[got:getFullType()]], "pockets hold " .. got:getFullType())
end
for name, kinds in pairs({ ["Base.Revolver_Short"] = SMALL, ["Base.Shotgun"] = { Rifle = true } }) do
  for _ = 1, 500 do
    local got = nil
    local square = { AddWorldInventoryItem = function(_, new) got = got or new end }
    local item = instanceItem(name)
    item.worldItem = { getSquare = function() return square end, getOffX = function() end, getOffY = function() end,
      getOffZ = function() end, removeFromWorld = function() end, removeFromSquare = function() end }
    MarzGuns_OnCreate.VanillaReplace(item)
    assert(kinds[HOLDS[got:getFullType()]], name .. " gives " .. got:getFullType())
  end
end
local z, entry = zombie("Base.Crowbar", "Rifle On Back")        -- nothing to swap
MarzGuns_OnCreate.SyncZombieAttachments(z)
assert(entry.item:getFullType() == "Base.Crowbar")
for _ = 1, 200 do                                                -- Bandits' types stay GoM's
  local t = MarzGuns_OnCreate.ComputeVanillaReplacementType("Base.Pistol")
  assert(t == "MarzGuns.M92FS" or t == "MarzGuns.GLOCK17", t)
end

-- ammunition: every box and carton from the pool's calibres, by how many guns use them; loose rounds stay GoM's
local ammo = require("MarzWeapons/OnCreate/VanillaReplacerTable").VanillaAmmoMap
local function drawn(name, times)
  local got = {}
  for _ = 1, times do
    local content = {}
    local item = instanceItem(name)
    item.container = { getParent = function() return nil end, getContainingItem = function() return nil end,
      getType = function() return "crate" end, getCapacity = function() return 50 end, setDirty = function() end,
      setDrawDirty = function() end, DoRemoveItem = function() end,
      AddItem = function(_, new) content[#content + 1] = new; return new end }
    MarzGuns_OnCreate.VanillaReplace(item)
    assert(#content == 1, name)
    local box = content[1]:getFullType()
    got[box] = (got[box] or 0) + 1
  end
  return got
end
for _, pack in ipairs({ "Box", "Carton" }) do
  local got = drawn("Base.Bullets9mm" .. pack, 30000)
  for _, calibre in ipairs({ "MarzGuns.762x39", "MarzGuns.545x39", "MarzGuns.9x39", "MarzGuns.762x54", "GunsOfTien.9x18",
                             "GunsOfTien.762x25", "GunsOfTien.22LR", "MarzGuns.9x19", "MarzGuns.44", "MarzGuns.3030" }) do
    assert(got[calibre .. "_" .. pack], calibre .. "_" .. pack)
  end
  assert(got["MarzGuns.12Gauge_" .. pack .. "_Slug"] and got["MarzGuns.12Gauge_" .. pack .. "_Buckshot"])
  for box, n in pairs(got) do
    assert(box:find("_" .. pack, 1, true) and not box:find("40mm", 1, true) and not box:find("2Bore", 1, true), box)
    assert(box == "MarzGuns.9x19_" .. pack or n < got["MarzGuns.9x19_" .. pack], box)
    assert(box:match("_" .. pack .. "$") or box:find("12Gauge", 1, true), box .. " is a special load")
    assert(ScriptManager.instance:getItem(box), box)
    if PRINT and pack == "Box" then print(box, n / 300 .. "%") end
  end
end
assert(drawn("Base.Bullets9mm", 50)["SWMG.9x19_Bullet"] == 50)

-- the boxes mods put straight into the loot lists went to the pool too (but another mod's), and come back
local function count(wanted)
  local n, seenItems = 0, {}
  for _, lists in ipairs({ ProceduralDistributions.list, VehicleDistributions, BagsAndContainers, SuburbsDistributions }) do
    for _, list in pairs(lists) do
      local entries = type(list) == "table" and list.items
      if type(entries) == "table" and not seenItems[entries] then
        seenItems[entries] = true
        for i = 1, #entries - 1, 2 do if entries[i] == wanted then n = n + 1 end end
      end
    end
  end
  return n
end
for _, box in ipairs({ "MarzGuns.223_Box", "MarzGuns.50_Box", "MarzGuns.4570_Carton", "GunsOfTien.22LR_Box" }) do
  assert(count(box) == 0, box .. " left in the lists")
end
assert(count("GunsOfTien.556x45Box200_M249") > 0)                -- a belt box is no box of rounds
fire("OnPreDistributionMerge")
assert(count("MarzGuns.223_Box") > 0 and count("GunsOfTien.22LR_Box") > 0, "list entries not put back")

-- next world: option off gives GoM's lists back, vanilla guns stay out while GoM does not replace them
local function nextWorld()
  fire("OnPreDistributionMerge"); fire("OnInitGlobalModData"); fire("OnLoadMapZones")
end
SandboxVars.GunsOfTien.OneGunPool = false
nextWorld()
assert(#vanilla["Base.Pistol"] == 2 and map["MarzGuns.World_Russian_Rifle_Spawner"] ~= map["MarzGuns.Zombie_Police_SMG_Spawner"])
local before = #map["MarzGuns.World_Russian_Rifle_Spawner"]
SandboxVars.GunsOfTien.OneGunPool = true
SandboxVars.MarzGuns.VanillaWeaponReplacement = false
nextWorld()
assert(#vanilla["Base.Pistol"] == 2 and map["MarzGuns.World_Russian_Rifle_Spawner"] == map["MarzGuns.Zombie_Police_SMG_Spawner"])
SandboxVars.GunsOfTien.OneGunPool = false
nextWorld()
assert(#map["MarzGuns.World_Russian_Rifle_Spawner"] == before, "kits left behind")
assert(ammo["Base.Bullets9mmBox"][1][1].items[1] == "MarzGuns.9x19_Box" and #ammo["Base.Bullets9mmBox"] == 1)
SandboxVars.GunsOfTien.OneGunPool = true
SandboxVars.MarzGuns.VanillaAmmoReplacement = false
nextWorld()
assert(#ammo["Base.Bullets9mmBox"] == 1, "ammunition pooled while GoM does not replace it")
return #pool
'''
for extend in (False, True):
    lua = lupa.LuaRuntime()
    lua.execute("return loadfile([[%s]])" % os.path.join(ROOT, "scripts", "loot", "audit.lua"))(
        extend, True, lua.table_from({g: True for g in guns}), lua.table_from(items), os.path.join(tempfile.gettempdir(), "one_gun_pool.tsv"))
    n = lua.execute("return load(...)", TEST)(lua.table_from(guns), "--kits" in sys.argv and not extend)
    print("Extend Loot Areas %s: %d guns, OK" % ("on" if extend else "off", n))
