--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the Sa vz. 26 / vz. 24 and their magazine
    (GoM's tooltipsPergun table; shared/GunsOfTien/SaVz.lua). The guns' other lines are written by GunLines.lua.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

lines["GunsOfTien.SA26"] = { "Uses 7.62x25mm Tokarev rounds" }
lines["GunsOfTien.SA24"] = { "Uses 7.62x25mm Tokarev rounds", "Fixed wooden stock" }
lines["GunsOfTien.762x25Magazine32_SA26"] = { "Uses 7.62x25mm Tokarev rounds.", "Fits the Sa vz. 26 and vz. 24." }

-- the folding stock's lines, shown under the vz. 26 while it is open (Tooltips.lua; GoM's MAC-10 stock)
GunsOfTien_TooltipStates = GunsOfTien_TooltipStates or {}
GunsOfTien_TooltipStates["GunsOfTien.SA26_Integrated_Stock_Deployed"] = {
    "Folding stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 4%",
}
