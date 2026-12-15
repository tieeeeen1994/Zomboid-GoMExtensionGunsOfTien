--[[
    Guns of Tien -- Ammo Maker (mod id ammomaker, optional, as it is for Guns of Marz): with it the new rounds can be
    assembled from gunpowder, a casing and a bullet like every other round. Without it they are not made at all
    (none of them is found as loot either, like Guns of Marz's own special loads).

    Ammo Maker's API (its server/ammomaker_apiFunctions.lua, OnPreDistributionMerge) reads the global tables
    ammoMakerAddAmmoTypesMap0..9: { modId, itemType (our round), ammoType (an Ammo Maker type) }. At
    OnInitGlobalModData (shared/ammomaker_recipeManager.lua) it fills the craftRecipes "Make<ammoType>" and
    "Produce<ammoType>" from ammoMakerAmmoData[ammoType] (grains of powder, bullet part and count, casing part) with
    `recipe:Load`, so every type needs those two recipes as placeholders in a script
    (scripts/GunsOfTien/recipes_ammomaker.txt). One recipe per type: two rounds on the same type would fight over it.

    Steel Core and SP-6 use Ammo Maker's own armour-piercing types (762x39AP, 9x39AP). The others get new types,
    each a copy of its calibre's base type with its own bullet part and powder: Ammo Maker's hollow-point bullets
    for hollow points, and this mod's parts (scripts/GunsOfTien/items_ammomaker_parts.txt) for soft points (filed
    from Ammo Maker's standard bullets) and birdshot (poured through a strainer into water).

    Parts go in ammoMakerAmmoParts like Ammo Maker's own (its recipe manager reads partClass, makeRecipe,
    recycleRecipe / recycleMaterial / bulkSize for recycling, boxType for its pack / unpack recipes, and its loot code
    partCat; "Shotgun" parts must have a boxType). No moldType: they are not cast in Ammo Maker's molds.

    Without Ammo Maker the scripts still load: the placeholders use our copies of its timed actions
    (scripts/GunsOfTien/timedactions_ammomaker.txt; a recipe whose timedAction is missing throws in
    CraftRecipe.OnScriptsLoaded, which stops that pass for every recipe after it), and the soft point recipe gets its
    inputs here, only with Ammo Maker (an itemMapper naming a missing item throws in OutputMapper.OnPostWorldDictionaryInit
    the same way). At OnInitGlobalModData (before PostWorldDictionaryInit resolves inputs) this file hides every recipe
    of ours that needs Ammo Maker the way Ammo Maker hides its unused ones (ammomaker_recipeManager.lua
    updateRecipesInactive: OnAddToMenu = False, which the crafting lists call through callLuaBool and so skip, plus
    NeedToBeLearn) and moves it to a vanilla category (see PARKED: a hidden recipe still lists its category), and
    moves the belt link recipes out of its AmmoMakerParts category into vanilla's Welding.
--]]

local AMMO_MAKER = type(ammoMakerAmmoData) == "table" and type(ammoMakerAmmoParts) == "table"

-- Powder follows Ammo Maker's own 5.56 variants: subsonic x0.7 (556x45SS 35 / 50), overpressured x1.4 (556x45OP
-- 70 / 50) for +P+, and +P a milder x1.2; hollow / soft points, steel core and birdshot keep the standard charge.
-- New type -> { copied from, changes }
local NEW_TYPES = {
    ["762x39SS"] = { "762x39", { grainsAmount = 35 } },
    ["762x39SP"] = { "762x39", { bulletType = "GunsOfTien.BulletRifleSSP" } },
    ["9x19ParaSS"] = { "9x19Para", { grainsAmount = 7 } },
    ["9x19ParaHP"] = { "9x19Para", { bulletType = "ammomaker.ammomaker_BulletHandgunSHP" } },
    ["9x19ParaPPP"] = { "9x19Para", { grainsAmount = 14, bulletType = "ammomaker.ammomaker_BulletHandgunSHP" } },
    ["45ACPHP"] = { "45ACP", { bulletType = "ammomaker.ammomaker_BulletHandgunMHP" } },
    ["45ACPP"] = { "45ACP", { grainsAmount = 19, bulletType = "ammomaker.ammomaker_BulletHandgunMHP" } },
    ["3006SpringSP"] = { "3006Spring", { bulletType = "GunsOfTien.BulletRifleMSP" } },
    ["308WinSP"] = { "308Win", { bulletType = "GunsOfTien.BulletRifleMSP" } },
    ["12Bird"] = { "12Buck00", { bulletType = "GunsOfTien.Birdshot" } },
    -- .22 LR (Ammo Maker's 22LR: 4 grains, small handgun bullet): subsonic x0.7, hyper velocity x1.4 (as +P+) on a
    -- hollow-point bullet
    ["22LRSS"] = { "22LR", { grainsAmount = 3 } },
    ["22LRHP"] = { "22LR", { bulletType = "ammomaker.ammomaker_BulletHandgunSHP" } },
    ["22LRHV"] = { "22LR", { grainsAmount = 6, bulletType = "ammomaker.ammomaker_BulletHandgunSHP" } },
    -- 7.62x25mm Tokarev (Ammo Maker's 762x25Tok: 12 grains, small handgun bullet, small bottleneck case): the steel
    -- core on Ammo Maker's own small handgun AP bullet, the subsonic x0.7
    ["762x25TokAP"] = { "762x25Tok", { bulletType = "ammomaker.ammomaker_BulletHandgunSAP" } },
    ["762x25TokSS"] = { "762x25Tok", { grainsAmount = 8 } },
    -- Special rounds audit (2026-11-25): AP rounds copy Ammo Maker's AP types (its own type may already carry
    -- another mod's round); +P x1.2, subsonic x0.7, the .44 Special about 0.55 of the .44 Magnum's charge
    ["308WinM61"] = { "308WinAP", {} },
    ["3006SpringM2"] = { "3006SpringAP", {} },
    ["545x39SS"] = { "545x39", { grainsAmount = 39 } },
    ["545x39PP"] = { "545x39", { bulletType = "ammomaker.ammomaker_BulletRifleSAP" } },
    ["38SPP"] = { "38SP", { grainsAmount = 14 } },
    ["38SPHP"] = { "38SP", { bulletType = "ammomaker.ammomaker_BulletHandgunMHP" } },
    ["357MagHP"] = { "357Mag", { bulletType = "ammomaker.ammomaker_BulletHandgunMHP" } },
    ["44Spec"] = { "44Mag", { grainsAmount = 17 } },
    ["44MagHP"] = { "44Mag", { bulletType = "ammomaker.ammomaker_BulletHandgunMHP" } },
    ["12Flech"] = { "12Buck00", { bulletType = "GunsOfTien.Flechettes" } },
    ["762x54RB32"] = { "762x54RAP", {} },
}

local SOFT_POINT_RECIPE = "GunsOfTien_MakeSoftPointBullet"
local SOFT_POINT = [[
{
    inputs
    {
        item 1 [ammomaker.ammomaker_BulletRifleS;ammomaker.ammomaker_BulletRifleM] mappers[bulletType] mode:destroy,
        item 1 [Base.SmallFileSet] mode:keep,
    }
    outputs
    {
        item 1 mapper:bulletType,
    }
    itemMapper bulletType
    {
        GunsOfTien.BulletRifleSSP = ammomaker.ammomaker_BulletRifleS,
        GunsOfTien.BulletRifleMSP = ammomaker.ammomaker_BulletRifleM,
    }
}
]]

local HIDDEN = "{ OnAddToMenu = False, NeedToBeLearn = True, category = %s, }"
local LINK_RECIPES = { "GunsOfTien_MakeM27_Links", "GunsOfTien_MakeM13_Links" }

-- A hidden recipe still names its category in every crafting window that queries its tags: the category column is
-- built from the window's whole recipe list (42.21 BaseCraftingLogic.getCategoryList, OnAddToMenu and
-- NeedToBeLearn play no part), so without Ammo Maker our placeholders showed an empty, untranslated "AmmoMakerAmmo"
-- / "AmmoMakerParts" category (reported 2026-11-05). The tag index is built before Lua can drop the tags
-- (CraftRecipeManager.Init from ScriptManager), so each hidden recipe moves to a vanilla category its window
-- already lists: the commonest one among vanilla recipes of that tag.
local PARKED = {
    { "InHandCraft", "Miscellaneous" },
    { "AnySurfaceCraft", "Weaponry" },
    { "PrimitiveFurnace", "Blacksmithing" },
    { "Furnace", "Blacksmithing" },
}

local function parkedCategory(recipe)
    local tags = recipe:getTags()
    for _, entry in ipairs(PARKED) do
        if tags:contains(entry[1]) then return entry[2] end
    end
    return "Miscellaneous"
end

--- Hide a recipe that needs Ammo Maker: no inputs or outputs, off every list, in a vanilla category.
--- Post-93's AmmoMaker.lua uses it too.
---@param name string
function GunsOfTien_HideAmmoMakerRecipe(name)
    local recipe = ScriptManager.instance:getCraftRecipe(name)
    if not recipe then return end
    recipe:getInputs():clear()
    recipe:getOutputs():clear()
    recipe:Load(name, string.format(HIDDEN, parkedCategory(recipe)))
end

-- The flechette pouch (nails, pliers, file: vanilla inputs) is also what Hot Brass - Ammo Crafting's flechette shell
-- takes (HotBrassAmmoCrafting.lua), so with that mod it stays, in its category.
local HOT_BRASS_AMMO_CRAFTING = getActivatedMods():contains("HBAmmoCraft")
local FLECHETTES_RECIPE = "GunsOfTien_MakeFlechettes"

local function hiddenRecipes()
    local names = { SOFT_POINT_RECIPE, "GunsOfTien_MakeBirdshot", "GunsOfTien_ProduceBirdshot" }
    if not HOT_BRASS_AMMO_CRAFTING then names[#names + 1] = FLECHETTES_RECIPE end
    for newType in pairs(NEW_TYPES) do
        names[#names + 1] = "Make" .. newType
        names[#names + 1] = "Produce" .. newType
    end
    return names
end

local function onInitGlobalModData()
    local scripts = ScriptManager.instance
    if AMMO_MAKER then
        -- Ammo Maker's own handler (registered first) hides a part recipe no active round uses; leave it so. The
        -- empty check keeps a second world load in one session from adding the inputs twice.
        local recipe = scripts:getCraftRecipe(SOFT_POINT_RECIPE)
        if recipe and recipe:getInputs():size() == 0 and recipe:getOnAddToMenu() ~= "False" then
            recipe:Load(SOFT_POINT_RECIPE, SOFT_POINT)
        end
        return
    end
    for _, name in ipairs(hiddenRecipes()) do
        GunsOfTien_HideAmmoMakerRecipe(name)
    end
    if HOT_BRASS_AMMO_CRAFTING then
        local recipe = scripts:getCraftRecipe(FLECHETTES_RECIPE)
        if recipe then recipe:Load(FLECHETTES_RECIPE, "{ category = AmmoCrafting, }") end
    end
    for _, name in ipairs(LINK_RECIPES) do
        local recipe = scripts:getCraftRecipe(name)
        if recipe then recipe:Load(name, "{ category = Welding, }") end
    end
end

Events.OnInitGlobalModData.Add(onInitGlobalModData)

if not AMMO_MAKER then return end

ammoMakerAmmoParts["GunsOfTien.BulletRifleSSP"] = {
    partClass = "Projectile",
    partExtraClass = "SoftPoint",
    makeRecipe = "GunsOfTien_MakeSoftPointBullet",
    recycleRecipe = "RecycleBulletsShots",
    recycleMaterial = "Base.IronScrap",
    bulkSize = 100,
    partCat = "Rifle",
    partSize = "S",
    baseType = "ammomaker.ammomaker_BulletRifleS",
    boxType = "GunsOfTien.BoxBulletsRifleSSP",
}
ammoMakerAmmoParts["GunsOfTien.BulletRifleMSP"] = {
    partClass = "Projectile",
    partExtraClass = "SoftPoint",
    makeRecipe = "GunsOfTien_MakeSoftPointBullet",
    recycleRecipe = "RecycleBulletsShots",
    recycleMaterial = "Base.IronScrap",
    bulkSize = 100,
    partCat = "Rifle",
    partSize = "M",
    baseType = "ammomaker.ammomaker_BulletRifleM",
    boxType = "GunsOfTien.BoxBulletsRifleMSP",
}
ammoMakerAmmoParts["GunsOfTien.Birdshot"] = {
    partClass = "Projectile",
    partExtraClass = "Standard",
    makeRecipe = "GunsOfTien_MakeBirdshot",
    produceRecipe = "GunsOfTien_ProduceBirdshot",
    recycleRecipe = "RecycleBulletsShots",
    recycleMaterial = "Base.IronScrap",
    bulkSize = 300,
    partCat = "Shotgun",
    boxType = "GunsOfTien.BoxBirdshot",
}
ammoMakerAmmoParts["GunsOfTien.Flechettes"] = {
    partClass = "Projectile",
    partExtraClass = "Standard",
    makeRecipe = "GunsOfTien_MakeFlechettes",
    recycleRecipe = "RecycleBulletsShots",
    recycleMaterial = "Base.IronScrap",
    bulkSize = 300,
    partCat = "Shotgun",
    boxType = "GunsOfTien.BoxFlechettes",
}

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

local MAP = {
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x39_Bullet_US", ammoType = "762x39SS" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x39_Bullet_SP", ammoType = "762x39SP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x39_Bullet_SteelCore", ammoType = "762x39AP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.9x19_Bullet_Subsonic", ammoType = "9x19ParaSS" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.9x19_Bullet_HollowPoint", ammoType = "9x19ParaHP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.9x19_Bullet_PPP", ammoType = "9x19ParaPPP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.45_Bullet_HollowPoint", ammoType = "45ACPHP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.45_Bullet_P", ammoType = "45ACPP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.9x39_Bullet_SP6", ammoType = "9x39AP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.3006_Bullet_SP", ammoType = "3006SpringSP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.308_Bullet_SP", ammoType = "308WinSP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.12Gauge_Shell_Birdshot", ammoType = "12Bird" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x51_Bullet_M61", ammoType = "308WinM61" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.3006_Bullet_M2", ammoType = "3006SpringM2" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.545x39_Bullet_7U1", ammoType = "545x39SS" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.545x39_Bullet_7N10", ammoType = "545x39PP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.38_Bullet_P", ammoType = "38SPP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.38_Bullet_HollowPoint", ammoType = "38SPHP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.357_Bullet_HollowPoint", ammoType = "357MagHP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.44_Bullet_Special", ammoType = "44Spec" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.44_Bullet_HollowPoint", ammoType = "44MagHP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.12Gauge_Shell_Flechette", ammoType = "12Flech" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x54_Bullet_B32", ammoType = "762x54RB32" },
    -- the P90's SS190 (Post-93's id; moved here 2026-11-03): Ammo Maker's own 57x28 type
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTienPost93.57x28_Bullet", ammoType = "57x28" },
    -- .22 LR: Ammo Maker's own 22LR type (rimfire case, small handgun bullet)
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.22LR_Bullet", ammoType = "22LR" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.22LR_Bullet_Subsonic", ammoType = "22LRSS" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.22LR_Bullet_HollowPoint", ammoType = "22LRHP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.22LR_Bullet_HyperVelocity", ammoType = "22LRHV" },
    -- 7.62x25mm Tokarev and 9x18mm Makarov: Ammo Maker's own types for the plain rounds
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x25_Bullet", ammoType = "762x25Tok" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x25_Bullet_SteelCore", ammoType = "762x25TokAP" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.762x25_Bullet_Subsonic", ammoType = "762x25TokSS" },
    { modId = "GoMExtensionGunsOfTien", itemType = "GunsOfTien.9x18_Bullet", ammoType = "9x18Mak" },
}

MAP.gunsOfTien = true

-- The first free slot from the top (Guns of Marz and Vanilla Weapons Plus both take Map0), or ours again when Lua
-- runs this file a second time.
local slot
for i = 9, 0, -1 do
    local current = _G["ammoMakerAddAmmoTypesMap" .. i]
    if type(current) == "table" and current.gunsOfTien then
        slot = i
        break
    end
    if current == nil and not slot then slot = i end
end
if slot then
    _G["ammoMakerAddAmmoTypesMap" .. slot] = MAP
else
    print("[GunsOfTien] every Ammo Maker API slot is taken, the new rounds cannot be crafted with Ammo Maker")
end
