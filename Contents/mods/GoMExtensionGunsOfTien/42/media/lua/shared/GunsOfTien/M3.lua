--[[
    Guns of Tien -- the M3 / M3A1 submachine gun, the "grease gun" (user, 2026-12-02: "m3 grease gun, ac-556,
    Makarov PM and Colt 635") in Gunworks' and Guns of Marz's registries, on GoM's Thompson pattern (items_m3.txt):

    - feed: its own 30-round magazine and GoM's MAC-10 30 and 40 (the .45 MAC-10 was built round the M3's
      magazine), one profile of their own, all in GoM's ".45 ACP" family; the MAC-10's magazines list the M3 in
      their MountOn. Ours does not go on GoM's MAC-10 (GoM's gun has no model line for it);
    - about 450 rounds a minute (the M3A1's slow open bolt), Auto / Single as every automatic GoM gun (its
      M60 too: the real M3 is automatic only, single shots by trigger control); GoM's Thompson spread halved for
      the slow rate;
    - no bolt part: the bolt shows only through the ejection port, under its cover;
    - reload: GoM's Thompson reload (GoMReloads.lua), the magazine in the off hand at its own size;
    - held with GoM's SMG stance, as GoM holds its Thompson (GripStances.lua);
    - its sliding wire stock: GoM's MAC-10 stock parts (folded / deployed, their stats and tooltips), the M3 in their
      MountOn, found collapsed;
    - the .45 muzzle mount and parts (muzzle_devices.py ACP45_GUNS) at its muzzle.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "AttachmentCustomStats", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local M3 = M .. "M3"
local OWN = M .. "45Magazine30_M3"
local MAC10_MAGS = { "MarzGuns.45Magazine30_MAC10", "MarzGuns.45Magazine40_MAC10" }
local STOCK_FOLDED = "MarzGuns.MAC10_Integrated_Stock_Folded"
local STOCK_DEPLOYED = "MarzGuns.MAC10_Integrated_Stock_Deployed"

Magazine.RegisterMagazineProfile(".45 ACP M3", { OWN, MAC10_MAGS[1], MAC10_MAGS[2] })
Magazine.RegisterWeaponWithProfile(".45 ACP M3", M3)
Ammo.RegisterMultipleItemsWithFamilies({ [".45 ACP"] = { OWN } })

RateOfFire.RegisterWeapon(M3, { rpm = 450, enableSpread = true, sustainedSpread = 0.15, maxSpread = 3.0 })
ReloadAnim.RegisterWeapon(M3, require("GunsOfTien/GoMReloads").profile("thompson_marz"))
PreventRemoval.Register({ OWN })

FoldingStock.RegisterWeapon(M3, {
    attachments = { partType = "StockIntegrated", folded = STOCK_FOLDED, deployed = STOCK_DEPLOYED },
    initialState = "folded",
})

-- MountOn appended (DoParam replaces the list: read and written back whole, as Vector.lua does)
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
    for _, part in ipairs({ STOCK_FOLDED, STOCK_DEPLOYED, MAC10_MAGS[1], MAC10_MAGS[2] }) do
        appendMountOn(part, { M3 })
    end
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-- A found gun: the stock collapsed, its own magazine at GoM's MAC-10 30's chance
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[M3] = { required = { STOCK_FOLDED }, optionals = { OWN .. ":30" } }
end

GunsOfTien_M3 = { GUN = M3, MAG = OWN }
