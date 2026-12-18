"""GoM's high-capacity magazine spawners keep GoM's own magazines at their rate (server/GunsOfTien/Loot.lua,
raiseHighCapWeights) against GoM's real ItemSpawnerTable and both mods' real Loot.lua: for every spawner, list weight
x the share of a roll that gives a GoM magazine is plain GoM's x High-Capacity Magazine Loot (%), over two worlds.

    py tests/highcap_weights_test.py [main] [percent]      (main = without Post-93; percent 100 by default)
"""
import os
import sys

import lupa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/")
GOM = "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/42.16/media/lua"
MAIN = ROOT + "/Contents/mods/GoMExtensionGunsOfTien/42/media/lua"
POST = ROOT + "/Contents/mods/GoMExtensionGunsOfTienPost93/42/media/lua"

TEST = r'''
local GOM, MAIN, POST, withPost, percent = ...
local loaded, handlers = {}, {}
function require(name)
  if loaded[name] ~= nil then return loaded[name] end
  for _, root in ipairs({ GOM, MAIN, POST }) do
    for _, side in ipairs({ "shared", "server" }) do
      local f = loadfile(root .. "/" .. side .. "/" .. name .. ".lua")
      if f then loaded[name] = f() or true return loaded[name] end
    end
  end
  loaded[name] = true           -- vanilla's distribution files: the tables below
  return true
end
Events = setmetatable({}, { __index = function(t, event)
  handlers[event] = handlers[event] or {}
  local e = { Add = function(f) table.insert(handlers[event], f) end }
  rawset(t, event, e)
  return e
end })
local function fire(event) for _, f in ipairs(handlers[event] or {}) do f() end end
ScriptManager = { instance = { getItem = function() return { getName = function() return "x" end,
  getFullName = function() return "x" end } end } }
SandboxVars = { GunsOfTien = { HighCapMagLootPercent = percent }, MarzGuns = { LootMultiplier = 1 } }
local SPAWNERS = { "AR", "Russian", "Tactical", "Oldies" }
local function name(s) return "MarzGuns.World_HighCap_" .. s .. "_Magazine_Spawner" end
local shared = { name("AR"), 2 }                          -- two bag lists, one items array
ProceduralDistributions = { list = { A = { items = {} } } }
VehicleDistributions = { B = { items = {} } }
BagsAndContainers = { C = { items = shared }, D = { items = shared } }
SuburbsDistributions = {}
AttachedWeaponDefinitions = {}
for _, s in ipairs(SPAWNERS) do
  for _, items in ipairs({ ProceduralDistributions.list.A.items, VehicleDistributions.B.items }) do
    items[#items + 1] = name(s)
    items[#items + 1] = 3
  end
end

local map = require("MarzWeapons/OnCreate/ItemSpawnerTable").ItemSpawnerMap
-- the share of a roll of `spawner` that gives one given GoM magazine, summed over GoM's magazines
local function gomShare(spawner)
  local share = 0
  for _, alternative in ipairs(map[spawner]) do
    local gom = 0
    for _, item in ipairs(alternative[1].items) do
      if item:sub(1, 9) == "MarzGuns." then gom = gom + 1 end
    end
    share = share + gom / #alternative[1].items / #map[spawner]
  end
  return share
end
local plain = {}
for _, s in ipairs(SPAWNERS) do plain[s] = gomShare(name(s)) end

assert(loadfile(MAIN .. "/server/GunsOfTien/Loot.lua"))()
if withPost then assert(loadfile(POST .. "/server/GunsOfTienPost93/Loot.lua"))() end

local out = {}
for world = 1, 2 do
  fire("OnPreDistributionMerge")
  fire("OnPostDistributionMerge")
  fire("OnInitGlobalModData")
  for _, s in ipairs(SPAWNERS) do
    local weight = ProceduralDistributions.list.A.items[2 * ({ AR = 1, Russian = 2, Tactical = 3, Oldies = 4 })[s]]
    local rate, want = weight * gomShare(name(s)), 3 * plain[s] * percent / 100
    assert(math.abs(rate - want) < 1e-9, s .. " world " .. world .. ": " .. rate .. " not " .. want)
    assert(VehicleDistributions.B.items[2 * ({ AR = 1, Russian = 2, Tactical = 3, Oldies = 4 })[s]] == weight, s)
    if world == 2 then out[#out + 1] = s .. " x" .. weight / 3 end
  end
  assert(shared[2] == ProceduralDistributions.list.A.items[2] / 3 * 2, "shared bag list raised once")
end
return table.concat(out, ", ")
'''

args = sys.argv[1:]
percent = next((int(a) for a in args if a.isdigit()), 100)
print(lupa.LuaRuntime().execute("return load(...)", TEST)(GOM, MAIN, POST, "main" not in args, percent))
print("ok")
