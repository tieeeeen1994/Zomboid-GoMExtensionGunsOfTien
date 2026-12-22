--[[
    Guns of Tien -- Colt's 9mm SMG, Model 635 (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635") in
    Gunworks' and Guns of Marz's registries.

    Colt's AR-15 submachine gun of 1982 (US police, the DEA, the US Marshals, the Marines), built on GoM's XM177
    (scripts/build_colt635.py) and registered as GoM registers its XM177 and as the SR-25 is on GoM's AR15
    (items_colt635.txt):
    - magazines: Colt's 9mm magazines are modified Uzi magazines, so the gun joins the main mod's "9x19mm Uzi" profile
      (20, 25, 32, 40 and 50 rounds and Beta's 9mm C-Mag), and the Uzi magazines list it in their MountOn;
    - GoM's AR bolt and charging handle (its Bolt_AR15 entry, as SR25.lua repeats it) and GoM's AR15 reload; no bolt
      hold-open (the 635 has none);
    - Auto / Single at 900 rpm (Colt), GoM's XM177 spread;
    - GoM's XM177 sliding stock (its folded / deployed parts and stats, the gun in their MountOn), found collapsed;
    - GoM's rails, optics, foregrips, lights and lasers as on its XM177 (Rails.Register); no bayonet (no lug);
    - the 9x19mm muzzle mounts and parts (muzzle_devices.py NINE_GUNS) at its `canon` (the barrel's thread);
    - a found gun as GoM's XM177 is found, with Uzi magazines in place of its STANAGs.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local Animations = require("WeaponSystems/Utils/Animations")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local GoMReloads = require("GunsOfTien/GoMReloads")
local Rails = require("GunsOfTien/Rails")
require("GunsOfTien/Uzi")                    -- the Uzi profile first: the 635 joins it

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "AttachmentCustomStats", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local COLT635 = M .. "COLT635"
local MAGS = GunsOfTien_Uzi and GunsOfTien_Uzi.MAGS or {}
local STOCK_FOLDED = "MarzGuns.XM177_Integrated_Stock_Folded"
local STOCK_DEPLOYED = "MarzGuns.XM177_Integrated_Stock_Deployed"

-------------------------------------------------
-- Magazines: the Uzi's
-------------------------------------------------
Magazine.RegisterWeaponWithProfile("9x19mm Uzi", COLT635)

-------------------------------------------------
-- GoM's AR bolt and charging handle, GoM's AR15 reload, 900 rpm
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(COLT635, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
    reload = {
        MultipleAttachment = {
            Bolt            = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
            Charging_Handle = { open = "MarzGuns.Charging_Handle_Open", locked = "MarzGuns.Charging_Handle_Close" },
        },
        close = {
            MultipleAttachment = {
                Bolt = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
            },
        },
    },
})
-- GoM's XM177 reload with its bolt catch rule; the real 635's Uzi-pattern magazines trip an extended bolt catch on
-- the last round (Small Arms Review, Bartocci), so it holds open as GoM's XM177 does (audit of 2026-12-22)
ReloadAnim.RegisterWeapon(COLT635, GoMReloads.profile("ar15_rifle", { rules = "boltCatchAfterEmptyInsert" }))
require("GunsOfTien/HoldOpen").register(COLT635)
RateOfFire.RegisterWeapon(COLT635, { rpm = 900, enableSpread = true, sustainedSpread = 0.10, maxSpread = 2.0 })

-------------------------------------------------
-- GoM's XM177 stock, rails and accessories
-------------------------------------------------
FoldingStock.RegisterWeapon(COLT635, {
    attachments = { partType = "StockIntegrated", folded = STOCK_FOLDED, deployed = STOCK_DEPLOYED },
    initialState = "folded",
})
Rails.Register(COLT635, {
    sides = { "Up", "Down", "Left", "Right" },
    optics = { "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
        "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
        "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
        "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope" },
    foregrips = true, lights = true, lasers = true,
})

-------------------------------------------------
-- MountOn appended for the stock parts and the Uzi magazines (DoParam replaces the list: read and written back
-- whole, as Vector.lua does)
-------------------------------------------------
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
    for _, part in ipairs({ STOCK_FOLDED, STOCK_DEPLOYED }) do appendMountOn(part, { COLT635 }) end
    for _, mag in ipairs(MAGS) do appendMountOn(mag, { COLT635 }) end
    -- the 9x19mm mount its script draws (2026-12-19: never on its MountOn, so the table's TS / TB / TC / TF-9 had
    -- nothing to hang on; attachment_audit.py "never fittable")
    appendMountOn("MarzGuns.Pistol_Muzzle_Mount_Device", { COLT635 })
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-------------------------------------------------
-- A found gun: GoM's XM177's entry with the Uzi magazines (the 32 at the STANAG 30's chance)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
local xm = spawnTable and spawnTable["MarzGuns.XM177"]
if xm then
    local optionals = { M .. "9x19Magazine32_UZI:50", M .. "9x19Magazine20_UZI:30", M .. "9x19Magazine25_UZI:20" }
    for _, e in ipairs(xm.optionals or {}) do
        if not string.find(e, "Magazine", 1, true) then optionals[#optionals + 1] = e end
    end
    spawnTable[COLT635] = {
        required = { "MarzGuns.Bolt_Lock", "MarzGuns.Charging_Handle_Close", STOCK_FOLDED },
        optionals = optionals,
    }
end

GunsOfTien_Colt635 = { GUN = COLT635 }
