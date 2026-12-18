--[[
    Guns of Tien -- client half of the underbarrel hotbar fix (server/GunsOfTien/UnderbarrelHotbar.lua says why).

    The server's swap sends the new item with the old one's slot fields, but `ISHotbar` only rebuilds its slots from
    the inventory on a refresh (`needsRefresh` -> `refresh` -> `reloadIcons`, by `getAttachedSlot()`). After the swap
    Gunworks' server sends `SWMG syncWeapon { onlineID, itemId }` to everyone (`BroadcastWeaponSync`). That command and
    the item's own AddInventoryItemToContainer packet are not ordered against each other, so the refresh waits until
    the item with that ID is in the local player's inventory (at most 5 s).

    Sandbox option `GunsOfTien.UnderbarrelHotbar` (default on). Single player needs none of this.
--]]

if not isClient() then return end

local WAIT_MS = 5000
local pending = {} -- playerNum -> { id, untilMs }

local function isEnabled()
    local vars = SandboxVars and SandboxVars.GunsOfTien
    return vars ~= nil and vars.UnderbarrelHotbar == true
end

Events.OnTick.Add(function()
    local now = getTimestampMs()
    for playerNum, wait in pairs(pending) do
        local player = getSpecificPlayer(playerNum)
        local item = player and player:getInventory():getItemWithID(wait.id)
        if item or not player or now > wait.untilMs then
            pending[playerNum] = nil
            local hotbar = item and getPlayerHotbar(playerNum)
            if hotbar then hotbar.needsRefresh = true end
        end
    end
end)

Events.OnServerCommand.Add(function(module, command, args)
    if module ~= "SWMG" or command ~= "syncWeapon" or type(args) ~= "table" or not isEnabled() then return end
    for playerNum = 0, getNumActivePlayers() - 1 do
        local player = getSpecificPlayer(playerNum)
        if player and player:getOnlineID() == args.onlineID then
            pending[playerNum] = { id = args.itemId, untilMs = getTimestampMs() + WAIT_MS }
        end
    end
end)
