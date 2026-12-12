--[[
    Guns of Tien -- sandbox GunsOfTien.OneGunPool, "One Gun Pool" (off by default; user, 2026-12-13: "There's so many
    russian guns now ... Is there a way for us to actually make a union of all gun spawns into one big spawner?"):
    every gun has the same chance wherever a gun spawns.

    Why: a Guns of Marz spawner item picks one of its kits evenly, so each gun this mod and Post-93 add to a spawner
    makes the others in it rarer (the Russian one went from GoM's 4 kits to 32, in 12 loot lists), while about three
    quarters of all gun loot is the game's own guns, which GoM swaps for a few common ones (VanillaWeaponMap).

    How: no spawner item of our own. At OnLoadMapZones, after GoM, both mods and Extend Loot Areas filled the spawners
    (OnInitGlobalModData), every gun spawner's entry in GoM's ItemSpawnerMap and every gun in its VanillaWeaponMap is
    pointed at one list with one kit per gun. GoM looks the entry up at every spawn, so both follow. (A spawner item
    that gives another spawner item would not do on zombies: SyncZombieAttachments swaps an attached item once.)
    - A gun spawner is an entry with a gun (script isRanged()) in a kit's first group; the ordnance one (grenades) and
      the magazine, part and bayonet ones stay. Spawners of other kinds of mods (Heavy Ordnance's own table) too.
    - A gun in several kits (or twice, Extend Loot Areas' splits) counts once, with the kit of most
      groups (GoM swaps the game's pump shotgun for one without a single shell), then the smallest one (mercenaries'
      have up to 12 magazines). A kit that mixes magazines into its gun group (Zombie_Oldies' PPSh-41) is
      only used for a gun with no other.
    - The two tables count differently: the spawners' groups roll minAmountChance..maxAmountChance, the vanilla
      guns' 0..amountChance. The pool's kits carry both.
    - VanillaWeaponMap joins only while GoM's Vanilla Weapon Replacement is on, as GoM reads it only then.
    - Zombies: a gun attached to a zombie is drawn from the guns that fit where it hangs (AttachmentType: Holster and
      HolsterSmall in holsters, HolsterSmall at the ankle, the rest on backs). The script has no getter for it, so
      the guns are sorted once from instances, the first time one is needed.
    - Gun cases and small bags (user, 2026-12-13: "how about the gun cases?"): a rifle or shotgun case gives a long
      gun, a bag of capacity 6 or less (pistol and revolver cases 4, purses and handbags 6; rifle cases have 7) one
      that fits a holster. Both GoM spawn paths end in Gunworks' ItemSpawnCore.resolve, called through its table once
      the item lies in its container, so the kit is drawn again there. The ammunition a case's own loot list adds
      (9mm in PistolCase1...) stays: it is no part of the gun's entry.
    - Other small places (audit of every loot list, zombie slot and story, 2026-12-13): the containers where the game
      and GoM only ever put handguns (SMALL_PLACES; a dresser's one long gun entry, WardrobeGeneric's, is a wardrobe's)
      and pockets (a zombie's loose items, a corpse) give a holster gun too. A gun lying in the world (StoryClutter: a
      .38 under the pillow or on the hall table, a shotgun in the shed) follows the gun it replaces.
    - GoM's Bandits compatibility asks for a replacement type alone (no kit): it keeps GoM's own lists.

    Ammunition (user, 2026-12-13: "With the Unified new one, we can make ammo loot be just all ammo"; Normal and Extend
    Loot Areas keep their own): every box and carton the game spawns, which GoM swaps one for one (VanillaAmmoMap),
    is drawn from the boxes or cartons of the pool's guns instead, one entry per gun, so a calibre turns up as often as
    guns use it (9x19mm 22 guns, .44 one). That brings the calibres only found in gun kits into loose loot: 7.62x39,
    5.45x39, 9x39, 7.62x54R, 12.7x55 and 12 gauge slugs. Only the plain rounds in the kits, so no special loads; no
    40mm grenades and no 2 bore. Loose rounds and magazines stay GoM's.
    - GoM (.223, .308, .30-06, .50 AE, .45-70) and both mods (.22 LR, 5.7x28...) also put boxes straight into the loot
      lists beside the game's, which no swap reaches: at OnPostDistributionMerge those entries are turned into the
      game's shotgun shell box / carton (swapped like any other; nothing inserts beside that one) at the same weight,
      so the amount of ammunition stays the same. Post-93's 4.6x30mm (5% of 9mm in police, SWAT and gun store lists)
      is added after this file's handler and stays.
    - Only while GoM's Vanilla Ammo Replacement is on.

    Where guns spawn and how often is not changed (Gun Loot (%), GoM's Loot Multiplier and Extend Loot Areas decide
    that). The original entries are put back at OnPreDistributionMerge, which the next world fires before the other
    files undo and redo their additions in them.
--]]

require("Items/ProceduralDistributions")
require("Vehicles/VehicleDistributions")
require("Items/Distribution_BagsAndContainers")
require("MarzWeapons/OnCreate/ItemSpawner")
require("MarzWeapons/OnCreate/VanillaReplacer")
require("MarzWeapons/OnCreate/ZombieAttachmentReplacer")

local ItemSpawnCore = require("SpawnerSystems/ItemSpawnCore")
local spawnerTable = require("MarzWeapons/OnCreate/ItemSpawnerTable")
local replacerTable = require("MarzWeapons/OnCreate/VanillaReplacerTable")
local spawnerMap = type(spawnerTable) == "table" and spawnerTable.ItemSpawnerMap or {}
local vanillaMap = type(replacerTable) == "table" and replacerTable.VanillaWeaponMap or {}

local ammoMap = type(replacerTable) == "table" and replacerTable.VanillaAmmoMap or {}

local ORDNANCE = "MarzGuns.World_Ordnance_Spawner"
local SMALL_BAG = 6         -- capacity
local SMALL_PLACES = { GloveBox = true, sidetable = true, desk = true, dresser = true, fridge = true, freezer = true,
    stove = true, inventorymale = true, inventoryfemale = true }

local pool = nil            -- the kits, nil while the option is off
local inPool = {}           -- kit -> true
local slotPools = nil       -- { holster, ankle, back }, the same kits by where the gun is carried
local inHolster = {}        -- gun -> true, filled with slotPools
local originals = {}        -- { map, key, GoM's list }
local listEntries = {}      -- { items, index, the box the loot list had }

local function isEnabled(gomOption)
    local vars, gom = SandboxVars and SandboxVars.GunsOfTien, SandboxVars and SandboxVars.MarzGuns
    return vars ~= nil and vars.OneGunPool == true and (not gomOption or (gom ~= nil and gom[gomOption] == true))
end

local function isGun(fullType)
    local script = ScriptManager.instance:getItem(fullType)
    return script ~= nil and script:isRanged()
end

local function restore()
    for _, entry in ipairs(originals) do entry[1][entry[2]] = entry[3] end
    originals = {}
    pool, slotPools, inPool, inHolster = nil, nil, {}, {}
end

local function restoreLists()
    for _, entry in ipairs(listEntries) do entry[1][entry[2]] = entry[3] end
    listEntries = {}
end
Events.OnPreDistributionMerge.Add(restoreLists)

-- one kit per gun of a map's alternatives into `best` (gun -> { kit, size }), new guns into `order`
local function collect(list, best, order)
    local found = false
    for _, alternative in ipairs(list) do
        local first = alternative[1]
        local guns, mixed = {}, false
        for _, item in ipairs(first and first.items or {}) do
            if isGun(item) then guns[#guns + 1] = item else mixed = true end
        end
        if #guns > 0 then
            found = true
            local size = (mixed and 1000 or 0) - 100 * #alternative
            for i = 2, #alternative do
                size = size + (alternative[i].maxAmountChance or alternative[i].amountChance or 1)
            end
            for _, gun in ipairs(guns) do
                if not best[gun] then order[#order + 1] = gun end
                if not best[gun] or size < best[gun].size then best[gun] = { kit = alternative, size = size } end
            end
        end
    end
    return found
end

local function poolKit(gun, alternative)
    local kit = { { items = { gun }, minAmountChance = 1, maxAmountChance = 1, amountChance = 1 } }
    for i = 2, #alternative do
        local group = alternative[i]
        local max = group.maxAmountChance or group.amountChance or 1
        kit[i] = {
            items = group.items,
            minAmountChance = group.minAmountChance or (group.amountChance and 0) or 1,
            maxAmountChance = max,
            amountChance = max,
        }
    end
    return kit
end

-- the boxes of a kit's plain rounds, packed as `pack` ("_Box" or "_Carton")
local function ammoOf(kit, pack)
    local found = {}
    for i = 2, #kit do
        for _, item in ipairs(kit[i].items) do
            local name = (string.gsub(item, "_Carton", "_Box"))         -- the M60's kit has a carton
            if string.find(name, "_Box", 1, true) and not string.find(name, "40mm", 1, true) then
                name = (string.gsub(name, "_Box", pack))
                if ScriptManager.instance:getItem(name) then found[#found + 1] = name end
            end
        end
    end
    return found
end

local function poolAmmo()
    if not isEnabled("VanillaAmmoReplacement") then return end
    for suffix, pack in pairs({ Box = "_Box", Carton = "_Carton" }) do
        local list = {}
        for _, kit in ipairs(pool) do
            local items = ammoOf(kit, pack)
            if #items > 0 then list[#list + 1] = { { items = items, amountChance = 1 } } end
        end
        local keys = {}
        for key in pairs(ammoMap) do
            if #list > 0 and string.find(key, suffix .. "$") then keys[#keys + 1] = key end
        end
        for _, key in ipairs(keys) do
            originals[#originals + 1] = { ammoMap, key, ammoMap[key] }
            ammoMap[key] = list
        end
    end
end

local function apply()
    restore()
    if not isEnabled() then return end

    local best, order = {}, {}
    local keys = {}
    for key, list in pairs(spawnerMap) do
        if key ~= ORDNANCE and collect(list, best, order) then keys[#keys + 1] = { spawnerMap, key, list } end
    end
    if isEnabled("VanillaWeaponReplacement") then
        for key, list in pairs(vanillaMap) do
            if collect(list, best, order) then keys[#keys + 1] = { vanillaMap, key, list } end
        end
    end
    if #order == 0 then return end

    pool = {}
    for i, gun in ipairs(order) do
        pool[i] = poolKit(gun, best[gun].kit)
        inPool[pool[i]] = true
    end
    originals = keys
    for _, entry in ipairs(originals) do entry[1][entry[2]] = pool end
    print("[GunsOfTien] One Gun Pool: " .. tostring(#pool) .. " guns in " .. tostring(#originals) .. " spawners")
    poolAmmo()
end

Events.OnLoadMapZones.Add(apply)
Events.OnPreDistributionMerge.Add(restore)

-------------------------------------------------
-- Ammunition boxes put straight into the loot lists
-------------------------------------------------
local INSERTED = { ["MarzGuns.223"] = true, ["MarzGuns.308"] = true, ["MarzGuns.3006"] = true, ["MarzGuns.50"] = true,
    ["MarzGuns.4570"] = true }          -- GoM's; by name, as Guns of Yor's boxes are in GoM's module too
local SWAPPED = { Box = "Base.ShotgunShellsBox", Carton = "Base.ShotgunShellsCarton" }

local function swappedFor(name)
    if type(name) ~= "string" then return nil end
    for pack, base in pairs(SWAPPED) do
        local calibre = string.match(name, "^(.+)_" .. pack .. "$")
        if calibre and (INSERTED[calibre] or string.find(calibre, "GunsOfTien", 1, true) == 1) then return base end
    end
    return nil
end

local function swapListEntries()
    if not isEnabled("VanillaAmmoReplacement") then return end
    local seen = {}             -- several bag lists share one items array
    for _, lists in ipairs({ ProceduralDistributions.list, VehicleDistributions, BagsAndContainers,
                             SuburbsDistributions or {} }) do
        for _, list in pairs(lists) do
            local items = type(list) == "table" and list.items
            if type(items) == "table" and not seen[items] then
                seen[items] = true
                for i = 1, #items - 1, 2 do
                    local base = swappedFor(items[i])
                    if base then
                        listEntries[#listEntries + 1] = { items, i, items[i] }
                        items[i] = base
                    end
                end
            end
        end
    end
end

Events.OnPostDistributionMerge.Add(swapListEntries)

-------------------------------------------------
-- The guns that fit: holsters, backs, cases
-------------------------------------------------
local function fitting(slot)
    if slotPools then return slotPools[slot] end
    slotPools = { holster = {}, ankle = {}, back = {} }
    for _, kit in ipairs(pool) do
        local gun = kit[1].items[1]
        local item = instanceItem(gun)
        local attachment = item and item:getAttachmentType()
        if attachment == "Holster" or attachment == "HolsterSmall" then inHolster[gun] = true end
        if attachment == "HolsterSmall" then
            table.insert(slotPools.ankle, kit)
            table.insert(slotPools.holster, kit)
        elseif attachment == "Holster" then
            table.insert(slotPools.holster, kit)
        elseif item then
            table.insert(slotPools.back, kit)
        end
    end
    for name, list in pairs(slotPools) do
        if #list == 0 then slotPools[name] = pool end
    end
    return slotPools[slot]
end

local function slotOfContainer(container)
    local bag = container:getContainingItem()
    if not bag then return SMALL_PLACES[container:getType()] and "holster" or nil end
    local name = bag:getType()
    if string.find(name, "RifleCase", 1, true) or string.find(name, "ShotgunCase", 1, true) then return "back" end
    return container:getCapacity() <= SMALL_BAG and "holster" or nil
end

-- "holster" or "back" when every gun GoM gives for this item is of that kind
local function slotOfReplaced(fullType)
    fitting("holster")
    for _, entry in ipairs(originals) do
        if entry[2] == fullType then
            local small, long = false, false
            for _, alternative in ipairs(entry[3]) do
                for _, gun in ipairs(alternative[1].items) do
                    if inHolster[gun] then small = true else long = true end
                end
            end
            return small ~= long and (small and "holster" or "back") or nil
        end
    end
    return nil
end

local resolve = ItemSpawnCore.resolve
ItemSpawnCore.resolve = function(item, entry, ...)
    if entry and inPool[entry] then
        local container = item:getContainer()
        local slot = nil
        if container then
            slot = slotOfContainer(container)
        elseif item:getWorldItem() then
            slot = slotOfReplaced(item:getFullType())
        end
        if slot then entry = ItemSpawnCore.pickRandomItem(fitting(slot)) end
    end
    return resolve(item, entry, ...)
end

-------------------------------------------------
-- Zombies
-------------------------------------------------

local function poolFor(zombie, item)
    local location = zombie:getAttachedItems():getLocation(item)
    if not location then return fitting("holster") end        -- loose: its pockets
    location = string.lower(location)
    if string.find(location, "ankle", 1, true) then return fitting("ankle") end
    return fitting(string.find(location, "holster", 1, true) and "holster" or "back")
end

-- calls `fn(argument)` with map[key] answering `list`
local function callWith(map, key, list, fn, argument)
    local current = map[key]
    map[key] = list
    local ok, first, second = pcall(fn, argument)
    map[key] = current
    if not ok then
        print("[GunsOfTien] One Gun Pool: " .. tostring(first))
        return nil
    end
    return first, second
end

local zombieNow = nil       -- the zombie whose items GoM is swapping

for _, name in ipairs({ "SyncZombieAttachments", "ResolveZombieInventorySpawners" }) do
    local original = MarzGuns_OnCreate[name]
    MarzGuns_OnCreate[name] = function(zombie)
        if not pool or not instanceof(zombie, "IsoZombie") then return original(zombie) end
        zombieNow = zombie
        local ok, message = pcall(original, zombie)
        zombieNow = nil
        if not ok then print("[GunsOfTien] One Gun Pool: " .. tostring(message)) end
    end
end

for name, map in pairs({ ComputeSpawnerItem = spawnerMap, ComputeVanillaReplacement = vanillaMap }) do
    local original = MarzGuns_OnCreate[name]
    MarzGuns_OnCreate[name] = function(item)
        local key = zombieNow and item:getFullType()
        if not key or map[key] ~= pool then return original(item) end
        return callWith(map, key, poolFor(zombieNow, item), original, item)
    end
end

local vanillaType = MarzGuns_OnCreate.ComputeVanillaReplacementType
MarzGuns_OnCreate.ComputeVanillaReplacementType = function(fullType)
    if pool and vanillaMap[fullType] == pool then
        for _, entry in ipairs(originals) do
            if entry[1] == vanillaMap and entry[2] == fullType then
                return callWith(vanillaMap, fullType, entry[3], vanillaType, fullType)
            end
        end
    end
    return vanillaType(fullType)
end
