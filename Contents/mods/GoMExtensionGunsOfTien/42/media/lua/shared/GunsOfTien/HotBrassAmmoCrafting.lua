--[[
    Guns of Tien -- Hot Brass - Ammo Crafting (workshop 3610677934, mod id HBAmmoCraft, optional): every round of
    both mods can be assembled at its Reloading Bench from picked-up brass and taken apart again, like its own.

    It ships recipes for only some of our rounds (its RecipeControl.lua: the ones named in scripts/hbac.py). Without
    the rest, the only recipes for a casing we share with another calibre were that calibre's: the M7's and M250's
    6.8x51mm brass is Hot Brass's 7.62x51 casing, so it went back together only as .308 / 7.62x51 (reported
    2026-12-15: "all new ammunition is turning into 308 Winchester"). The others get a Make and a Disassemble recipe
    of ours (scripts/GunsOfTien/recipes_hbac.txt, Post-93's scripts/GunsOfTienPost93/recipes_hbac.txt), written as
    its own: same timed action, time, XP, tags (the bench's AmmoReloadingBench, any surface for disassembly) and
    category. They are placeholders with empty inputs and outputs, filled here at OnInitGlobalModData (before
    PostWorldDictionaryInit resolves them), its own way (its RecipeControl.lua fills its placeholders with
    recipe:Load then too): an output naming a missing item must never be in a script. Without the mod they are
    hidden as the Ammo Maker ones are (GunsOfTien_HideAmmoMakerRecipe, AmmoMaker.lua).

    The rows (projectile, primer, counts) are generated from scripts/gen_scripts.py and post93/gen_post93_ammo.py
    into GunsOfTien/HotBrassAmmoCraftingRounds.lua and GunsOfTienPost93/HotBrassAmmoCrafting.lua. The casing is read
    here from Hot Brass's own SpentCasingPhysics.AMMO_TO_CASING, which each mod's server/.../HotBrass.lua fills: the
    casing the gun throws, so brass always goes back into the round it came from. A round with no casing there is
    hidden and logged.
--]]

GunsOfTien_HotBrassAmmoCrafting = GunsOfTien_HotBrassAmmoCrafting or { rounds = {} }
local HBAC = GunsOfTien_HotBrassAmmoCrafting

local MOD_ID = "HBAmmoCraft"

local MAKE = [[
{
    inputs {
        item 1 [%s] flags[Prop2],
        item %d [%s],
        item %d [%s],
        item %d [Base.GunPowder],
    }
    outputs {
        item 1 %s,
    }
}
]]

local DISASSEMBLE = [[
{
    inputs {
        item 1 tags[base:pliers;base:visegrips] mode:keep flags[Prop2],
        item 1 [%s] mode:destroy flags[IsExclusive;Prop1],
    }
    outputs {
        item 1 %s,
        item %d %s%s,
        item %d %s,
        item %d Base.GunPowder flags[HasOneUse],
    }
}
]]

--- Add rounds (a generated table per mod); a second call for the same round replaces it.
function HBAC.Add(rounds)
    for _, row in ipairs(rounds) do
        HBAC.rounds[row.round] = row
    end
end

--- The Make and Disassemble recipe names of a round, as scripts/hbac.py writes them.
function HBAC.RecipeNames(roundType)
    local module, item = roundType:match("^([^.]+)%.(.+)$")
    return module .. "_HBAC_Make_" .. item, module .. "_HBAC_Disassemble_" .. item
end

local function casingFor(roundType)
    local ok, physics = pcall(require, "SpentCasingPhysics/Init")
    if not ok or type(physics) ~= "table" or not physics.AMMO_TO_CASING then return nil end
    return physics.AMMO_TO_CASING[roundType]
end

local function fill(name, text)
    local recipe = ScriptManager.instance:getCraftRecipe(name)
    if not recipe then return end
    recipe:getInputs():clear()
    recipe:getOutputs():clear()
    recipe:Load(name, text)
end

local function onInitGlobalModData()
    local active = getActivatedMods():contains(MOD_ID)
    for roundType, row in pairs(HBAC.rounds) do
        local make, disassemble = HBAC.RecipeNames(roundType)
        local casing = active and casingFor(roundType)
        local skipped = row.unless and getActivatedMods():contains(row.unless)
        if casing and not skipped then
            -- a drainable part (flechettes) is counted in uses, and comes back as single uses like the powder
            local scriptItem = getScriptManager():getItem(row.projectile)
            local uses = scriptItem and scriptItem:getItemType() == ItemType.DRAINABLE and " flags[HasOneUse]" or ""
            fill(make, string.format(MAKE, casing, row.projectiles, row.projectile, row.primers, row.primer,
                row.powder, roundType))
            fill(disassemble, string.format(DISASSEMBLE, roundType, casing, row.projectiles, row.projectile, uses,
                row.primers, row.primer, row.powder))
        else
            if active and not casing then
                print("[GunsOfTien] Hot Brass - Ammo Crafting: no casing for " .. roundType .. ", its recipes are hidden")
            end
            GunsOfTien_HideAmmoMakerRecipe(make)
            GunsOfTien_HideAmmoMakerRecipe(disassemble)
        end
    end
end

Events.OnInitGlobalModData.Add(onInitGlobalModData)
