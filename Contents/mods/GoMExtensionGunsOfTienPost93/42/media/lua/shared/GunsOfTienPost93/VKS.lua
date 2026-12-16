--[[
    Guns of Tien - Post-93 -- TsKIB SOO's VKS / VSSK "Vykhlop" (user, 2026-12-15) in Gunworks' and Guns of Marz's
    registries.

    The FSB's 2002 bullpup bolt-action sniper rifle in 12.7x55mm STs-130 (scripts/post93/build_vks.py; items_vks.txt),
    registered as our SV-98 (SV98.lua):
    - its own 5-round magazine (a profile of its own, in the "12.7x55mm STs-130" family: the VKS's long rounds, not the
      ASh-12's short PS-12s);
    - the charging handle back after each shot and on the rack (GoM's bolt swap), racked after every shot (the
      script's RackAfterShoot);
    - reload: GoM's FAMAS reload (the bullpup's, magazine behind the grip, as the ASh-12 and A-91M), our magazine in
      the off hand (its Bip01_Prop2 from GoM's FAMAS 25's);
    - the rail on the receiver: a hidden integrated rail, the parent of GoM's optics, so the rifle takes every GoM
      optic;
    - the bipod in the handguard: two hidden parts drawn with their own models, folded on a found gun (GoM's M24
      bipod: no stat changes, Gunworks' bipod stance);
    - the folding iron sights up with no optic and both folded under any (IronSights.lua: the `_FD` model);
    - its suppressor comes off (user, 2026-12-16: "Detachable, may spawn without"; the real can comes off for
      transport): GunsOfTienPost93.VKS_Suppressor, at `canon` with no mount device (it slides into the handguard), on
      GoM's can rule (x0.9 damage, no flash, its can shot) with the sound the integral can had, 40 / 11 (sound_model.py's
      -17 dB; 34 / 9 was tried and dropped, user 2026-12-16: "keep the old one we had. it's more accurate"; the gun
      bare 131 / 37, the ASh-12's);
      worn and repaired as the ASh-12's long can. A found gun has it 3 times in 4.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local Animations = require("WeaponSystems/Utils/Animations")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local FoldingBipod = require("WeaponSystems/Utils/FoldingBipod")
local BipodSystem = require("WeaponSystems/Utils/BipodSystem")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local GoMReloads = require("GunsOfTien/GoMReloads")
local IronSights = require("GunsOfTienPost93/IronSights")
for _, file in ipairs({ "Ammunition", "Magazines", "ReloadsAndAnims/ReloadAnims", "ReloadsAndAnims/AnimationsFiring",
    "Bipods", "AttachmentCustomStats", "AttachmentsRequiredParts", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local VKS = M .. "VKS"
local MAG = M .. "127x55Magazine5_VKS"
local RAIL_UP = M .. "VKS_Integrated_Rail_Up"
local FOLDED = M .. "VKS_Integrated_Bipod_Folded"
local DEPLOYED = M .. "VKS_Integrated_Bipod_Deployed"
local CAN = M .. "VKS_Suppressor"

-------------------------------------------------
-- Magazine
-------------------------------------------------
Magazine.RegisterMagazineProfile("12.7x55mm VKS", { MAG })
Magazine.RegisterWeaponWithProfile("12.7x55mm VKS", VKS)
Ammo.RegisterMultipleItemsWithFamilies({ ["12.7x55mm STs-130"] = { MAG } })

-------------------------------------------------
-- The charging handle and the reload
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(VKS, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})
ReloadAnim.RegisterWeapon(VKS, GoMReloads.profile("famas_rifle"))

-------------------------------------------------
-- The rail on the receiver, parent of GoM's optics; the iron sights fold under any of them
-------------------------------------------------
local OPTICS = {
    "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
    "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
    "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
    "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope",
}
RequiredAttachment.RegisterRequired(OPTICS, { RAIL_UP })
CSA.RegisterMultipleParts({ [RAIL_UP] = {} })
IronSights.Register(VKS)

-------------------------------------------------
-- The bipod (GoM's M24 way: Gunworks' folding bipod and bipod stance, no stat changes)
-------------------------------------------------
FoldingBipod.RegisterWeapon(VKS, {
    attachments = { partType = "BipodIntegrated", folded = FOLDED, deployed = DEPLOYED },
    initialState = "folded",
})
BipodSystem.RegisterBipod(DEPLOYED)

PreventRemoval.Register({ MAG, RAIL_UP })

-------------------------------------------------
-- The suppressor (see the header)
-------------------------------------------------
CSA.RegisterMultipleParts({
    [CAN] = {
        SF.Set("SoundRadius", 40),
        SF.Set("SoundVolume", 11),
        SF.Multiply("MaxDamage", 0.9),
        SF.Multiply("MinDamage", 0.9),
        SF.Set("SwingSound", "CapGunRevolverShoot"),
        SF.Set("MuzzleFlashModelKey", nil),
    },
})
require("WeaponSystems/Utils/AttachmentsDurability").RegisterAttachment({ CAN })

-------------------------------------------------
-- MountOn appended for GoM's optics (DoParam replaces the list, so it is read and written back whole, as SV98.lua)
-------------------------------------------------
local function appendMountOn(partType, gun)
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
    if seen[gun] then return end
    list[#list + 1] = gun
    script:DoParam("MountOn = " .. table.concat(list, ";"))
end

local function appendAll()
    for _, part in ipairs(OPTICS) do appendMountOn(part, VKS) end
end

Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table): the handle, the rail, the bipod folded, its
-- magazine at GoM's SVD chance, its can 3 times in 4 (issued with it; "may spawn without"), the SV-98's optics at
-- its chances
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local optionals = { MAG .. ":50", CAN .. ":75" }
    for _, o in ipairs({ "ReflexS2_Sight", "Kobra_Sight", "OKP3_Sight", "JS14_Sight", "EXPS3_Sight", "EXPS1_Sight",
        "Aimpoint_Sight", "LR4X_Scope", "TA28_Scope", "ElcanX2_Scope" }) do
        optionals[#optionals + 1] = "MarzGuns." .. o .. ":1"
    end
    for _, o in ipairs({ "TR06X_Scope", "PSO1_Scope", "LR10X_Scope", "LRX12X_Scope" }) do
        optionals[#optionals + 1] = "MarzGuns." .. o .. ":5"
    end
    spawnTable[VKS] = { required = { "MarzGuns.Bolt_Lock", RAIL_UP, FOLDED }, optionals = optionals }
end

GunsOfTienPost93_VKS = { GUN = VKS, MAG = MAG, PROFILE = "12.7x55mm VKS", RAIL_UP = RAIL_UP, FOLDED = FOLDED,
    DEPLOYED = DEPLOYED, CAN = CAN }
