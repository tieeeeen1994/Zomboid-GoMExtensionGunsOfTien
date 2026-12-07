--[[
    Guns of Tien -- the APS Stechkin (user, 2026-12-07: "let's add more tokarev and makarov chambered guns") in
    Gunworks' and Guns of Marz's registries, on our Makarov's pattern (items_aps.txt):
    - its own magazine profile, "9x18mm APS", with its 20-round magazine, in the main mod's "9x18mm" family;
    - single shots, or automatic at 750 rpm by its selector (Auto / Single);
    - the slide on GoM's pistol slide swap, GoM's pistol reload;
    - its bakelite holster-stock (user, 2026-12-08: "brown bakelite") is a part of its own, GunsOfTien.APS_Holster_Stock
      (PartType Stock, a screwdriver by Gunworks' rule for stocks), on GoM's Beretta stock's numbers.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims", "Stocks", "AttachmentCustomStats",
    "PermanentAttachments", "ReloadsAndAnims/AnimationsFiring" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local APS = M .. "APS"
local MAGS = { M .. "9x18Magazine20_APS" }
local STOCK = M .. "APS_Holster_Stock"

Magazine.RegisterMagazineProfile("9x18mm APS", MAGS)
Magazine.RegisterWeaponWithProfile("9x18mm APS", APS)
Ammo.RegisterMultipleItemsWithFamilies({ ["9x18mm"] = MAGS })

-- automatic fire from a 1 kg pistol: wide (our Kiparis, a 1.6 kg gun at 850 rpm, has 0.15 / 1.9)
RateOfFire.RegisterWeapon(APS, { rpm = 750, enableSpread = true, sustainedSpread = 0.35, maxSpread = 4.0 })

Animations.RegisterWeaponWithAnimatedParts(APS, {
    SingleAttachment = { open = "MarzGuns.Slide_Fired", locked = "MarzGuns.Slide_Lock" },
    cycleTicks = 5,
})
ReloadAnim.RegisterWeapon(APS, require("GunsOfTien/GoMReloads").profile("pistol_reload"))

-- the holster-stock: GoM's Beretta stock (deployed)
CSA.RegisterMultipleParts({
    [STOCK] = {
        SF.Adjust("HitChance", 5),
        SF.Adjust("AimingTime", -2),
    },
})

PreventRemoval.Register(MAGS)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table): now and then with its holster-stock on, as
-- GoM's Beretta 93R comes with its stock (5)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[APS] = {
        required = { "MarzGuns.Slide_Lock" },
        optionals = { MAGS[1] .. ":50", STOCK .. ":5" },
    }
end

GunsOfTien_APS = { GUN = APS, MAGS = MAGS, STOCK = STOCK }
