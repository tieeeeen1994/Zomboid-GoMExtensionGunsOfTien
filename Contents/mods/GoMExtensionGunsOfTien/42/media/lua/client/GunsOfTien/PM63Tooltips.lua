--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the PM-63 RAK and its magazines (GoM's
    tooltipsPergun table; shared/GunsOfTien/PM63.lua). The gun's other lines are written by GunLines.lua.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

lines["GunsOfTien.PM63"] = { "Uses 9x18mm Makarov rounds" }
for _, rounds in ipairs({ 15, 25 }) do
    lines["GunsOfTien.9x18Magazine" .. rounds .. "_PM63"] = { "Uses 9x18mm Makarov rounds." }
end

-- shown under the gun while the stock is out and the foregrip down (Tooltips.lua; GoM's MAC-10 stock)
GunsOfTien_TooltipStates = GunsOfTien_TooltipStates or {}
GunsOfTien_TooltipStates["GunsOfTien.PM63_Integrated_Stock_Deployed"] = {
    "Stock pulled out, foregrip down:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 4%",
}
