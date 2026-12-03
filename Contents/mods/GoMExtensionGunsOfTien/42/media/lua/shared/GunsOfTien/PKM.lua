--[[
    Guns of Tien -- the PKM general-purpose machine gun (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and
    Galil SAR?") in Gunworks' and Guns of Marz's registries, on GoM's M60 pattern as our RPD (items_pkm.txt):

    - feed: its 100-round belt box only (a non-disintegrating belt: no belt-link rule, BeltLinks.lua), one profile of
      its own, in GoM's 7.62x54mm family so the 7.62x54R loads work in it;
    - 650 rpm, full auto only, GoM's M60 spread;
    - the charging handle does not move with the bolt (it is pushed forward again after cocking), so it is part of the
      body: no Bolt part (as our M3);
    - the folding bipod as GoM's M60's and our RPD's (no stat changes), resting on walls and tables;
    - reload: GoM's M60 reload (GoMReloads.lua), the box in the off hand at its own size (our model, GoM's M60 box's
      hand point moved onto it);
    - the belt: nine rounds from the box's chute up into the feed, GoM's Bullet_1..9 parts (PartType Animated1..9)
      drawn with our round models, attached while that many rounds are left (Animations.CheckStates), as the M249.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingBipod = require("WeaponSystems/Utils/FoldingBipod")
local BipodSystem = require("WeaponSystems/Utils/BipodSystem")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")

for _, file in ipairs({ "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims", "Bipods", "AttachmentCustomStats",
    "PermanentAttachments", "Ammunition" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local PKM = M .. "PKM"
local BOX = M .. "762x54Box100_PKM"
local FOLDED = M .. "PKM_Integrated_Bipod_Folded"
local DEPLOYED = M .. "PKM_Integrated_Bipod_Deployed"

Magazine.RegisterMagazineProfile("GunsOfTien_PKM", { BOX })
Magazine.RegisterWeaponWithProfile("GunsOfTien_PKM", PKM)
Ammo.RegisterMultipleItemsWithFamilies({ ["7.62x54mm"] = { BOX } })

RateOfFire.RegisterWeapon(PKM, { rpm = 650, enableSpread = true, sustainedSpread = 0.2, maxSpread = 3.5 })

FoldingBipod.RegisterWeapon(PKM, {
    attachments = { partType = "BipodIntegrated", folded = FOLDED, deployed = DEPLOYED },
    initialState = "folded",
})
BipodSystem.RegisterBipod(DEPLOYED)
CSA.RegisterMultipleParts({ [DEPLOYED] = {}, [FOLDED] = {} })

ReloadAnim.RegisterWeapon(PKM, require("GunsOfTien/GoMReloads").profile("m60_lmg"))
PreventRemoval.Register({ BOX })

local belt = {}
for i = 1, 9 do
    belt[i] = { threshold = i, part = "MarzGuns.Bullet_" .. i, slot = "Animated" .. i }
end
Animations.RegisterWeaponsWithCustomStates(PKM, belt)

-- A found gun: the bipod folded, its box at the RPD's chance for its drum. No optics: no mount is modelled (the real
-- PKM's left-side dovetail takes Soviet sights GoM does not have).
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[PKM] = { required = { FOLDED }, optionals = { BOX .. ":50" } }
end

GunsOfTien_PKM = { PKM = PKM, BOX = BOX, FOLDED = FOLDED, DEPLOYED = DEPLOYED }
