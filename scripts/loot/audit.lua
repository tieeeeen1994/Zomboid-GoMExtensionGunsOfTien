local EXTEND, POOL, GUNS, ITEMS, OUT = ...      -- sets of full types: every gun, every item of the game and the mods
local GOM = [[C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media/lua/]]
-- this repo, from where the file was loaded (was a hard-coded C:/Users/Chen/... path)
local ROOT = debug.getinfo(1, "S").source:gsub("^@", ""):gsub("\\", "/"):match("^(.*)/scripts/loot/") .. "/Contents/mods/"
local GW = [[C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722064198/mods/Gunworks_gang_framework/42.13/media/lua/shared/]]
local PZ = [[C:/Program Files (x86)/Steam/steamapps/common/ProjectZomboid/media/lua/]]
local cache = {}
function require(name)
  if cache[name] then return cache[name] end
  if name:find("^MarzWeapons/OnCreate/") then local r = dofile(GOM .. "shared/" .. name .. ".lua"); cache[name] = r or true; return r end
  if name == "Distribution/Functions.lua" then local r = dofile(GW .. "../server/" .. name); cache[name] = r; return r end
  if name == "SpawnerSystems/ItemSpawnCore" then local r = dofile(GW .. name .. ".lua"); cache[name] = r; return r end
  if name:find("^GunsOfTien") then                      -- our own shared tables; files that need more of the game: true
    for _, mod in ipairs({ "GoMExtensionGunsOfTien", "GoMExtensionGunsOfTienPost93" }) do
      local path = ROOT .. mod .. "/42/media/lua/shared/" .. name .. ".lua"
      local file = io.open(path)
      if file then file:close(); local ok, r = pcall(dofile, path); cache[name] = ok and r or true; return cache[name] end
    end
  end
  cache[name] = true; return true
end
function newrandom() return { random = function(_, a, b) if b then return math.random(a, b) end return math.random(a) end } end
for _, name in ipairs({ "Items/Distribution_BinJunk", "Items/Distribution_ClosetJunk", "Items/Distribution_CounterJunk",
    "Items/Distribution_DeskJunk", "Items/Distribution_ShelfJunk", "Items/Distribution_SideTableJunk",
    "Vehicles/VehicleDistribution_GloveBoxJunk", "Vehicles/VehicleDistribution_SeatJunk",
    "Vehicles/VehicleDistribution_TrunkJunk" }) do dofile(PZ .. "server/" .. name .. ".lua") end      -- ClutterTables
BagsAndContainers = {}
local okb, eb = pcall(dofile, PZ .. "server/Items/Distribution_BagsAndContainers.lua")
dofile(PZ .. "server/Items/ProceduralDistributions.lua")
VehicleDistributions = VehicleDistributions or {}
pcall(dofile, PZ .. "server/Vehicles/VehicleDistributions.lua")
SuburbsDistributions = SuburbsDistributions or {}
dofile(PZ .. "shared/Definitions/AttachedWeaponDefinitions.lua")
for _, k in ipairs({"AmazonaSpear","StalkerKnife","PrepperHolster","HeadhunterRifle","DeadlyHeadhunterRifle","HECU_Gasmask_Rifle"}) do AttachedWeaponDefinitions[k] = AttachedWeaponDefinitions[k] or { weapons = {}, outfit = {} } end
dofile(GOM .. "shared/MarzWeapons/Definitions/AttachedWeaponDefinitions.lua")
SandboxVars = { MarzGuns = { LootMultiplier = 1, SpawnHighCapMags = true, VanillaWeaponReplacement = true, VanillaAmmoReplacement = true }, GunsOfTien = { ExtendLootAreas = EXTEND, OneGunPool = POOL } }
local handlers = {}
_G.__handlers = handlers
Events = setmetatable({}, { __index = function(_, k) return { Add = function(f) handlers[k] = handlers[k] or {}; table.insert(handlers[k], f) end } end })
ScriptManager = { instance = { getItem = function(_, name)
  return ITEMS[name] and { isRanged = function() return GUNS[name] == true end, getDisplayCategory = function() return "" end,
    getFullName = function() return name end, getName = function() return (name:gsub("^.-%.", "")) end } or nil end } }
dofile(GOM .. "server/MarzWeapons/Distribution/ItemInsertion.lua")
assert(pcall(dofile, ROOT .. "GoMExtensionGunsOfTien/42/media/lua/server/GunsOfTien/Loot.lua"))
dofile(ROOT .. "GoMExtensionGunsOfTien/42/media/lua/server/GunsOfTien/ExtendLootAreas.lua")
dofile(ROOT .. "GoMExtensionGunsOfTienPost93/42/media/lua/server/GunsOfTienPost93/Loot.lua")
dofile(ROOT .. "GoMExtensionGunsOfTien/42/media/lua/server/GunsOfTien/OneGunPool.lua")
for _, f in ipairs(handlers.OnPreDistributionMerge or {}) do f() end
for _, f in ipairs(handlers.OnPostDistributionMerge or {}) do pcall(f) end
for _, f in ipairs(handlers.OnInitGlobalModData or {}) do f() end
for _, f in ipairs(handlers.OnLoadMapZones or {}) do f() end
local out = io.open(OUT, "w")
out:write("BAGS\t", tostring(okb), "\t", tostring(eb), "\n")
local map = require("MarzWeapons/OnCreate/ItemSpawnerTable").ItemSpawnerMap
for k, list in pairs(map) do for i, alt in ipairs(list) do if alt[1] then for _, g in ipairs(alt[1].items) do out:write("SP\t", k, "\t", #list, "\t", i, "\t", #alt[1].items, "\t", g, "\n") end end end end
local rep = require("MarzWeapons/OnCreate/VanillaReplacerTable").VanillaWeaponMap
for k, list in pairs(rep) do for i, alt in ipairs(list) do for _, g in ipairs(alt[1].items) do out:write("RP\t", k, "\t", #list, "\t", i, "\t", #alt[1].items, "\t", g, "\n") end end end
local ammo = require("MarzWeapons/OnCreate/VanillaReplacerTable").VanillaAmmoMap
for k, list in pairs(ammo) do for i, alt in ipairs(list) do for _, g in ipairs(alt[1].items) do out:write("AP\t", k, "\t", #list, "\t", i, "\t", #alt[1].items, "\t", g, "\n") end end end
local function lists(prefix, t)
  for name, l in pairs(t) do
    if type(l) == "table" and type(l.items) == "table" then
      local rolls = l.rolls or 1
      for i = 1, #l.items - 1, 2 do out:write("PL\t", prefix, "\t", name, "\t", rolls, "\t", tostring(l.items[i]), "\t", tostring(l.items[i+1]), "\n") end
    end
  end
end
lists("pd", ProceduralDistributions.list); lists("bd", BagsAndContainers)
for name, v in pairs(VehicleDistributions) do if type(v) == "table" and type(v.items) == "table" then lists("vd", { [name] = v }) end end
for k, d in pairs(AttachedWeaponDefinitions) do
  if type(d) == "table" and type(d.weapons) == "table" and k ~= "attachedWeaponCustomOutfit" then
    out:write("SD\t", k, "\t", tostring(d.chance or 0), "\t", tostring(d.daySurvived or 0), "\t", table.concat(d.outfit or {}, ","), "\t", table.concat(d.weaponLocation or {}, ","), "\n")
    for _, w in ipairs(d.weapons) do out:write("SW\t", k, "\t", w, "\n") end
  end
end
for name, o in pairs(AttachedWeaponDefinitions.attachedWeaponCustomOutfit) do
  local ids = {}
  for _, w in ipairs(o.weapons) do for k, d in pairs(AttachedWeaponDefinitions) do if d == w then ids[#ids+1] = k end end end
  out:write("CO\t", name, "\t", tostring(o.chance), "\t", tostring(o.maxitem or 1), "\t", table.concat(ids, ","), "\n")
end
out:close()
