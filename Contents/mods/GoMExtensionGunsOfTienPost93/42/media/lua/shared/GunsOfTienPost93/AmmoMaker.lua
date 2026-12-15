--[[
    Guns of Tien - Post-93 -- Ammo Maker: the 4.6x30mm and 5.7x28mm rounds can be assembled like any other.

    Ammo Maker already has the types 46x30 and 57x28 (rifle S bullet, small bottleneck casing). The subsonic loads
    and the SS197SR get types of their own, copied from those (one recipe per type: two rounds on one type overwrite
    each other's recipe); their Make / Produce placeholders are in scripts/GunsOfTienPost93/recipes_ammomaker.txt.
    How Ammo Maker's API works: the main mod's shared/GunsOfTien/AmmoMaker.lua and CLAUDE.md.

    Ammo Maker is optional, as in the main mod: without it these rounds are not made at all, and the placeholders
    (which use the main mod's copies of its timed actions) are hidden here the way Ammo Maker hides unused recipes.
--]]

-- Subsonic powder x0.7 of the standard charge, as Ammo Maker's own 556x45SS (35 / 50).
local NEW_TYPES = {
    ["46x30SS"] = { "46x30", { grainsAmount = 10 } },
    ["57x28SS"] = { "57x28", { grainsAmount = 8 } },
    ["57x28SR"] = { "57x28", { bulletType = "ammomaker.ammomaker_BulletRifleSHP" } },
    -- the main mod's Tokarev (Ammo Maker's 762x25Tok) on Ammo Maker's small handgun hollow point, as its 9x19 HP
    ["762x25TokHP"] = { "762x25Tok", { bulletType = "ammomaker.ammomaker_BulletHandgunSHP" } },
    -- Special rounds audit (2026-11-25): AP rounds copy Ammo Maker's AP types (its own may carry another mod's
    -- round), the soft point is the main mod's filed bullet, PMM x1.3 powder
    ["46x30DM21"] = { "46x30", {} },
    ["9x18MakPMM"] = { "9x18Mak", { grainsAmount = 8 } },
    ["9x18MakRG028"] = { "9x18Mak", { bulletType = "ammomaker.ammomaker_BulletHandgunSAP" } },
    ["762x54RSP"] = { "762x54R", { bulletType = "GunsOfTien.BulletRifleMSP" } },
    ["762x54R7N13"] = { "762x54RAP", {} },
    ["545x39_7N22"] = { "545x39AP", {} },
    ["9x19Para7N21"] = { "9x19ParaAP", { grainsAmount = 12 } },
    ["762x39HP"] = { "762x39", { bulletType = "ammomaker.ammomaker_BulletRifleSHP" } },
    ["3030WinFTX"] = { "3030Win", { bulletType = "ammomaker.ammomaker_BulletRifleMHP" } },
    ["50AEHP"] = { "50AE", { bulletType = "ammomaker.ammomaker_BulletHandgunLHP" } },
    ["12DragonsBreath"] = { "12Dragon", {} },
    ["9x39PAB9"] = { "9x39AP", {} },
    -- 12.7x55mm (2026-12-05): the plain PS-12 is Ammo Maker's own 127x55 (large rifle bullet, large straight
    -- casing); the light load on its small rifle bullet, the AP on its large AP bullet, the duplex two medium ones
    ["127x55PS12A"] = { "127x55", { bulletType = "ammomaker.ammomaker_BulletRifleS" } },
    ["127x55PS12B"] = { "127x55", { bulletType = "ammomaker.ammomaker_BulletRifleLAP" } },
    ["127x55PD12"] = { "127x55", { bulletType = "ammomaker.ammomaker_BulletRifleM", bulletCount = 2 } },
    -- 6.8x51mm (2026-12-14): Ammo Maker has none, so the plain round is a type of ours too. All four are copies of
    -- its 762x51NATO (medium rifle bullet, medium bottleneck casing, medium primer: the same case; Ammo Maker has
    -- no size between its small and medium rifle parts). Powder 76 grains: under the 7.62x51's 86, over the small
    -- rifle rounds' 50-56 (user, 2026-12-14: smaller than its 7.62 counterpart, bigger than the smaller rounds);
    -- the hybrid x1.2 as the +P loads (91, under the 7.62x51 +P's 103), the AP on its medium AP bullet, the hunting
    -- load on the main mod's filed soft point
    ["68x51"] = { "762x51NATO", { grainsAmount = 76 } },
    ["68x51Hybrid"] = { "762x51NATO", { grainsAmount = 91 } },
    ["68x51AP"] = { "762x51NATO", { grainsAmount = 76, bulletType = "ammomaker.ammomaker_BulletRifleMAP" } },
    ["68x51Hunting"] = { "762x51NATO", { grainsAmount = 76, bulletType = "GunsOfTien.BulletRifleMSP" } },
    -- 12.7x55mm STs-130 (2026-12-15): Ammo Maker's 127x55 is the short PS-12, so every STs-130 load is a type of ours,
    -- a copy of it (the same case and powder: both subsonic); the VPS on its large AP bullet
    ["127x55STs130"] = { "127x55", {} },
    ["127x55STs130PT"] = { "127x55", {} },
    ["127x55STs130PT2"] = { "127x55", {} },
    ["127x55STs130VPS"] = { "127x55", { bulletType = "ammomaker.ammomaker_BulletRifleLAP" } },
}

-- the M250's belt link recipe (scripts/GunsOfTienPost93/recipes_links.txt) sits in Ammo Maker's parts category;
-- without Ammo Maker it moves to vanilla's Welding, as the main mod's link recipes do
local LINK_RECIPE = "GunsOfTienPost93_Make68x51_Links"

if type(ammoMakerAmmoData) ~= "table" then
    Events.OnInitGlobalModData.Add(function()
        for newType in pairs(NEW_TYPES) do
            for _, name in ipairs({ "Make" .. newType, "Produce" .. newType }) do
                -- the main mod's helper also moves it out of Ammo Maker's category (an empty one showed otherwise)
                GunsOfTien_HideAmmoMakerRecipe(name)
            end
        end
        local recipe = ScriptManager.instance:getCraftRecipe(LINK_RECIPE)
        if recipe then recipe:Load(LINK_RECIPE, "{ category = Welding, }") end
    end)
    return
end

for newType, def in pairs(NEW_TYPES) do
    local base = ammoMakerAmmoData[def[1]]
    if base and not ammoMakerAmmoData[newType] then
        local copy = {}
        for key, value in pairs(base) do copy[key] = value end
        copy.dropExtraData = {}
        for key, value in pairs(def[2]) do copy[key] = value end
        ammoMakerAmmoData[newType] = copy
    end
end

local MOD = "GoMExtensionGunsOfTienPost93"
local MAP = {
    { modId = MOD, itemType = "GunsOfTienPost93.46x30_Bullet", ammoType = "46x30" },
    { modId = MOD, itemType = "GunsOfTienPost93.46x30_Bullet_Subsonic", ammoType = "46x30SS" },
    { modId = MOD, itemType = "GunsOfTienPost93.57x28_Bullet_SB193", ammoType = "57x28SS" },
    { modId = MOD, itemType = "GunsOfTienPost93.57x28_Bullet_SS197SR", ammoType = "57x28SR" },
    { modId = MOD, itemType = "GunsOfTienPost93.762x25_Bullet_HollowPoint", ammoType = "762x25TokHP" },
    { modId = MOD, itemType = "GunsOfTienPost93.46x30_Bullet_DM21", ammoType = "46x30DM21" },
    { modId = MOD, itemType = "GunsOfTienPost93.9x18_Bullet_PMM", ammoType = "9x18MakPMM" },
    { modId = MOD, itemType = "GunsOfTienPost93.9x18_Bullet_RG028", ammoType = "9x18MakRG028" },
    { modId = MOD, itemType = "GunsOfTienPost93.762x54_Bullet_SP", ammoType = "762x54RSP" },
    { modId = MOD, itemType = "GunsOfTienPost93.762x54_Bullet_7N13", ammoType = "762x54R7N13" },
    { modId = MOD, itemType = "GunsOfTienPost93.545x39_Bullet_7N22", ammoType = "545x39_7N22" },
    { modId = MOD, itemType = "GunsOfTienPost93.9x19_Bullet_7N21", ammoType = "9x19Para7N21" },
    { modId = MOD, itemType = "GunsOfTienPost93.762x39_Bullet_HollowPoint", ammoType = "762x39HP" },
    { modId = MOD, itemType = "GunsOfTienPost93.3030_Bullet_FTX", ammoType = "3030WinFTX" },
    { modId = MOD, itemType = "GunsOfTienPost93.50_Bullet_HollowPoint", ammoType = "50AEHP" },
    { modId = MOD, itemType = "GunsOfTienPost93.12Gauge_Shell_DragonsBreath", ammoType = "12DragonsBreath" },
    { modId = MOD, itemType = "GunsOfTienPost93.9x39_Bullet_PAB9", ammoType = "9x39PAB9" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55_Bullet", ammoType = "127x55" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55_Bullet_PS12A", ammoType = "127x55PS12A" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55_Bullet_PS12B", ammoType = "127x55PS12B" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55_Bullet_PD12", ammoType = "127x55PD12" },
    { modId = MOD, itemType = "GunsOfTienPost93.68x51_Bullet", ammoType = "68x51" },
    { modId = MOD, itemType = "GunsOfTienPost93.68x51_Bullet_Hybrid", ammoType = "68x51Hybrid" },
    { modId = MOD, itemType = "GunsOfTienPost93.68x51_Bullet_AP", ammoType = "68x51AP" },
    { modId = MOD, itemType = "GunsOfTienPost93.68x51_Bullet_Hunting", ammoType = "68x51Hunting" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55STs_Bullet", ammoType = "127x55STs130" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55STs_Bullet_PT", ammoType = "127x55STs130PT" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55STs_Bullet_PT2", ammoType = "127x55STs130PT2" },
    { modId = MOD, itemType = "GunsOfTienPost93.127x55STs_Bullet_VPS", ammoType = "127x55STs130VPS" },
}
MAP.gunsOfTienPost93 = true

-- The first free API slot from the top, or ours again when Lua runs this file a second time.
local slot
for i = 9, 0, -1 do
    local current = _G["ammoMakerAddAmmoTypesMap" .. i]
    if type(current) == "table" and current.gunsOfTienPost93 then
        slot = i
        break
    end
    if current == nil and not slot then slot = i end
end
if slot then
    _G["ammoMakerAddAmmoTypesMap" .. slot] = MAP
else
    print("[GunsOfTienPost93] every Ammo Maker API slot is taken, 4.6x30 and 5.7x28 cannot be crafted with Ammo Maker")
end
