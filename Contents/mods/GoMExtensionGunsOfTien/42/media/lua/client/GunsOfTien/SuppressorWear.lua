--[[
    Guns of Tien -- suppressor wear you can see and fix (user, 2026-11-25: "We can't repair the suppressors", "a
    condition bar under the gun tooltip").

    Since November 2026 GoM's cans (and ours: Mk9, MP7, P90, Five-seveN, SCAR-H, 9A-91) wear while mounted (Gunworks
    `AttachmentsDurability.RollConditionLowering`, server, at every shot: -1 condition 1 in ConditionLowerChance) and
    GoM ships fixings for them (MarzWeapons/recipes/fixing.txt). Only parts registered there wear: muzzle devices,
    scopes and the rest never lose condition.

    Repair. A mounted part is no inventory item, so no Repair is offered while it is on the gun, and Gunworks only
    takes it off once it is broken (condition 0). Vanilla's inventory menu offers Repair only for an item that is
    **not** broken (ISInventoryPaneContextMenu ~202, "broken objects needs to be reclaimed"), so a worn-out can was
    beyond the menu. The Java side does not care (42.22.2, traced 2026-11-25): `FixingManager.fixItem` raises the
    condition with `setConditionNoSound`, whose `setBroken(condition <= 0)` clears the flag, then `syncItemFields`;
    the client's SyncItemFieldsPacket applies it with `setCondition` (broken cleared there too); `ISFixAction` checks
    only the fixer. So vanilla's own Repair submenu (`buildFixingMenu`: same fixings, chances and skills) is added for
    a broken registered part, and nothing else: other broken items stay as vanilla wants them. A failed repair at
    condition 0 only uses the fixer (vanilla's `fixItem`).

    Condition bar. Laid out like a laser's or flashlight's battery (user, 2026-11-29): vanilla's part row
    "Canon: <name>", then "Condition:" with a bar right under it, coloured as vanilla's Condition bar
    (bad-to-good highlight colour by condition / max). Java writes one "<PartType>: <name>" row per part in the
    order of `attachmentList` (42.22.2 `HandWeapon.DoTooltip(tooltip, layout)` ~454; a battery part's "Remaining:"
    bar comes from `WeaponPart.DoBatteryTooltip` inside that loop, which Lua cannot join). `getAllWeaponParts()`
    returns that live list, so for the one fill the parts that wear are moved to its end (`set`, order only: the
    `attachments` map and the stats are untouched) and put back at once; the bars added after the fill then sit
    under their part's row. The game's own "Mod: <name>" row (InventoryItem.DoTooltipEmbedded ~1219, shown while
    the player's Show Item Mod Info option is on) comes right after the weapon's rows, so the option is off for the
    fill and the row is written after the bars (user, 2026-11-30: it sat between "Canon:" and "Condition:"). Rows
    Java adds after the parts (the NoMaintenanceXp tag, a script `Tooltip`) would still come between; no gun in GoM
    or ours has either. Two ways a gun tooltip is drawn, both through the HandWeapon class
    metatable:
    - `item:DoTooltipEmbedded(tooltip, layout, y)` from Lua (ZomboidFixesB42's GoM tooltip redraw): the bars go into
      that layout before it is rendered.
    - `item:DoTooltip(tooltip)` (vanilla ISToolTipInv, GoM's CustomItemTooltips, Gunworks' CanShootMessage), which
      is `DoTooltipEmbedded(tooltip, null, 0)` in Java: for a gun with a part that wears it is answered as Java
      would, but with a layout of ours handed in, rendered here (InventoryItem ~1245: layout at padTop + line
      height + 5, a line more with extra items; height + padBottom; width at least 150; pads from one digit's
      width, as ObjectTooltip.checkFont). The one-argument call only: the two-argument overload is Java's own fill.
--]]

require("ISUI/ISInventoryPaneContextMenu")

local AttachmentsDurability = require("WeaponSystems/Utils/AttachmentsDurability")

local function wears(item)
    return AttachmentsDurability.IsAttachmentRegistered(item:getFullType())
end

-- Repair ----------------------------------------------------------------------------------------------------------

local function brokenWornPart(items)
    for _, item in ipairs(ISInventoryPane.getActualItems(items)) do
        if item:isBroken() and wears(item) then return item end
    end
end

Events.OnFillInventoryObjectContextMenu.Add(function(player, context, items)
    local part = brokenWornPart(items)
    if not part then return end
    local fixingList = FixingManager.getFixes(part)
    if fixingList:isEmpty() then return end
    local fixOption = context:addOption(getText("ContextMenu_Repair") .. " " .. getItemNameFromFullType(part:getFullType()), items, nil)
    local subMenuFix = ISContextMenu:getNew(context)
    context:addSubMenu(fixOption, subMenuFix)
    for i = 0, fixingList:size() - 1 do
        ISInventoryPaneContextMenu.buildFixingMenu(part, player, fixingList:get(i), i, fixOption, subMenuFix)
    end
end)

-- Condition bar ---------------------------------------------------------------------------------------------------

--- The mounted parts, the ones that wear last, or nil when none wears.
local function wornLast(weapon)
    local parts = weapon:getAllWeaponParts()
    if not parts then return nil end
    local order, worn = {}, {}
    for i = 0, parts:size() - 1 do
        local part = parts:get(i)
        table.insert(part and wears(part) and worn or order, part)
    end
    if #worn == 0 then return nil end
    for _, part in ipairs(worn) do order[#order + 1] = part end
    return parts, order, worn
end

local function setOrder(parts, order)
    for i, part in ipairs(order) do parts:set(i - 1, part) end
end

local index = __classmetatables[HandWeapon.class].__index

local doTooltipEmbedded = index.DoTooltipEmbedded
index.DoTooltipEmbedded = function(weapon, tooltip, layout, ...)
    local parts, order, worn = nil, nil, nil
    if layout then parts, order, worn = wornLast(weapon) end
    if not parts then return doTooltipEmbedded(weapon, tooltip, layout, ...) end
    local before = {}
    for i = 0, parts:size() - 1 do before[i + 1] = parts:get(i) end
    setOrder(parts, order)
    -- the game's "Mod: <name>" row (option Show Item Mod Info, InventoryItem ~1219) comes right after the weapon's
    -- rows: held back for the fill and written after the bars
    local core = getCore()
    local showMod = core:getOptionShowItemModInfo()
    if showMod then core:setOptionShowItemModInfo(false) end
    local ok, err = pcall(doTooltipEmbedded, weapon, tooltip, layout, ...)
    if showMod then core:setOptionShowItemModInfo(true) end
    setOrder(parts, before)
    if not ok then error(err) end
    local bad, good = core:getBadHighlitedColor(), core:getGoodHighlitedColor()
    for _, part in ipairs(worn) do
        local f = part:getCondition() / math.max(1, part:getConditionMax())
        local row = layout:addItem()
        row:setLabel(getText("Tooltip_weapon_Condition") .. ":", 1.0, 1.0, 0.8, 1.0)
        row:setProgress(f, bad:getR() + (good:getR() - bad:getR()) * f, bad:getG() + (good:getG() - bad:getG()) * f,
            bad:getB() + (good:getB() - bad:getB()) * f, 1.0)
    end
    if showMod and not weapon:isVanilla() then
        -- Colors.CornFlowerBlue, as the game writes it (its "This item overrides" lines need WorldDictionary, which
        -- Lua cannot reach: left out for a gun that overrides another mod's)
        layout:addItem():setLabel("Mod: " .. tostring(weapon:getModName()), 0.392, 0.584, 0.929, 1.0)
    end
end

local doTooltip = index.DoTooltip
index.DoTooltip = function(weapon, tooltip, ...)
    if select("#", ...) ~= 0 or not wornLast(weapon) then return doTooltip(weapon, tooltip, ...) end
    local layout = tooltip:beginLayout()
    layout:setMinLabelWidth(80)
    layout:setMinValueWidth(80)
    weapon:DoTooltipEmbedded(tooltip, layout, 0)
    local padSide = getTextManager():MeasureStringX(tooltip:getFont(), "0")
    local padEnd = math.floor(padSide / 2)
    local top = padEnd + tooltip:getLineSpacing() + 5
    local extra = weapon:getExtraItems()
    if extra and extra:size() > 0 then top = top + tooltip:getLineSpacing() + 5 end
    local y = layout:render(padSide, top, tooltip)
    tooltip:endLayout(layout)
    tooltip:setHeight(y + padEnd)
    if tooltip:getWidth() < 150 then tooltip:setWidth(150) end
end
