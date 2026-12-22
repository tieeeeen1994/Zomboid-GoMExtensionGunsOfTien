--[[
    GunsOfTienPost93 -- Ruger's own 25-round magazine of 2011, the BX-25 (user, 2026-12-22), for the main mod's 10/22
    Carbine and International (its R1022.lua; model: scripts/build_ruger1022.py). Registered as Mini14.lua adds the
    ProMag drum to GoM's Mini-14: the main mod's 10/22 profile and ".22 LR" family appended, a ModelWeaponPart line on
    each rifle (Item.DoParam adds one a call: once per script object), a small chance on found rifles.
--]]

require("GunsOfTien/R1022")
local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")

local BX25 = "GunsOfTienPost93.22LRMagazine25_BX25"
local GUNS = GunsOfTien_R1022 and GunsOfTien_R1022.GUNS or {}

Magazine.RegisterMagazineProfile(".22 LR 10/22", { BX25 })
Ammo.RegisterMultipleItemsWithFamilies({ [".22 LR"] = { BX25 } })
PreventRemoval.Register({ BX25 })

local done = {}
local function addModel()
    for _, gun in ipairs(GUNS) do
        local script = ScriptManager.instance:getItem(gun)
        if script and not done[script] then
            done[script] = true
            script:DoParam("ModelWeaponPart = " .. BX25 .. " " .. BX25 .. " magazine magazine")
        end
    end
end
Events.OnGameBoot.Add(addModel)
Events.OnInitGlobalModData.Add(addModel)

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
for _, gun in ipairs(GUNS) do
    local entry = spawnTable and spawnTable[gun]
    if entry and entry.optionals then table.insert(entry.optionals, BX25 .. ":5") end
end
