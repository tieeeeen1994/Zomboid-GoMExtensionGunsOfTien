--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the Kiparis and its magazines (GoM's
    tooltipsPergun table, worded as the Skorpion's; shared/GunsOfTien/Kiparis.lua). The gun's other lines are written
    by GunLines.lua from the registries.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

lines["GunsOfTien.KIPARIS"] = { "Uses 9x18mm Makarov rounds" }
for _, rounds in ipairs({ 20, 30 }) do
    lines["GunsOfTien.9x18Magazine" .. rounds .. "_KIPARIS"] = { "Uses 9x18mm Makarov rounds." }
end

-- the wire stock's lines, shown under the gun while it is open (Tooltips.lua; GoM's MAC-10 stock, as the Skorpion's)
GunsOfTien_TooltipStates = GunsOfTien_TooltipStates or {}
GunsOfTien_TooltipStates["GunsOfTien.KIPARIS_Integrated_Stock_Deployed"] = {
    "Folding stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 4%",
}
