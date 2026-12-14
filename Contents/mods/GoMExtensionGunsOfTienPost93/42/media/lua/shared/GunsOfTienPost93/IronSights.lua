--[[
    Guns of Tien - Post-93 -- the iron sights follow the optic (user, 2026-11-13; CLAUDE.md "Iron sights under
    optics").

    Every gun of both mods that takes an optic was gone through. The ones with flip-up iron sights show them as the
    real gun would under what is in their Scope slot, through Gunworks' ConditionalModel (a StatsFactory layer that
    sets the gun's WeaponSprite on every ReapplyAllModifiers: equip, attach, detach, load; the sprite is saved per
    gun). Each state is a model of its own with the gun's points (gen_post93_guns.py `SIGHT_STATES`, meshes from
    scripts/post93/build_sight_states.py and, for the HK416, build_hk416.py):
    - no optic: both sights up (the gun's own model);
    - any optic, `_FD`: both folded (user, 2026-12-15: "for M7 and M250 AND ALL GUNS. iron sights need to be
      flipped down if there's a sight or a scope"). Until then a red dot or holographic sight kept the front up
      (`_RD`, rear folded only); those models stay in the scripts, since a gun saves its sprite, but no rule picks
      them;
    - `_FDX`: the same with the rear sight taken off the rail, for the optics whose mount sits on its spot
      (measured: the Elcan and the TR06X on the SCAR-L; the Kobra, the Elcan and the TR06X on the HK416).
    Guns: MP7A1, MP7A2, SCAR-L, SCAR-H, the four Vectors (modelled folded until now), the HK416, and the HK416 .22
    Quad Rail Pistol (registered in HK416_22.lua: Walther's clamped-on sights come off instead of folding), the
    HK417s, the M7, M8, M250 and M250A1. Another mod's optic folds them too: the rule is "the Scope slot is empty =
    sights up", everything else the default. The others keep theirs: fixed sights the optics clear (Uzis, TMP, RPKs, Grozas, M249, UMPs,
    whose long scopes are drawn further forward), the pistols' slide sights, guns with no iron sights (AUG A3 family,
    MDRx, P90 TR, PS90), integral optics (AUG A1, SR-25) and the Mk 11 (its front sight is already folded).
--]]

local ConditionalModel = require("WeaponSystems/Utils/ConditionalModel")

local IronSights = {}

-- GoM's optics, without and with magnification (no rule tells them apart any more; kept for the art scripts' notes)
IronSights.RED_DOTS = {
    "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.Aimpoint_Sight", "MarzGuns.OKP3_Sight",
    "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight",
}
IronSights.SCOPES = {
    "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope",
    "MarzGuns.TR06X_Scope", "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope",
}

local M = "GunsOfTienPost93."

--- gun: the item's full type (also its own model, sights up). removed: optic -> state suffix ("_FDX") for the
--- optics whose mount sits on the rear sight's spot; checked first. Then an empty Scope slot = the gun's own model
--- (Gunworks compares the slot's full type, `false` when empty, with each entry of the list), any optic = `_FD`.
function IronSights.Register(gun, removed)
    local rules = {}
    for optic, suffix in pairs(removed or {}) do
        rules[#rules + 1] = { parts = { Scope = optic }, model = gun .. suffix }
    end
    rules[#rules + 1] = { parts = { Scope = { false } }, model = gun }
    ConditionalModel.Register(gun, { rules = rules, default = gun .. "_FD" })
end

for _, gun in ipairs({ "MP7A1", "MP7A2", "SCARH", "VECTOR45", "VECTOR9", "VECTORCRB", "VECTORSDP" }) do
    IronSights.Register(M .. gun)
end
IronSights.Register(M .. "SCARL", { ["MarzGuns.ElcanX2_Scope"] = "_FDX", ["MarzGuns.TR06X_Scope"] = "_FDX" })
IronSights.Register(M .. "HK416", { ["MarzGuns.Kobra_Sight"] = "_FDX", ["MarzGuns.ElcanX2_Scope"] = "_FDX",
    ["MarzGuns.TR06X_Scope"] = "_FDX" })

return IronSights
