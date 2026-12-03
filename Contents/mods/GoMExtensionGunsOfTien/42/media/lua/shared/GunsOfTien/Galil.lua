--[[
    Guns of Tien -- the Galil ARM and SAR (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?") in
    Gunworks' and Guns of Marz's registries, on GoM's FNC pattern (items_galil.txt: GoM's FNC item copied):

    - feed: their own 35 and the ARM's 50 (both fit both guns), one profile, in GoM's 5.56x45mm family;
    - 650 rounds a minute (IMI), Auto / Single (the real S / A / R), GoM's FNC spread;
    - the charging handle (GALIL_BOLT) is the bolt part: GoM's bolt swap, forward on an empty gun (the AK action has
      no hold-open: GunsOfTien_RPK.CLOSES_ON_EMPTY);
    - reload: GoM's AK reload ("ak_rifle": the handle on the right, racked over the top);
    - the side-folding stock: GoM's FNC stock parts and stats (FoldingStock), our stock model folding to the right;
    - the ARM's bipod: two integrated parts drawing our model, GoM's rail bipod's spread when deployed (the RPK's way);
    - GoM's optional top rail and the FNC's optics (Rails.Register), GoM's AR mount and cans (the FNC's lines) and the
      main mod's AR devices (MuzzleFamilies.lua);
    - a found gun as GoM's FNC is found: the stock folded (the ARM's bipod folded), its 35, the FNC's optic chances.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local Animations = require("WeaponSystems/Utils/Animations")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local FoldingBipod = require("WeaponSystems/Utils/FoldingBipod")
local BipodSystem = require("WeaponSystems/Utils/BipodSystem")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local Rails = require("GunsOfTien/Rails")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "AttachmentCustomStats", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local ARM = M .. "GALIL_ARM"
local SAR = M .. "GALIL_SAR"
local GUNS = { ARM, SAR }
local MAGS = { M .. "556x45Magazine35_GALIL", M .. "556x45Magazine50_GALIL" }
local STOCK_FOLDED = "MarzGuns.FNC_Integrated_Stock_Folded"
local STOCK_DEPLOYED = "MarzGuns.FNC_Integrated_Stock_Deployed"
local BIPOD_FOLDED = M .. "GALIL_Integrated_Bipod_Folded"
local BIPOD_DEPLOYED = M .. "GALIL_Integrated_Bipod_Deployed"
local MUZZLE = { "MarzGuns.AR_Muzzle_Mount_Device", "MarzGuns.MKI_Suppressor", "MarzGuns.NDR_Suppressor" }
local OPTICS = { "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
    "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
    "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
    "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope" }

Magazine.RegisterMagazineProfile("5.56x45mm Galil", MAGS)
Ammo.RegisterMultipleItemsWithFamilies({ ["5.56x45mm"] = MAGS })
PreventRemoval.Register(MAGS)

for _, gun in ipairs(GUNS) do
    Magazine.RegisterWeaponWithProfile("5.56x45mm Galil", gun)
    RateOfFire.RegisterWeapon(gun, { rpm = 650, enableSpread = true, sustainedSpread = 0.15, maxSpread = 3.0 })
    Animations.RegisterWeaponWithAnimatedParts(gun, {
        SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
        cycleTicks = 3,
    })
    ReloadAnim.RegisterWeapon(gun, require("GunsOfTien/GoMReloads").profile("ak_rifle"))
    FoldingStock.RegisterWeapon(gun, {
        attachments = { partType = "StockIntegrated", folded = STOCK_FOLDED, deployed = STOCK_DEPLOYED },
        initialState = "folded",
    })
    Rails.Register(gun, { sides = { "Up" }, optics = OPTICS })
end

-- No hold-open: RPK.lua's table, which its releaseActionLock wrapper reads at each shot (RPK.lua sorts after this
-- file, so the guns join it once every file has loaded)
local function closesOnEmpty()
    if GunsOfTien_RPK and GunsOfTien_RPK.CLOSES_ON_EMPTY then
        for _, gun in ipairs(GUNS) do GunsOfTien_RPK.CLOSES_ON_EMPTY[gun] = true end
    end
end
Events.OnGameBoot.Add(closesOnEmpty)
Events.OnInitGlobalModData.Add(closesOnEmpty)

-- The ARM's bipod (the RPK's: GoM's rail bipod's spread, no stat changes, rests on walls and tables)
FoldingBipod.RegisterWeapon(ARM, {
    attachments = { partType = "BipodIntegrated", folded = BIPOD_FOLDED, deployed = BIPOD_DEPLOYED },
    initialState = "folded",
})
BipodSystem.RegisterBipod(BIPOD_DEPLOYED)
CSA.RegisterMultipleParts({ [BIPOD_DEPLOYED] = {}, [BIPOD_FOLDED] = {} })
RateOfFire.RegisterSpreadPartModifier(BIPOD_DEPLOYED, { sustainedSpreadMult = 0.65, maxSpreadMult = 0.65 })

-- MountOn appended (DoParam replaces the list: read and written back whole, as RPK.lua does)
local function appendMountOn(partType, guns)
    local script = ScriptManager.instance:getItem(partType)
    if not script then return end
    local item = instanceItem(partType)
    local current = item and item.getMountOn and item:getMountOn()
    local list, seen = {}, {}
    if current then
        for i = 0, current:size() - 1 do
            local e = tostring(current:get(i))
            if not seen[e] then
                seen[e] = true
                list[#list + 1] = e
            end
        end
    end
    local changed = false
    for _, gun in ipairs(guns) do
        if not seen[gun] then
            seen[gun] = true
            list[#list + 1] = gun
            changed = true
        end
    end
    if changed then script:DoParam("MountOn = " .. table.concat(list, ";")) end
end

local function appendAll()
    for _, part in ipairs({ STOCK_FOLDED, STOCK_DEPLOYED }) do appendMountOn(part, GUNS) end
    for _, part in ipairs(MUZZLE) do appendMountOn(part, GUNS) end
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-- A found gun: as GoM's FNC (its stock folded, its optic chances with the rail, ":PRU"), its own 35 at the FNC's
-- magazine chance, the ARM's 50 rarely, the ARM's bipod folded
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
local fnc = spawnTable and spawnTable["MarzGuns.FNC"]
if fnc then
    for _, gun in ipairs(GUNS) do
        local optionals = { MAGS[1] .. ":30" }
        if gun == ARM then optionals[#optionals + 1] = MAGS[2] .. ":5" end
        for _, e in ipairs(fnc.optionals or {}) do
            if string.find(e, ":PRU$") then optionals[#optionals + 1] = e end
        end
        local required = { "MarzGuns.Bolt_Lock", STOCK_FOLDED }
        if gun == ARM then required[#required + 1] = BIPOD_FOLDED end
        spawnTable[gun] = { required = required, optionals = optionals }
    end
end

GunsOfTien_Galil = { ARM = ARM, SAR = SAR, MAGS = MAGS }
