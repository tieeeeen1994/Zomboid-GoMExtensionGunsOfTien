--[[
    Guns of Tien -- a gun switched to or from its underbarrel weapon keeps its hotbar slot on a server (user,
    2026-12-19: "switching the weapon from main to underbarrel ... it's being unequipped from the hotbar").

    Gunworks' swap (shared/WeaponSystems/Utils/Underbarrel.lua `PerformSwap`, 42.13 folder) does not toggle the gun
    in place: it removes it and adds a new item (the underbarrel weapon, or the host rebuilt from its snapshot) with
    a new ID. It keeps the slot with `CaptureHotbarSlot` / `RestoreHotbarSlot`, which need `getPlayerHotbar`, a
    client-only global (vanilla client/ISUI/PlayerData/ISPlayerData.lua). In multiplayer the swap runs on the server
    (`underbarrelMode` command, server/WeaponSystems/Server.lua), where that global is nil, so nothing is kept: the
    owner's hotbar drops the removed gun (`ISHotbar:update`: no longer in the inventory) and the new item carries no
    slot index, so `reloadIcons` never puts it back. Single player has the hotbar and was fine.

    Fixed bayonets solve the same swap this way (shared/GunsOfTien/FixedBayonet.lua `Replace`): the attached slot
    fields (`setAttachedSlot`, `setAttachedSlotType`, `setAttachedToModel`) travel in the item's bytes
    (InventoryItem.save), so the new item gets the old one's before `sendAddItemToContainer` sends it, and the
    client's hotbar refresh (client/GunsOfTien/UnderbarrelHotbar.lua) picks it up by slot index. Gunworks' server
    handler calls `Underbarrel.PerformSwap` through the module table, so the wrapper below is what it runs; while
    it runs, the first item sent into the player's inventory that is not the old gun is the new one (`ReplaceEquipped`
    sends nothing else).

    Sandbox option `GunsOfTien.UnderbarrelHotbar` (default on), read at each swap. Only on a server: single player
    keeps Gunworks' own path.
--]]

if not isServer() then return end

local Underbarrel = require("WeaponSystems/Utils/Underbarrel")
if not Underbarrel or type(Underbarrel.PerformSwap) ~= "function" then return end

local function isEnabled()
    local vars = SandboxVars and SandboxVars.GunsOfTien
    return vars ~= nil and vars.UnderbarrelHotbar == true
end

local original = Underbarrel.PerformSwap

Underbarrel.PerformSwap = function(oldWeapon, player, ...)
    local slot = isEnabled() and oldWeapon and player and oldWeapon:getAttachedSlot() or -1
    if slot < 0 then return original(oldWeapon, player, ...) end

    local slotType, model = oldWeapon:getAttachedSlotType(), oldWeapon:getAttachedToModel()
    local inventory = player:getInventory()
    local sendAdd = sendAddItemToContainer
    local done = false
    sendAddItemToContainer = function(container, item, ...)
        if not done and container == inventory and item ~= oldWeapon and instanceof(item, "HandWeapon") then
            done = true
            item:setAttachedSlot(slot)
            item:setAttachedSlotType(slotType)
            item:setAttachedToModel(model)
        end
        return sendAdd(container, item, ...)
    end
    local ok, result = pcall(original, oldWeapon, player, ...)
    sendAddItemToContainer = sendAdd
    if not ok then error(result) end
    return result
end
