--[[
    Guns of Tien - Post-93 -- the M250's belt link (2026-12-14), in the main mod's belt links
    (shared/GunsOfTien/BeltLinks.lua: filling a belt takes a link per round, unloading gives it back, a fired round's
    link goes where its casing goes; its sandbox option BeltLinks switches all of it off).

    The main mod keeps plain tables, so this only adds to them: the two belt pouches (items written with the guns),
    the link's Hot Brass launch values and landing sound family, and the three recipes to hide while the option is
    off. The item, models and recipes: scripts/post93/gen_post93_ammo.py belt_link().
--]]

require "GunsOfTien/BeltLinks"

local BeltLinks = GunsOfTien_BeltLinks
if type(BeltLinks) ~= "table" then return end

local LINK = "GunsOfTienPost93.68x51_Link"

BeltLinks.BOXES["GunsOfTienPost93.68x51Box100_M250"] = LINK
BeltLinks.BOXES["GunsOfTienPost93.68x51Box50_M250"] = LINK

-- One entry each, also when Lua runs this file again
local known = {}
for _, name in ipairs(BeltLinks.RECIPES) do known[name] = true end
for _, name in ipairs({ "GunsOfTienPost93_OpenLinkBox_68x51", "GunsOfTienPost93_PackLinkBox_68x51",
                        "GunsOfTienPost93_Make68x51_Links" }) do
    if not known[name] then BeltLinks.RECIPES[#BeltLinks.RECIPES + 1] = name end
end

-- Out of the receiver's right side as the M13 link (the same size of link): its values
if BeltLinks.EJECT then
    BeltLinks.EJECT[LINK] = { forwardOffset = 0.30, sideOffset = 0.12, heightOffset = 0.48, shellForce = 0.5,
        sideSpread = 20, heightSpread = { 20, 45 }, ejectAngle = 90, spinForce = { 50, 100 } }
end

if getActivatedMods():contains("HBVCEFb42") then
    local ok, HB = pcall(require, "SpentCasingPhysics/Init")
    if ok and type(HB) == "table" and HB.RegisterItemSound then
        HB.RegisterItemSound({ [LINK] = "Link" })
    end
end
