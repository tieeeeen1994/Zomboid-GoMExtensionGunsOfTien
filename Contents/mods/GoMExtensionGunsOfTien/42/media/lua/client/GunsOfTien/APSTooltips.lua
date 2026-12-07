--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the APS Stechkin, its magazine and its
    holster-stock (GoM's tooltipsPergun table; shared/GunsOfTien/APS.lua; the stock worded as GoM's Beretta stock).
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

lines["GunsOfTien.APS"] = { "Uses 9x18mm Makarov rounds", "Takes the APS Stechkin Holster-Stock" }
lines["GunsOfTien.9x18Magazine20_APS"] = { "Uses 9x18mm Makarov rounds." }
lines["GunsOfTien.APS_Holster_Stock"] = {
    "Aiming Time reduced by 2",
    "Hit Chance increased by 5%",
    "Needs Screwdriver to install or remove.",
}
