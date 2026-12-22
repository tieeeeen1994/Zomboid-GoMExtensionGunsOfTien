--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the SP101s and the 10/22s, their
    speedloaders and magazines (shared/GunsOfTien/SP101.lua, R1022.lua). The guns' other lines are GunLines.lua's.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

for _, gun in ipairs({ "SP101_2", "SP101_3" }) do
    lines["GunsOfTien." .. gun] = { "Uses .38 Special/.357 Magnum rounds" }
end
for _, gun in ipairs({ "SP101_22", "R1022", "R1022INTL" }) do
    lines["GunsOfTien." .. gun] = { "Uses .22 LR rounds" }
end
lines["GunsOfTien.38357SpeedLoader5_SP101"] = { "Uses .38 Special/.357 Magnum rounds." }
for _, item in ipairs({ "22LRSpeedLoader6_SP101", "22LRMagazine10_R1022", "22LRMagazine25_R1022",
    "22LRMagazine30_R1022" }) do
    lines["GunsOfTien." .. item] = { "Uses .22 LR rounds." }
end
