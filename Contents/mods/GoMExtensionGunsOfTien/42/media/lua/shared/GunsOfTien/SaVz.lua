--[[
    Guns of Tien -- the Sa vz. 26 and vz. 24 (user, 2026-12-07: "let's add more tokarev and makarov chambered guns";
    2026-12-08: "Both Sa held like Uzi") in Gunworks' and Guns of Marz's registries (items_sa26.txt, items_sa24.txt):
    held like a pistol on GoM's MP5K reload and carried on the back, as our Uzi:
    - one magazine profile, "7.62x25mm Sa 26", with the 32-round magazine, in the main mod's "7.62x25mm" family;
    - 650 rpm, select fire Auto / Single (the real guns: a short pull for one shot, a full pull for bursts);
    - the bolt seen in the ejection port is the gun's Bolt part on GoM's swap (one node, SA26_BOLT, for both);
    - the vz. 26's steel stock folded along the right side or swung open (Gunworks' FoldingStock, each state its own
      node drawn in place), GoM's MAC-10 stock stats, folded on a found gun; the vz. 24's wooden stock is part of the
      gun and its numbers already count it.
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
local SA26, SA24 = M .. "SA26", M .. "SA24"
local MAGS = { M .. "762x25Magazine32_SA26" }
local FOLDED, DEPLOYED = M .. "SA26_Integrated_Stock_Folded", M .. "SA26_Integrated_Stock_Deployed"

Magazine.RegisterMagazineProfile("7.62x25mm Sa 26", MAGS)
Ammo.RegisterMultipleItemsWithFamilies({ ["7.62x25mm"] = MAGS })
local GoMReloads = require("GunsOfTien/GoMReloads")
for _, gun in ipairs({ SA26, SA24 }) do
    Magazine.RegisterWeaponWithProfile("7.62x25mm Sa 26", gun)
    -- between our Uzi (600 rpm, 0.08 / 1.3) and the PPSh-41 (900 rpm, 0.3 / 4.5): the sharper round from a 3.3 kg gun
    RateOfFire.RegisterWeapon(gun, { rpm = 650, enableSpread = true, sustainedSpread = 0.12, maxSpread = 1.8 })
    Animations.RegisterWeaponWithAnimatedParts(gun, {
        SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
        cycleTicks = 3,
    })
    ReloadAnim.RegisterWeapon(gun, GoMReloads.profile("handgun2"))
end

-------------------------------------------------
-- The vz. 26's folding stock: GoM's MAC-10 stock stats (flat values, as GoM's since its November 2026 update)
-------------------------------------------------
FoldingStock.RegisterWeapon(SA26, {
    attachments = { partType = "StockIntegrated", folded = FOLDED, deployed = DEPLOYED },
    initialState = "folded",
})
CSA.RegisterMultipleParts({
    [FOLDED] = {},
    [DEPLOYED] = {
        SF.Adjust("HitChance", 4),
        SF.Adjust("AimingTime", -3),
    },
})

PreventRemoval.Register(MAGS)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[SA26] = { required = { "MarzGuns.Bolt_Lock", FOLDED }, optionals = { MAGS[1] .. ":40" } }
    spawnTable[SA24] = { required = { "MarzGuns.Bolt_Lock" }, optionals = { MAGS[1] .. ":40" } }
end

GunsOfTien_SaVz = { GUNS = { SA26, SA24 }, MAGS = MAGS }
