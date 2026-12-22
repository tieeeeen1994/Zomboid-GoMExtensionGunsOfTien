--[[
    Guns of Tien -- Ruger's 10/22 Carbine and International (user, 2026-12-22) in Gunworks' and Guns of Marz's
    registries (items_ruger1022.txt, scripts/build_ruger1022.py). Registered as GoM registers its Mini-14:
    - magazines: a profile of their own in the main mod's ".22 LR" family: the 10-round rotary, a 25 and a 30 of the
      1980s (Post-93 appends Ruger's BX-25: its R1022.lua);
    - the bolt swapped on each shot (GoM's Bolt_Fired / Bolt_Lock) and GoM's Mini-14 reload ("mini14_marz");
    - semi-automatic only (RealSingleFire.lua);
    - GoM's top rail and its Mini-14's optics on the scope base; the .22 LR muzzle devices (muzzle_devices.py);
    - a found gun comes with its 10-round magazine half the time, now and then a long one, and a scope with its rail as
      often as GoM's Mini-14.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local Animations = require("WeaponSystems/Utils/Animations")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local GoMReloads = require("GunsOfTien/GoMReloads")
local Rails = require("GunsOfTien/Rails")

for _, file in ipairs({ "Ammunition", "Magazines", "ReloadsAndAnims/ReloadAnims", "ReloadsAndAnims/AnimationsFiring",
    "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local GUNS = { M .. "R1022", M .. "R1022INTL" }
local MAGS = { M .. "22LRMagazine10_R1022", M .. "22LRMagazine25_R1022", M .. "22LRMagazine30_R1022" }

Magazine.RegisterMagazineProfile(".22 LR 10/22", MAGS)
Ammo.RegisterMultipleItemsWithFamilies({ [".22 LR"] = MAGS })
PreventRemoval.Register(MAGS)

for _, gun in ipairs(GUNS) do
    Magazine.RegisterWeaponWithProfile(".22 LR 10/22", gun)
    Animations.RegisterWeaponWithAnimatedParts(gun, {
        SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
        cycleTicks = 3,
    })
    ReloadAnim.RegisterWeapon(gun, GoMReloads.profile("mini14_marz"))
    Rails.Register(gun, {
        sides = { "Up" },
        optics = { "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
            "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
            "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
            "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope" },
    })
end

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local mini = spawnTable["MarzGuns.MINI_14"]
    for _, gun in ipairs(GUNS) do
        local optionals = { MAGS[1] .. ":50", MAGS[2] .. ":5", MAGS[3] .. ":3" }
        for _, entry in ipairs(mini and mini.optionals or {}) do
            if string.find(entry, ":PRU$") then optionals[#optionals + 1] = entry end
        end
        spawnTable[gun] = { required = { "MarzGuns.Bolt_Lock" }, optionals = optionals }
    end
end

GunsOfTien_R1022 = { GUNS = GUNS, MAGS = MAGS }
