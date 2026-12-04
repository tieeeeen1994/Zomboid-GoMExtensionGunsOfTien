--[[
    Guns of Tien - Post-93 -- the Nikonov AN-94 (adopted 1997; user, 2026-12-04; model scripts/post93/build_an94.py,
    CLAUDE.md "AN-94"; items_an94.txt from gen_post93_guns.py an94()) in Gunworks' and Guns of Marz's registries.

    - GoM's AK-74 magazines ("545x39" profile: the 30 / 45 / 60 Bakelite and the 100 drum, drawn at our size);
    - the selector's three positions ("ОД 2 АВ" on the gun): Single, a two-round Burst, Auto. The real gun fires the
      first two rounds of a pull at 1800 rpm, then 600 (Wikipedia, Modern Firearms: the "blowback shifted pulse",
      the barrel and receiver recoiling in the stock while the second round leaves). Gunworks has one rate a gun, so
      RateOfFire.canFire is wrapped for this gun: the interval after the first round of a pull (Auto) or of a burst
      is 60000 / 1800 ms, every other one 60000 / 600; and RateOfFire.applySpreadOnShot adds no spread for the
      second round of the pair (both leave before the recoil reaches the shooter, which is the gun's whole point).
      A pull is new once 300 ms passed without a shot (600 rpm is 100 ms a round). Runs where Gunworks' attack hook
      runs (the shooter's client, or single player);
    - the charging handle rides on the bolt carrier (an AK-type long-stroke piston and carrier) and runs back 90 mm on
      each shot (GoM's AK bolt swap, AN94_BOLT at `bolt_fired`), closing on the empty chamber as an AK's (the main
      mod's RPK.lua wrapper, as the Grozas and the 9A-91);
    - reload: GoM's AK reload ("ak_rifle", as its AK-74 and our RPK-74), GoM's magazines in the off hand at our size
      (HandMagazines);
    - the stock folds onto the right side (Gunworks' folding stock). The gun's numbers are GoM's AK-74's, which has a
      fixed stock, so the deployed stock changes nothing and the folded one costs what GoM's AKS-74U stock gives
      (Aiming Time 4, Hit Chance 8%) and its spread (the 9A-91's lines the other way round);
    - GoM's AK side mount on the left dovetail (drawn as our AN94_MOUNT, the PKM's way) and every GoM optic on it,
      appended to their MountOn;
    - a found gun: the bolt, the stock deployed, GoM's AK-74 magazine chances (the Groza-2's), now and then an optic
      with the AK mount (":AM", the 9A-91's chances). The muzzle brake is fixed: no muzzle parts.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local Animations = require("WeaponSystems/Utils/Animations")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local GoMReloads = require("GunsOfTien/GoMReloads")
local HandMagazines = require("GunsOfTien/HandMagazines")
require("GunsOfTien/RPK")                    -- the AK bolt wrapper (GunsOfTien_RPK.CLOSES_ON_EMPTY)

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "AttachmentCustomStats" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local AN94 = M .. "AN94"
local FOLDED = M .. "AN94_Integrated_Stock_Folded"
local DEPLOYED = M .. "AN94_Integrated_Stock_Deployed"
local MAGS = { "MarzGuns.545x39Magazine30_Bakelite", "MarzGuns.545x39Magazine45_Bakelite",
    "MarzGuns.545x39Magazine60_Bakelite", "MarzGuns.545x39Magazine100_Drum" }

-------------------------------------------------
-- Magazines: GoM's AK-74 profile
-------------------------------------------------
Magazine.RegisterWeaponWithProfile("545x39", AN94)

-------------------------------------------------
-- Rate of fire: 600 rpm with GoM's AK-74 spread (650, 0.2 / 3.0), the two-round burst, and the 1800 rpm pair
-------------------------------------------------
local SLOW_RPM, FAST_RPM = 600, 1800
local NEW_PULL_MS = 300
RateOfFire.RegisterWeapon(AN94, { rpm = SLOW_RPM, burstCount = 2, enableSpread = true, sustainedSpread = 0.2,
    maxSpread = 3.0 })

local pulls = {}        -- player number -> { last = ms of the last round, shots = rounds this pull }
local fast = false      -- set while canFire runs for a round the next one follows at 1800 rpm
local pairSecond = {}   -- player number -> true while the round being fired is the second of the pair (Auto)

local baseRpm = RateOfFire.getWeaponRPM
function RateOfFire.getWeaponRPM(weapon)
    if fast and weapon and weapon:getFullType() == AN94 then return FAST_RPM end
    return baseRpm(weapon)
end

local baseCanFire = RateOfFire.canFire
function RateOfFire.canFire(player, weapon)
    if not (player and weapon and weapon:getFullType() == AN94) then return baseCanFire(player, weapon) end
    local mode = weapon:getFireMode()
    if mode ~= "RealAuto" and mode ~= "RealBurst" then return baseCanFire(player, weapon) end
    local id = player:getPlayerNum()
    if mode == "RealBurst" then
        -- a burst asks once, for its first round, and spaces its second by the interval returned; Gunworks' hook
        -- also calls canFire while a burst runs or cools down, and fires nothing then
        fast = RateOfFire.burstState[id] == nil and RateOfFire.canStartBurst(player)
        local ok, intervalMs = baseCanFire(player, weapon)
        fast = false
        return ok, intervalMs
    end
    local now = getTimestampMs()
    local pull = pulls[id]
    if not pull or now - pull.last > NEW_PULL_MS then
        pull = { last = now, shots = 0 }
        pulls[id] = pull
    end
    -- the interval canFire returns is the wait before the NEXT round: short after the pull's first round only
    fast = pull.shots == 0
    local ok, intervalMs = baseCanFire(player, weapon)
    fast = false
    if ok then
        pairSecond[id] = pull.shots == 1 or nil
        pull.shots = pull.shots + 1
        pull.last = now
    end
    return ok, intervalMs
end

local baseSpread = RateOfFire.applySpreadOnShot
function RateOfFire.applySpreadOnShot(player, weapon, intervalMs)
    if player and weapon and weapon:getFullType() == AN94 then
        local id = player:getPlayerNum()
        -- the burst's second round comes from Gunworks' burst tick, whose state exists only after the first round
        local second = pairSecond[id] or RateOfFire.burstState[id] ~= nil
        pairSecond[id] = nil
        if second and RateOfFire.spreadState[id] and RateOfFire.spreadState[id].weaponType == AN94 then return end
    end
    return baseSpread(player, weapon, intervalMs)
end

-------------------------------------------------
-- The bolt carrier and its handle (GoM's AK bolt swap, closing on the empty chamber) and GoM's AK reload
-------------------------------------------------
if GunsOfTien_RPK and GunsOfTien_RPK.CLOSES_ON_EMPTY then GunsOfTien_RPK.CLOSES_ON_EMPTY[AN94] = true end
Animations.RegisterWeaponWithAnimatedParts(AN94, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})
local hand = HandMagazines.mapOf(MAGS)
HandMagazines.register(AN94, hand)
ReloadAnim.RegisterWeapon(AN94, GoMReloads.profile("ak_rifle", { partState = { props = HandMagazines.props(hand) } }))

-------------------------------------------------
-- The side-folding stock (the gun's numbers are the fixed-stock AK-74's: folding it costs GoM's AKS-74U stock stats)
-------------------------------------------------
FoldingStock.RegisterWeapon(AN94, {
    attachments = { partType = "StockIntegrated", folded = FOLDED, deployed = DEPLOYED },
    initialState = "deployed",
})
CSA.RegisterMultipleParts({
    [DEPLOYED] = {},
    [FOLDED] = {
        SF.Adjust("HitChance", -8),
        SF.Adjust("AimingTime", 4),
    },
})
RateOfFire.RegisterSpreadPartModifier(FOLDED, { sustainedSpreadMult = 1 / 0.75, maxSpreadMult = 1 / 0.85 })

-------------------------------------------------
-- MountOn appended (DoParam replaces the list, so it is read and written back whole, as 9A91.lua does): GoM's AK-74
-- magazines, its AK side mount and the optics on it (GoM's own rule puts the optics on the mount)
-------------------------------------------------
local OPTICS = { "EXPS1_Sight", "EXPS3_Sight", "ElcanX2_Scope", "LR10X_Scope", "Aimpoint_Sight", "TA28_Scope",
    "LR4X_Scope", "OKP3_Sight", "ReflexS2_Sight", "JS14_Sight", "Kobra_Sight", "TR06X_Scope", "PSO1_Scope",
    "LRX12X_Scope" }
local PARTS = { "MarzGuns.AK_Mount" }
for _, mag in ipairs(MAGS) do PARTS[#PARTS + 1] = mag end
for _, o in ipairs(OPTICS) do PARTS[#PARTS + 1] = "MarzGuns." .. o end

local function appendMountOn(partType)
    local script = ScriptManager.instance:getItem(partType)
    if not script then return end
    local item = instanceItem(partType)
    local current = item and item.getMountOn and item:getMountOn()
    local list, seen = {}, {}
    if current then
        for i = 0, current:size() - 1 do
            local entry = tostring(current:get(i))
            if not seen[entry] then
                seen[entry] = true
                list[#list + 1] = entry
            end
        end
    end
    if seen[AN94] then return end
    list[#list + 1] = AN94
    script:DoParam("MountOn = " .. table.concat(list, ";"))
end

local function appendAll()
    for _, part in ipairs(PARTS) do appendMountOn(part) end
end

-- Item scripts exist from game boot; re-run at every world load because scripts are reloaded on leaving a game; and
-- at once, for mods that list a gun's slots from MountOn when their own Lua loads (see 9A91.lua)
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local optionals = { "MarzGuns.545x39Magazine30_Bakelite:40", "MarzGuns.545x39Magazine45_Bakelite:3",
        "MarzGuns.545x39Magazine100_Drum:1" }
    for _, o in ipairs({ "Kobra_Sight", "OKP3_Sight", "ReflexS2_Sight", "JS14_Sight", "EXPS3_Sight", "EXPS1_Sight",
        "Aimpoint_Sight" }) do optionals[#optionals + 1] = "MarzGuns." .. o .. ":3:AM" end
    for _, o in ipairs({ "LR4X_Scope", "TA28_Scope", "ElcanX2_Scope", "PSO1_Scope" }) do
        optionals[#optionals + 1] = "MarzGuns." .. o .. ":1:AM"
    end
    for _, o in ipairs({ "TR06X_Scope", "LR10X_Scope", "LRX12X_Scope" }) do
        optionals[#optionals + 1] = "MarzGuns." .. o .. ":1:AM"
    end
    spawnTable[AN94] = { required = { "MarzGuns.Bolt_Lock", DEPLOYED }, optionals = optionals }
end

GunsOfTienPost93_AN94 = { GUN = AN94, MAGS = MAGS, FOLDED = FOLDED, DEPLOYED = DEPLOYED, FAST_RPM = FAST_RPM }
