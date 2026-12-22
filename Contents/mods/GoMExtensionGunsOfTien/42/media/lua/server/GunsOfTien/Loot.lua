--[[
    Guns of Tien -- loot for AWC's Mk9 suppressor (shared/GunsOfTien/Suppressors.lua) and the M249

    The Mk9 joins Guns of Marz's MarzGuns.World_Suppressor_Spawner (SWAT gun storage, police evidence, drug labs, drug
    shacks) in GoM's 9mm alternative, one more equal choice beside its M&P and Shh9: since GoM's November 2026 update
    each alternative there is a can and its family's mount device ("Ensure a muzzle mount device per suppressor
    spawn"), so a found Mk9 comes with GoM's 9mm mount (renamed "9x19mm Family Muzzle Mounting Device", user,
    2026-11-23), which GoM also spawns in place of vanilla's Improved Choke Tube; the main mod's old 9x19mm SMG mount
    device is no longer spawned. The real muzzle devices go into MarzGuns.World_Muzzle_Device_Spawner the same way,
    GoM's AR devices being one alternative with the AR mount: one alternative per family, the devices with their
    family's mount (AK, 9x19mm, .45). Found guns come without a mount device or a can, as
    GoM's guns come without them. Everything follows GoM's own loot and its
    LootMultiplier, which scales how often GoM places these spawners. The items are taken out again before the next
    world adds them (Lua is not always reloaded).

    The M249 Light Machine Gun spawns where GoM's M60 does (user, 2026-10-22; shared/GunsOfTien/M249.lua): an
    alternative in MarzGuns.Zombie_Army_Rifle_Spawner (the gun on army zombies' backs, beside GoM's M16 family, M14
    and M60) and in MarzGuns.World_Army_Heavy_Spawner (army storage, heavy army truck beds, beside its M79 and M60),
    packed as GoM's M60 kits there (the gun, up to 2 or 3 200-round boxes, up to 4 boxes of GoM's 5.56). Loose
    200-round boxes go into army ammunition storage at the M60 box's weights (GoM's ItemInsertion: 3 and 2), scaled by
    GoM's LootMultiplier as GoM scales its own. No civilian had one in 1993.
    Belt links (shared/GunsOfTien/BeltLinks.lua): a box of M27 links in each M249 kit and of M13 links in each of
    GoM's M60 kits (up to as many as the kit's belt boxes, a group added to GoM's own alternative), and loose boxes of
    both beside the belt boxes in army ammunition storage, at the belt boxes' weights. None of the link boxes while
    the sandbox option BeltLinks is off.
    The Uzis (shared/GunsOfTien/Uzi.lua; docs/design.md 4f) go where GoM's own SMGs of their kind do, one alternative
    per spawner whose gun slot picks one Uzi at random (GoM's MP5 family, Post-93's MP7s), so GoM's guns keep most of
    their share: MarzGuns.World_Short_SMG_Spawner (gun stores, pawn shops, survivalist glove boxes, bandit bags; beside
    its MP5K, TEC-9 and MAC-10) any of the three with up to 6 magazines and 6 boxes as GoM's kits there, and
    MarzGuns.Zombie_Police_SMG_Spawner (SWAT zombies, police bags, prison riot storage, SWAT vehicles; beside its MP5
    family) the Uzi alone with up to 4 and 4 as its MP5 kit: that spawner also hangs its gun on SWAT zombies' backs
    (GoM's AttachedWeaponDefinitions gunOnBackSWAT), where a holstered Mini Uzi does not belong. And
    MarzGuns.Zombie_Crime_Rifle_Spawner (user, 2026-10-23: the 1980s' drug-trade gun; criminal and bounty hunter
    zombies' backs, bandit bags, pawn shops' special guns, plank stashes; beside GoM's one FNC / XM177 kit, so an
    Uzi is half of what it gives) the Uzi alone, also a back-slot gun, with up to 4 of its 32-round magazines and 4
    boxes as GoM's kit there (its standard magazine only). The long 40 and 50 come loose only, in
    MarzGuns.World_HighCap_Tactical_Magazine_Spawner (placed while GoM's SpawnHighCapMags is on), each with up to
    two boxes as GoM's MP5 drums.
    The SR-25 (shared/GunsOfTien/SR25.lua; docs/design.md 4l; user, 2026-11-12: "like PSG for SR-25") goes where GoM's
    PSG-1 does, packed as its kits: MarzGuns.Zombie_Mercenary_Sniper_Spawner (mercenary snipers) and
    MarzGuns.World_Import_Rifle_Spawner (gun stores, pawn shops, police evidence, rifle cases).
    The Steyr TMP (shared/GunsOfTien/TMP.lua; docs/design.md 4m; user, 2026-11-11) is one more kit in
    MarzGuns.World_Short_SMG_Spawner beside the Uzis' (the gun, up to 6 of its 15 / 30-round magazines and 6 boxes of
    GoM's 9mm, as GoM's kits there): a holstered machine pistol like its MP5K, TEC-9 and MAC-10.
    The Skorpion vz. 82 (shared/GunsOfTien/Skorpion.lua; docs/design.md 4s; user, 2026-11-26) is a smuggled gun: its
    kit (the gun, up to 6 of its 12 / 24-round magazines and 6 boxes of the main mod's 9x18mm Makarov, which has no
    loot of its own) lies with GoM's Russian guns (MarzGuns.World_Russian_Rifle_Spawner); with Extend Loot Areas on
    it is in the short SMG spawner beside the TMP's instead (see SKORPION_KIT). Its 30-round magazine comes loose
    with the Uzi's long ones.
    The Steyr AUG A1 (shared/GunsOfTien/AUG.lua; docs/design.md 4g; user, 2026-10-27) is an import as GoM's FNC, FAL,
    G3 and FAMAS are: one more alternative in MarzGuns.World_Import_Rifle_Spawner (gun stores, pawn shops' special
    guns, police evidence, survivalist trucks, rifle cases, late gun finds), packed as GoM's civilian FNC kit there
    (the gun, up to 6 of its 30-round magazines, up to 6 boxes of .223: the AUG/SA was a civilian import). Its 42-round
    magazine comes loose only, one more choice in MarzGuns.World_HighCap_AR_Magazine_Spawner's list beside GoM's long
    STANAGs (placed while GoM's SpawnHighCapMags is on).
    The OTs-02 Kiparis (shared/GunsOfTien/Kiparis.lua; user, 2026-12-02) goes where the Skorpion does, by the same
    Extend Loot Areas rule (KIPARIS_KIT: the gun, up to 6 of its 20 / 30-round magazines, up to 6 boxes of 9x18mm).
    The PKM (shared/GunsOfTien/PKM.lua; user, 2026-12-02) is a third Soviet machine gun beside the RPKs and the RPD:
    its kit (the gun, up to 3 of its 100-round belt boxes, up to 6 boxes of GoM's 7.62x54mmR) in
    MarzGuns.World_Russian_Rifle_Spawner.
    The Galil ARM and SAR (shared/GunsOfTien/Galil.lua; user, 2026-12-02) are imports too (Action Arms brought both
    in as semi-automatics until the 1989 ban): two more alternatives in MarzGuns.World_Import_Rifle_Spawner packed as
    the AUG's (the gun, up to 6 of its 35-round magazines, up to 6 boxes of .223). The ARM's 50 comes loose only,
    beside GoM's long STANAGs in MarzGuns.World_HighCap_AR_Magazine_Spawner.
    The Glock 21 (shared/GunsOfTien/Glock21.lua; user, 2026-10-30) goes where GoM's Glock 17 does: one more
    alternative in MarzGuns.Zombie_Civilian_Handgun_Spawner and MarzGuns.Zombie_Police_Handgun_Spawner (the gun, up
    to 4 of its magazines and 4 boxes of GoM's .45, as its Glock 17 kits there) and in
    MarzGuns.World_Import_Pistol_Spawner (gun stores, beside its USP; up to 6 and 6).
    The RPK and RPK-74 (shared/GunsOfTien/RPK.lua; user, 2026-11-02) go where GoM's AK-47 and AK-74 do in the world:
    one alternative each in MarzGuns.World_Russian_Rifle_Spawner (drug labs and shacks, police evidence, survivalist
    and bandit vehicles, late safehouse bins and gun finds, plank stashes), packed as GoM's AK kits there (the gun, up
    to 6 of its own magazines, the RPK's 40 or the Bakelite 45, up to 6 boxes). Not on survivalist zombies' backs.
    The RPK's 40 and 75-round drum also come loose in MarzGuns.World_HighCap_Russian_Magazine_Spawner (drug labs and
    shacks, survivalist glove boxes and truck beds; placed while GoM's SpawnHighCapMags is on), beside GoM's 75 box
    and AK-74 drum, each with up to two boxes.
    The RPD (shared/GunsOfTien/RPD.lua; user, 2026-11-02) is a third kit there beside the RPKs: the gun, up to 3 of its
    belt drums, up to 6 boxes of GoM's 7.62x39. Its drum does not come loose.
    The SVU (shared/GunsOfTien/SVU.lua; user, 2026-11-20) goes where GoM's SVD does, packed as its kits there: one
    more alternative in MarzGuns.World_Russian_Rifle_Spawner and in MarzGuns.Zombie_Mercenary_Sniper_Spawner (the gun,
    GoM's SVD magazines and 7.62x54R boxes).
    The Walther PPK .22 (shared/GunsOfTien/PPK.lua; user, 2026-11-19) goes where GoM's civilian pistols do, packed as
    the Glock 21's kits there (the gun, up to 4 or 6 of its magazines, as many .22 LR boxes): one more alternative in
    MarzGuns.Zombie_Civilian_Handgun_Spawner and MarzGuns.World_Import_Pistol_Spawner (gun stores, an import); not the
    police spawner (no US police force carried it).
    The AC-556 (shared/GunsOfTien/AC556.lua; user, 2026-12-02), Ruger's select-fire Mini-14, sold to police and
    government only: one more kit in MarzGuns.Zombie_Police_Rifle_Spawner (GoM's Mini-14 magazines, 5.56 boxes).
    The Colt 635 (shared/GunsOfTien/Colt635.lua; user, 2026-12-02), Colt's 9mm AR submachine gun of US police, the
    DEA and the Marshals: one more kit in MarzGuns.Zombie_Police_SMG_Spawner beside the Uzi's (its Uzi-type
    magazines and 9mm boxes).
    The M3A1 "grease gun" (shared/GunsOfTien/M3.lua; user, 2026-12-02) was still the US Army's tank crews' gun in
    1993 (replaced by the M4 later in the decade), and Fort Knox, the Armor School, is in Knox County: one more kit
    in MarzGuns.World_Army_Rifle_Spawner (army gun storage, army truck beds, bunkers; beside GoM's M16s, M14 and M24),
    and a surplus or bring-back gun beside GoM's Thompson in MarzGuns.World_Oldies_Spawner; both packed as GoM's kits
    there (the gun, up to 6 of its own magazines, up to 6 boxes of GoM's .45).
    The Makarov PM (shared/GunsOfTien/Makarov.lua; user, 2026-12-02) was a legal import (East German and Bulgarian
    surplus from 1991): packed as the PPK's kits, with 9x18mm boxes, in MarzGuns.Zombie_Civilian_Handgun_Spawner and
    MarzGuns.World_Import_Pistol_Spawner.
    The Tokarev TT-33 (shared/GunsOfTien/TT33.lua; user, 2026-11-25) is a war bring-back and an import: one more
    alternative beside GoM's Thompson, BAR, Garand and Mosin in MarzGuns.World_Oldies_Spawner and in
    MarzGuns.World_Import_Pistol_Spawner (surplus Tokarevs were sold in the US), packed as the Glock 21's kits (the
    gun, up to 6 of its magazines, as many 7.62x25mm boxes). Not MarzGuns.Zombie_Oldies_Spawner: that one hangs its
    guns on zombies' backs. Its round has no loot of its own: it comes with the gun's kits (the special loads
    never spawn).
    The PPSh-41 (shared/GunsOfTien/PPSH41.lua; user, 2026-11-25) is a wartime gun and a bring-back: one more
    alternative beside GoM's Thompson in MarzGuns.World_Oldies_Spawner (the gun, up to 3 drums, up to 3 box
    magazines, up to 6 boxes of 7.62x25mm) and MarzGuns.Zombie_Oldies_Spawner (GoM's own layout there: the gun
    and drums in one group, up to 4 boxes).
    The .22 LR box and carton (the plain round; the special loads never spawn) beside vanilla's 9mm box and carton in
    every list that has them, civilian homes included: .22 LR was the commonest round in America (moved here from
    Post-93's Loot.lua with the PPK, 2026-11-19, so a server without the add-on has .22 ammunition for it).
    The P90 with its ring sight (shared/GunsOfTien/P90.lua; user, 2026-11-03) where Post-93's P90 TR goes outside
    GoM's post-1993 spawner: one more kit in MarzGuns.Zombie_Police_SMG_Spawner (SWAT zombies, police bags, prison
    riot storage, SWAT vehicles), packed as the TR's there (the gun, up to 3 magazines, up to 2 boxes of SS190).
    The P90's ammunition moved here from Post-93 with it (the SP90 and its mount device stayed there), routed as it
    was there: the SS190 box and carton beside vanilla's 9mm box and carton in police, SWAT and gun store lists only (5% of their
    weight, scaled by GoM's LootMultiplier).
    The SP101s (shared/GunsOfTien/SP101.lua; user, 2026-12-22), a police backup and carry revolver of 1989: the .357s
    beside GoM's Detective and Python in MarzGuns.Zombie_Civilian_Revolver_Spawner (up to 3 boxes of GoM's .357 or
    .38) and MarzGuns.Zombie_Police_Revolver_Spawner (2 to 4 of their speedloaders too, as the Python there); the .22
    is a trail and practice gun, civilians only. The 10/22s (shared/GunsOfTien/R1022.lua; the same day), the .22
    rifle of every farm and gun shop: one alternative whose gun slot picks either, in
    MarzGuns.Zombie_Civilian_SemiRifle_Spawner and MarzGuns.Zombie_Hunter_SemiRifles_Spawner, with up to 4 of its
    10-round magazines and 2 to 4 boxes of .22 LR; the 25 and 30 come loose only, one alternative in
    MarzGuns.World_HighCap_Tactical_Magazine_Spawner.
    GoM's own high-capacity magazines keep their rate (bug report, 2026-12-18: "drum magazines in the GoM mod do not
    spawn"): a GoM spawner picks one of its alternatives evenly (ItemSpawner.lua, r:random(#entry)), so every magazine
    both mods add to a World_HighCap_*_Magazine_Spawner made GoM's rarer (the MP5 100 drum 1 roll in 8 in plain GoM,
    1 in 48 with both mods). The loot lists are fixed before any addition exists (OnPostDistributionMerge is before
    OnInitGlobalModData), so each mod counts what it will add at file load (GunsOfTien_HighCapAdded) and at the merge
    every list weight of those spawners is multiplied by 1 / GoM's share (tactical x2, x6 with Post-93; Russian x2,
    x4; AR x2): GoM's magazines as often as without the mods, ours on top, each as often as one of GoM's.
    Sandbox GunsOfTien.HighCapMagLootPercent, "High-Capacity Magazine Loot (%)" (0 to 200, 100 by default; user,
    2026-12-18: "turn it into a sandbox option where it is a percentage boost or cut") scales that: the weight of every
    GoM high-capacity magazine spawner (the Oldies one, which gets nothing from us, too) x the factor above x the
    percentage, so 100 is plain GoM's rate for GoM's magazines, 0 none of the loose ones, 200 twice as many. Read at
    the merge, as GoM's LootMultiplier and Gun Loot (%) are (GunLoot.lua's header says what that means for a
    continued single player save).
--]]

require("Items/ProceduralDistributions")

-- { GoM table module, map field, key, our items[, an item of the alternative to join] }: each goes into the first
-- item list of the first alternative, or of the alternative whose first list holds that item
local LISTS = {
    { "MarzWeapons/OnCreate/ItemSpawnerTable", "ItemSpawnerMap", "MarzGuns.World_Suppressor_Spawner",
        { "GunsOfTien.Mk9_Suppressor" }, "MarzGuns.M&P_Suppressor" },
    { "MarzWeapons/OnCreate/ItemSpawnerTable", "ItemSpawnerMap", "MarzGuns.World_HighCap_AR_Magazine_Spawner",
        { "GunsOfTien.556x45Magazine42_AUG", "GunsOfTien.556x45Magazine100_AUG",       -- the C-Mags (2026-12-02),
          "GunsOfTien.223Magazine100_Mini14",                                           -- beside GoM's own
          "GunsOfTien.556x45Magazine50_GALIL" } },                                      -- the Galil ARM's 50
    -- cheek pads (CheekPads.lua) beside the magnified scopes they go with: gun stores, hunting lockers, garages,
    -- army storage (GoM's ItemInsertion.lua), one more choice in the scope list. The P90 riser fits only
    -- Post-93's P90 TR, so Post-93's Loot.lua adds it
    { "MarzWeapons/OnCreate/ItemSpawnerTable", "ItemSpawnerMap", "MarzGuns.World_Optics_Magnified_Spawner",
        { "GunsOfTien.Leather_Cheek_Pad",
          "GunsOfTien.HK_Cheek_Piece",
          "GunsOfTien.Nylon_Cheek_Rest",
          "GunsOfTien.Universal_Cheek_Pad",
          "GunsOfTien.AUG_Cheek_Rest" } },
    -- the UP-1 riser with GoM's Russian attachments (PSO-1, PBS-1, AK mount)
    { "MarzWeapons/OnCreate/ItemSpawnerTable", "ItemSpawnerMap", "MarzGuns.World_Russian_Attachment_Spawner",
        { "GunsOfTien.UP1_Cheek_Riser" } },
    -- the bolt-action rifles' cartridge holder (StockAmmo.lua) where GoM's Shellholder comes from: vanilla's ammo straps
    { "MarzWeapons/OnCreate/VanillaReplacerTable", "VanillaAttachmentMap", "Base.AmmoStraps",
        { "GunsOfTien.Cartridge_Holder" } },
    -- the stock pads (StockPads.lua) where the game's own Recoil Pad, which GoM replaces, would be
    { "MarzWeapons/OnCreate/VanillaReplacerTable", "VanillaAttachmentMap", "Base.RecoilPad",
        { "GunsOfTien.P90_Stock_Pad", "GunsOfTien.AUG_Stock_Pad" } },
}

-- the real muzzle devices (MuzzleFamilies.lua): one alternative per family in GoM's muzzle device spawner, the
-- devices and their family's mount, as GoM's AR devices with the AR mount (the main mod's devices; Post-93's own).
-- A device merged into another (`replacedBy`) never spawns; one that fits several mounts (the Clark) spawns with each
-- of them but an old merged mount (GunsOfTien_ReplacedParts, Suppressors.lua).
local DEVICE_ALTERNATIVES = {}
do
    -- the table's suppressors (`can`, 2026-12-01) the same way in GoM's suppressor spawner
    local byMount, order = {}, {}
    for device, d in pairs(require("GunsOfTien/MuzzleDevicesTable")) do
        if device:sub(1, 11) == "GunsOfTien." and not d.replacedBy then
            for _, mount in ipairs(d.mounts) do
                -- a mount of the other mod (an invented part fits Post-93's 4.6x30mm, 5.7x28mm, 9x39mm and
                -- 7.62x51mm mounts too) only spawns while that mod is on
                if not (GunsOfTien_ReplacedParts and GunsOfTien_ReplacedParts[mount])
                    and ScriptManager.instance:getItem(mount) then
                    local key = (d.can and "can " or "device ") .. mount
                    if not byMount[key] then
                        byMount[key] = { mount = mount, items = {}, spawner = d.can
                            and "MarzGuns.World_Suppressor_Spawner" or "MarzGuns.World_Muzzle_Device_Spawner" }
                        order[#order + 1] = key
                    end
                    table.insert(byMount[key].items, device)
                end
            end
        end
    end
    table.sort(order)
    for _, key in ipairs(order) do
        local group = byMount[key]
        table.sort(group.items)
        DEVICE_ALTERNATIVES[#DEVICE_ALTERNATIVES + 1] = { group.spawner, {
            { items = group.items, maxAmountChance = 1 },
            { items = { group.mount }, maxAmountChance = 1 },
        } }
    end
end

-- M249 kits, GoM's M60 kits in the same spawners: { spawner, belt boxes }
local M249_SPAWNERS = {
    { "MarzGuns.Zombie_Army_Rifle_Spawner", 2 },
    { "MarzGuns.World_Army_Heavy_Spawner", 3 },
}

local function beltLinks()
    return GunsOfTien_BeltLinks ~= nil and GunsOfTien_BeltLinks.isEnabled()
end

local function m249Alternative(boxes)
    local alternative = {
        { items = { "GunsOfTien.M249" }, maxAmountChance = 1 },
        { items = { "GunsOfTien.556x45Box200_M249" }, maxAmountChance = boxes },
        { items = { "MarzGuns.556x45_Box" }, maxAmountChance = 4 },
    }
    if beltLinks() then
        alternative[#alternative + 1] = { items = { "GunsOfTien.LinkBox_M27" }, maxAmountChance = boxes }
    end
    return alternative
end

-- Uzi kits: { spawner, guns, magazines, magazines and boxes }; high-capacity magazines: { spawner, magazine }
local function uziAlternative(guns, mags, count)
    return {
        { items = guns, maxAmountChance = 1 },
        { items = mags, maxAmountChance = count },
        { items = { "MarzGuns.9x19_Box" }, maxAmountChance = count },
    }
end
local UZI_ALTERNATIVES = {
    { "MarzGuns.World_Short_SMG_Spawner", uziAlternative(
        { "GunsOfTien.UZI", "GunsOfTien.MINIUZI", "GunsOfTien.MICROUZI" },
        { "GunsOfTien.9x19Magazine20_UZI", "GunsOfTien.9x19Magazine25_UZI", "GunsOfTien.9x19Magazine32_UZI" }, 6) },
    { "MarzGuns.Zombie_Police_SMG_Spawner", uziAlternative(
        { "GunsOfTien.UZI" },
        { "GunsOfTien.9x19Magazine25_UZI", "GunsOfTien.9x19Magazine32_UZI" }, 4) },
    -- the AC-556 (2026-12-02): Ruger sold it to police and government only: GoM's police rifles (M16A1, XM177,
    -- CAR-15), with GoM's Mini-14 magazines and 5.56 boxes
    { "MarzGuns.Zombie_Police_Rifle_Spawner", {
        { items = { "GunsOfTien.AC556" }, maxAmountChance = 1 },
        { items = { "MarzGuns.223Magazine20_Mini14", "MarzGuns.223Magazine30_Mini14" }, maxAmountChance = 4 },
        { items = { "MarzGuns.556x45_Box" }, maxAmountChance = 4 },
    } },
    -- the Colt 635 (2026-12-02): US police, DEA and Marshals SMG, with its Uzi-type magazines, beside the Uzi
    { "MarzGuns.Zombie_Police_SMG_Spawner", uziAlternative(
        { "GunsOfTien.COLT635" },
        { "GunsOfTien.9x19Magazine20_UZI", "GunsOfTien.9x19Magazine32_UZI" }, 4) },
    { "MarzGuns.Zombie_Crime_Rifle_Spawner", uziAlternative(
        { "GunsOfTien.UZI" }, { "GunsOfTien.9x19Magazine32_UZI" }, 4) },
}
for _, mag in ipairs({ "GunsOfTien.9x19Magazine40_UZI", "GunsOfTien.9x19Magazine50_UZI",
    "GunsOfTien.9x19Magazine100_UZI" }) do                                -- its Beta C-Mag too (2026-12-02)
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_HighCap_Tactical_Magazine_Spawner", {
        { items = { mag }, maxAmountChance = 1 },
        { items = { "MarzGuns.9x19_Box" }, maxAmountChance = 2 },
    } }
end
-- the Steyr TMP kit beside the Uzis' in the short SMG spawner (GoM's MP5K / TEC-9 / MAC-10 kits there: 6 and 6)
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Short_SMG_Spawner", uziAlternative(
    { "GunsOfTien.TMP" }, { "GunsOfTien.9x19Magazine15_TMP", "GunsOfTien.9x19Magazine30_TMP" }, 6) }
-- The Skorpion vz. 82 kit (user, 2026-11-26), with the main mod's 9x18mm boxes: the round has no loot of its own, it
-- comes with its guns. Where it goes follows Extend Loot Areas (user, the same day: "Extend Loot off should be lore
-- accurate while extend loot on should expose the guns to loot distribution regardless of lore"; the third field,
-- "lore" = only with the option off, "extended" = only with it on):
-- - off: a Czechoslovak army machine pistol was sold in no American gun store in 1993; it is a smuggled gun, so it
--   lies with GoM's Russian guns (drug labs and shacks, drug money, police evidence, stashes, survivalists' and
--   bandits' vehicles, late homes), a spawner no zombie carries while the option is off;
-- - on: that spawner goes onto zombies' backs (ExtendLootAreas.lua's EXTENDED_SLOTS), no place for a holstered
--   gun, so the kit moves to GoM's short SMG spawner beside the Uzis' and the TMP's: gun stores, pawn shops,
--   glove boxes, bandit bags, homes, and with the option shoulder holsters, drug labs, shacks and stashes.
-- Its long 30-round magazine comes loose, as the Uzi's long ones.
local SKORPION_KIT = {
    { items = { "GunsOfTien.SKORPION" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.9x18Magazine12_SKORPION", "GunsOfTien.9x18Magazine24_SKORPION" }, maxAmountChance = 6 },
    { items = { "GunsOfTien.9x18_Box" }, maxAmountChance = 6 },
}
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", SKORPION_KIT, "lore" }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Short_SMG_Spawner", SKORPION_KIT, "extended" }
-- The Kiparis kit (2026-12-02) goes where the Skorpion's does, by the same Extend Loot Areas rule: a Russian police
-- gun of 1991 was in no American shop in 1993 (lore: with GoM's Russian guns; extended: the short SMG spawner)
local KIPARIS_KIT = {
    { items = { "GunsOfTien.KIPARIS" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.9x18Magazine20_KIPARIS", "GunsOfTien.9x18Magazine30_KIPARIS" }, maxAmountChance = 6 },
    { items = { "GunsOfTien.9x18_Box" }, maxAmountChance = 6 },
}
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", KIPARIS_KIT, "lore" }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Short_SMG_Spawner", KIPARIS_KIT, "extended" }
-- The PM-63 RAK, the Sa vz. 26 / vz. 24 and the APS Stechkin (2026-12-08) by the same rule: Warsaw Pact service guns
-- that no American shop sold in 1993 (lore: with GoM's Russian guns; extended: the PM-63 with the short SMGs, the Sa
-- guns with the wartime ones, the APS with the imported pistols, now and then with its holster-stock)
local PM63_KIT = {
    { items = { "GunsOfTien.PM63" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.9x18Magazine15_PM63", "GunsOfTien.9x18Magazine25_PM63" }, maxAmountChance = 6 },
    { items = { "GunsOfTien.9x18_Box" }, maxAmountChance = 6 },
}
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", PM63_KIT, "lore" }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Short_SMG_Spawner", PM63_KIT, "extended" }
for _, gun in ipairs({ "SA26", "SA24" }) do
    local kit = {
        { items = { "GunsOfTien." .. gun }, maxAmountChance = 1 },
        { items = { "GunsOfTien.762x25Magazine32_SA26" }, maxAmountChance = 6 },
        { items = { "GunsOfTien.762x25_Box" }, maxAmountChance = 6 },
    }
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", kit, "lore" }
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Oldies_Spawner", kit, "extended" }
end
local APS_KIT = {
    { items = { "GunsOfTien.APS" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.9x18Magazine20_APS" }, maxAmountChance = 6 },
    { items = { "GunsOfTien.APS_Holster_Stock" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.9x18_Box" }, maxAmountChance = 6 },
}
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", APS_KIT, "lore" }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Import_Pistol_Spawner", APS_KIT, "extended" }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_HighCap_Tactical_Magazine_Spawner", {
    { items = { "GunsOfTien.9x18Magazine30_SKORPION" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.9x18_Box" }, maxAmountChance = 2 },
} }
-- the SR-25 kits beside GoM's PSG-1 kits, packed as those (user, 2026-11-12: "like PSG for SR-25"): mercenary snipers
-- (the gun, 6-12 magazines, 4-8 boxes) and the import rifle spawner (the gun, 3-6 magazines, 3-6 boxes)
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.Zombie_Mercenary_Sniper_Spawner", {
    { items = { "GunsOfTien.SR25" } },
    { items = { "GunsOfTien.762x51Magazine20_SR25" }, minAmountChance = 6, maxAmountChance = 12 },
    { items = { "MarzGuns.762x51_Box" }, minAmountChance = 4, maxAmountChance = 8 },
} }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Import_Rifle_Spawner", {
    { items = { "GunsOfTien.SR25" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.762x51Magazine20_SR25" }, minAmountChance = 3, maxAmountChance = 6 },
    { items = { "MarzGuns.762x51_Box" }, minAmountChance = 3, maxAmountChance = 6 },
} }
-- the AUG A1 kit, as GoM's FNC kit in the import spawner (its other kits there carry 6 and 6 too)
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Import_Rifle_Spawner", {
    { items = { "GunsOfTien.AUG" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.556x45Magazine30_AUG" }, maxAmountChance = 6 },
    { items = { "MarzGuns.223_Box" }, maxAmountChance = 6 },
} }

-- the PKM kit (2026-12-02) beside the RPD's: the gun, up to 3 of its 100-round boxes, up to 6 boxes of 7.62x54mmR
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", {
    { items = { "GunsOfTien.PKM" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.762x54Box100_PKM" }, maxAmountChance = 3 },
    { items = { "MarzGuns.762x54_Box" }, maxAmountChance = 6 },
} }

-- the Galil ARM and SAR kits (2026-12-02), as the AUG A1's: Action Arms imported both as semi-automatics until 1989
for _, gun in ipairs({ "GunsOfTien.GALIL_ARM", "GunsOfTien.GALIL_SAR" }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Import_Rifle_Spawner", {
        { items = { gun }, maxAmountChance = 1 },
        { items = { "GunsOfTien.556x45Magazine35_GALIL" }, maxAmountChance = 6 },
        { items = { "MarzGuns.223_Box" }, maxAmountChance = 6 },
    } }
end

-- the RPK and RPK-74 kits, as GoM's AK-47 and AK-74 kits in its Russian rifle spawner (6 and 6)
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", {
    { items = { "GunsOfTien.RPK" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.762x39Magazine40_RPK" }, maxAmountChance = 6 },
    { items = { "MarzGuns.762x39_Box" }, maxAmountChance = 6 },
} }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", {
    { items = { "GunsOfTien.RPK74" }, maxAmountChance = 1 },
    { items = { "MarzGuns.545x39Magazine45_Bakelite" }, maxAmountChance = 6 },
    { items = { "MarzGuns.545x39_Box" }, maxAmountChance = 6 },
} }
-- the RPD kit beside them (the gun, up to 3 drums, up to 6 boxes: the M249's kit has 2 / 3 belt boxes)
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", {
    { items = { "GunsOfTien.RPD" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.762x39Drum100_RPD" }, maxAmountChance = 3 },
    { items = { "MarzGuns.762x39_Box" }, maxAmountChance = 6 },
} }
-- the SVU kits beside GoM's SVD kits, packed as those: the Russian rifle spawner (the gun, up to 6 magazines, up to 6
-- boxes) and mercenary snipers (the gun, 3-6 magazines, 6-10 boxes)
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Russian_Rifle_Spawner", {
    { items = { "GunsOfTien.SVU" }, maxAmountChance = 1 },
    { items = { "MarzGuns.762x54Magazine10_SVD" }, maxAmountChance = 6 },
    { items = { "MarzGuns.762x54_Box" }, maxAmountChance = 6 },
} }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.Zombie_Mercenary_Sniper_Spawner", {
    { items = { "GunsOfTien.SVU" } },
    { items = { "MarzGuns.762x54Magazine10_SVD" }, minAmountChance = 3, maxAmountChance = 6 },
    { items = { "MarzGuns.762x54_Box" }, minAmountChance = 6, maxAmountChance = 10 },
} }
-- the RPK's 40 and drum loose, beside GoM's 75 box and AK-74 drum in its Russian high-capacity spawner (2 boxes each)
for _, mag in ipairs({ "GunsOfTien.762x39Magazine40_RPK", "GunsOfTien.762x39Drum75_RPK" }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_HighCap_Russian_Magazine_Spawner", {
        { items = { mag }, maxAmountChance = 1 },
        { items = { "MarzGuns.762x39_Box" }, maxAmountChance = 2 },
    } }
end

-- Glock 21 kits, as GoM's Glock 17 kits in the same spawners: { spawner, magazines and boxes }
for _, entry in ipairs({ { "MarzGuns.Zombie_Civilian_Handgun_Spawner", 4 }, { "MarzGuns.Zombie_Police_Handgun_Spawner", 4 },
    { "MarzGuns.World_Import_Pistol_Spawner", 6 } }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { entry[1], {
        { items = { "GunsOfTien.GLOCK21" }, maxAmountChance = 1 },
        { items = { "GunsOfTien.45Magazine13_GLOCK21" }, maxAmountChance = entry[2] },
        { items = { "MarzGuns.45_Box" }, maxAmountChance = entry[2] },
    } }
end

-- Walther PPK kits, as the Glock 21's in GoM's civilian pistol spawners: { spawner, magazines and boxes }
for _, entry in ipairs({ { "MarzGuns.Zombie_Civilian_Handgun_Spawner", 4 }, { "MarzGuns.World_Import_Pistol_Spawner", 6 } }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { entry[1], {
        { items = { "GunsOfTien.PPK" }, maxAmountChance = 1 },
        { items = { "GunsOfTien.22LRMagazine8_PPK" }, maxAmountChance = entry[2] },
        { items = { "GunsOfTien.22LR_Box" }, maxAmountChance = entry[2] },
    } }
end

-- Makarov PM kits (2026-12-02), as the PPK's: East German and Bulgarian Makarovs were sold in US gun shops from 1991,
-- so with GoM's civilian handguns and its imported pistols, with 9x18mm boxes
for _, entry in ipairs({ { "MarzGuns.Zombie_Civilian_Handgun_Spawner", 4 }, { "MarzGuns.World_Import_Pistol_Spawner", 6 } }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { entry[1], {
        { items = { "GunsOfTien.MAKAROV" }, maxAmountChance = 1 },
        { items = { "GunsOfTien.9x18Magazine8_MAKAROV" }, maxAmountChance = entry[2] },
        { items = { "GunsOfTien.9x18_Box" }, maxAmountChance = entry[2] },
    } }
end

-- Tokarev TT-33 kits, as the Glock 21's: beside GoM's wartime guns and its imported pistols
for _, entry in ipairs({ { "MarzGuns.World_Oldies_Spawner", 6 }, { "MarzGuns.World_Import_Pistol_Spawner", 6 } }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { entry[1], {
        { items = { "GunsOfTien.TT33" }, maxAmountChance = 1 },
        { items = { "GunsOfTien.762x25Magazine8_TT33" }, maxAmountChance = entry[2] },
        { items = { "GunsOfTien.762x25_Box" }, maxAmountChance = entry[2] },
    } }
end

-- PPSh-41 kits beside GoM's wartime guns, as its Thompson's there: { spawner, drums, boxes of rounds }; a 35-round
-- box magazine or two comes with the world ones
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_Oldies_Spawner", {
    { items = { "GunsOfTien.PPSH41" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.762x25Drum71_PPSH41" }, maxAmountChance = 3 },
    { items = { "GunsOfTien.762x25Magazine35_PPSH41" }, maxAmountChance = 3 },
    { items = { "GunsOfTien.762x25_Box" }, maxAmountChance = 6 },
} }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.Zombie_Oldies_Spawner", {
    { items = { "GunsOfTien.PPSH41", "GunsOfTien.762x25Drum71_PPSH41" }, maxAmountChance = 4 },
    { items = { "GunsOfTien.762x25_Box" }, maxAmountChance = 4 },
} }

-- M3 kits (2026-12-02): army gun storage (the tank crews' SMG) and beside GoM's Thompson, as GoM's kits there
for _, spawner in ipairs({ "MarzGuns.World_Army_Rifle_Spawner", "MarzGuns.World_Oldies_Spawner" }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { spawner, {
        { items = { "GunsOfTien.M3" }, maxAmountChance = 1 },
        { items = { "GunsOfTien.45Magazine30_M3" }, maxAmountChance = 6 },
        { items = { "MarzGuns.45_Box" }, maxAmountChance = 6 },
    } }
end

-- the P90 kit in the police SMG spawner, as Post-93's P90 TR kit there (up to 3 magazines and 2 boxes)
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.Zombie_Police_SMG_Spawner", {
    { items = { "GunsOfTien.P90" }, maxAmountChance = 1 },
    { items = { "GunsOfTienPost93.57x28Magazine50_P90" }, maxAmountChance = 3 },
    { items = { "GunsOfTienPost93.57x28_Box" }, maxAmountChance = 2 },
} }

-- the SP101 and 10/22 kits (2026-12-22, see the header)
local SP101_357 = { "GunsOfTien.SP101_2", "GunsOfTien.SP101_3" }
local BOXES_357 = { "MarzGuns.357_Box", "MarzGuns.38_Box" }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.Zombie_Civilian_Revolver_Spawner", {
    { items = SP101_357, maxAmountChance = 1 },
    { items = BOXES_357, maxAmountChance = 3 },
} }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.Zombie_Civilian_Revolver_Spawner", {
    { items = { "GunsOfTien.SP101_22" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.22LRSpeedLoader6_SP101" }, maxAmountChance = 2 },
    { items = { "GunsOfTien.22LR_Box" }, maxAmountChance = 3 },
} }
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.Zombie_Police_Revolver_Spawner", {
    { items = SP101_357, maxAmountChance = 1 },
    { items = { "GunsOfTien.38357SpeedLoader5_SP101" }, minAmountChance = 2, maxAmountChance = 4 },
    { items = BOXES_357, maxAmountChance = 3 },
} }
for _, spawner in ipairs({ "MarzGuns.Zombie_Civilian_SemiRifle_Spawner", "MarzGuns.Zombie_Hunter_SemiRifles_Spawner" }) do
    UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { spawner, {
        { items = { "GunsOfTien.R1022", "GunsOfTien.R1022INTL" }, maxAmountChance = 1 },
        { items = { "GunsOfTien.22LRMagazine10_R1022" }, maxAmountChance = 4 },
        { items = { "GunsOfTien.22LR_Box" }, minAmountChance = 2, maxAmountChance = 4 },
    } }
end
UZI_ALTERNATIVES[#UZI_ALTERNATIVES + 1] = { "MarzGuns.World_HighCap_Tactical_Magazine_Spawner", {
    { items = { "GunsOfTien.22LRMagazine25_R1022", "GunsOfTien.22LRMagazine30_R1022" }, maxAmountChance = 1 },
    { items = { "GunsOfTien.22LR_Box" }, maxAmountChance = 2 },
} }

-- GoM's M60 kits get a group of M13 link boxes: { spawner, link boxes } (as many as the kit's belt boxes)
local M60_KITS = {
    { "MarzGuns.Zombie_Army_Rifle_Spawner", 2 },
    { "MarzGuns.World_Army_Heavy_Spawner", 3 },
}

local added = {}
local addedAlternatives = {}
local addedGroups = {}

local function removeAdded()
    for i = #added, 1, -1 do
        local items, item = added[i][1], added[i][2]
        for j = #items, 1, -1 do
            if items[j] == item then
                table.remove(items, j)
                break
            end
        end
    end
    added = {}
    for i = #addedAlternatives, 1, -1 do
        local list, alternative = addedAlternatives[i][1], addedAlternatives[i][2]
        for j = #list, 1, -1 do
            if list[j] == alternative then
                table.remove(list, j)
                break
            end
        end
    end
    addedAlternatives = {}
    for i = #addedGroups, 1, -1 do
        local alternative, group = addedGroups[i][1], addedGroups[i][2]
        for j = #alternative, 1, -1 do
            if alternative[j] == group then
                table.remove(alternative, j)
                break
            end
        end
    end
    addedGroups = {}
end

-- GoM's alternative in a spawner whose first group holds `gun`
local function alternativeWith(list, gun)
    for _, alternative in ipairs(list) do
        local first = type(alternative) == "table" and alternative[1]
        if type(first) == "table" and type(first.items) == "table" then
            for _, item in ipairs(first.items) do
                if item == gun then return alternative end
            end
        end
    end
    return nil
end

local function addLoot()
    removeAdded()
    for _, entry in ipairs(LISTS) do
        local ok, module = pcall(require, entry[1])
        local map = ok and type(module) == "table" and module[entry[2]]
        local list = type(map) == "table" and map[entry[3]]
        local first = type(list) == "table" and (entry[5] and alternativeWith(list, entry[5]) or list[1])
        local group = type(first) == "table" and first[1]
        local items = type(group) == "table" and group.items
        if type(items) == "table" then
            for _, item in ipairs(entry[4]) do
                items[#items + 1] = item
                added[#added + 1] = { items, item }
            end
        else
            print("[GunsOfTien] Guns of Marz's " .. entry[3] .. " not found, our parts will not spawn there")
        end
    end
    local ok, spawnerTable = pcall(require, "MarzWeapons/OnCreate/ItemSpawnerTable")
    local map = ok and type(spawnerTable) == "table" and spawnerTable.ItemSpawnerMap
    for _, entry in ipairs(M249_SPAWNERS) do
        local list = type(map) == "table" and map[entry[1]]
        if type(list) == "table" then
            local alternative = m249Alternative(entry[2])
            list[#list + 1] = alternative
            addedAlternatives[#addedAlternatives + 1] = { list, alternative }
        else
            print("[GunsOfTien] Guns of Marz's " .. entry[1] .. " not found, the M249 will not spawn there")
        end
    end
    for _, entry in ipairs(DEVICE_ALTERNATIVES) do
        local list = type(map) == "table" and map[entry[1]]
        if type(list) == "table" then
            list[#list + 1] = entry[2]
            addedAlternatives[#addedAlternatives + 1] = { list, entry[2] }
        else
            print("[GunsOfTien] Guns of Marz's " .. entry[1] .. " not found, our muzzle devices will not spawn there")
        end
    end
    local vars = SandboxVars and SandboxVars.GunsOfTien
    local extended = vars ~= nil and vars.ExtendLootAreas == true
    for _, entry in ipairs(UZI_ALTERNATIVES) do
        local list = type(map) == "table" and map[entry[1]]
        if (entry[3] == "lore" and extended) or (entry[3] == "extended" and not extended) then
            -- a kit of the other Extend Loot Areas setting
        elseif type(list) == "table" then
            list[#list + 1] = entry[2]
            addedAlternatives[#addedAlternatives + 1] = { list, entry[2] }
        else
            print("[GunsOfTien] Guns of Marz's " .. entry[1] .. " not found, " .. entry[2][1].items[1]
                .. " will not spawn there")
        end
    end
    for _, entry in ipairs(beltLinks() and M60_KITS or {}) do
        local list = type(map) == "table" and map[entry[1]]
        local alternative = type(list) == "table" and alternativeWith(list, "MarzGuns.M60")
        if alternative then
            local group = { items = { "GunsOfTien.LinkBox_M13" }, maxAmountChance = entry[2] }
            alternative[#alternative + 1] = group
            addedGroups[#addedGroups + 1] = { alternative, group }
        else
            print("[GunsOfTien] Guns of Marz's M60 kit not found in " .. entry[1] .. ", no M13 links there")
        end
    end
end

Events.OnInitGlobalModData.Add(addLoot)

-------------------------------------------------
-- Loose 200-round boxes in army ammunition storage, as GoM's M60 box
-------------------------------------------------
local function lootMultiplier()
    local vars = SandboxVars and SandboxVars.MarzGuns
    local value = vars and tonumber(vars.LootMultiplier)
    if not value then return 1 end
    return math.max(0, value)
end

local function addBoxes()
    local multiplier = lootMultiplier()
    if multiplier <= 0 then return end
    local items = { "GunsOfTien.556x45Box200_M249" }
    if beltLinks() then
        items[#items + 1] = "GunsOfTien.LinkBox_M27"
        items[#items + 1] = "GunsOfTien.LinkBox_M13"
    end
    for _, item in ipairs(items) do
        if ScriptManager.instance:getItem(item) then
            for name, weight in pairs({ ArmyStorageAmmunition = 3, ArmySurplusAmmoBoxes = 2 }) do
                local list = ProceduralDistributions.list[name]
                if type(list) == "table" and type(list.items) == "table" then
                    list.items[#list.items + 1] = item
                    list.items[#list.items + 1] = weight * multiplier
                end
            end
        end
    end
end

Events.OnPostDistributionMerge.Add(addBoxes)

-------------------------------------------------
-- GoM's high-capacity magazine spawners: list weights x 1 / GoM's share x High-Capacity Magazine Loot (%) (see the
-- header)
-------------------------------------------------
-- [mod] = { [spawner] = { alternatives = added alternatives, items = items added to the first alternative's list } }
-- (Post-93's Loot.lua sets its own; set, not added up, so a file loaded twice counts once)
GunsOfTien_HighCapAdded = GunsOfTien_HighCapAdded or {}
do
    local counts = {}
    local function count(spawner, field, n)
        if not string.find(spawner, "HighCap", 1, true) then return end
        counts[spawner] = counts[spawner] or { alternatives = 0, items = 0 }
        counts[spawner][field] = counts[spawner][field] + n
    end
    for _, entry in ipairs(LISTS) do count(entry[3], "items", #entry[4]) end
    for _, entry in ipairs(UZI_ALTERNATIVES) do count(entry[1], "alternatives", 1) end
    GunsOfTien_HighCapAdded.GunsOfTien = counts
end

local raisedWeights = {}        -- { items, index, weight before }: the lists outlive a world when Lua is not reloaded

local function highCapPercent()
    local vars = SandboxVars and SandboxVars.GunsOfTien
    local value = vars and tonumber(vars.HighCapMagLootPercent)
    if not value then return 1 end
    return math.max(0, math.min(200, value)) / 100
end

local function raiseHighCapWeights()
    for _, entry in ipairs(raisedWeights) do
        if type(entry[1][entry[2]]) == "number" then entry[1][entry[2]] = entry[3] end
    end
    raisedWeights = {}
    local ok, spawnerTable = pcall(require, "MarzWeapons/OnCreate/ItemSpawnerTable")
    local map = ok and type(spawnerTable) == "table" and spawnerTable.ItemSpawnerMap
    if type(map) ~= "table" then return end
    local totals = {}
    for _, counts in pairs(GunsOfTien_HighCapAdded) do
        for spawner, added in pairs(counts) do
            totals[spawner] = totals[spawner] or { alternatives = 0, items = 0 }
            totals[spawner].alternatives = totals[spawner].alternatives + added.alternatives
            totals[spawner].items = totals[spawner].items + added.items
        end
    end
    local factors = {}
    for spawner, total in pairs(totals) do
        -- GoM's alternatives are the ones with a MarzGuns item in their list (ours may still be there from the last
        -- world); the share of a roll that gives one of GoM's magazines = sum of its items' share of each / all
        local own, share = 0, 0
        for _, alternative in ipairs(type(map[spawner]) == "table" and map[spawner] or {}) do
            local first = type(alternative) == "table" and alternative[1]
            local gom = 0
            for _, item in ipairs(type(first) == "table" and type(first.items) == "table" and first.items or {}) do
                if string.find(item, "MarzGuns.", 1, true) == 1 then gom = gom + 1 end
            end
            if gom > 0 then
                own = own + 1
                share = share + gom / (gom + (own == 1 and total.items or 0))
            end
        end
        if share > 0 then factors[spawner] = (own + total.alternatives) / share end
    end
    local percent = highCapPercent()
    local seen = {}                 -- several bag lists share one items array
    for _, distribution in ipairs({ ProceduralDistributions.list, VehicleDistributions, BagsAndContainers }) do
        for _, list in pairs(distribution or {}) do
            local items = type(list) == "table" and list.items
            if type(items) == "table" and not seen[items] then
                seen[items] = true
                for i = 1, #items - 1, 2 do
                    local name = items[i]
                    local factor = type(name) == "string" and string.find(name, "HighCap", 1, true) and map[name]
                        and (factors[name] or 1) * percent
                    if factor and factor ~= 1 and type(items[i + 1]) == "number" then
                        raisedWeights[#raisedWeights + 1] = { items, i + 1, items[i + 1] }
                        items[i + 1] = items[i + 1] * factor
                    end
                end
            end
        end
    end
end

Events.OnPostDistributionMerge.Add(raiseHighCapWeights)

-------------------------------------------------
-- The 5.7x28mm SS190 box and carton beside vanilla's 9mm ones, only in police, SWAT and gun store lists (moved from
-- Post-93's Loot.lua with the round, 2026-11-03), and the .22 LR box and carton beside them in every list, civilian
-- homes too (the fourth field; moved from Post-93's Loot.lua with the PPK, 2026-11-19): every loot table, as GoM's
-- Distribution.Insert does.
-- The 7.62x25mm Tokarev and 9x18mm Makarov boxes and cartons (user, 2026-11-26: "Don't forget the standard rounds
-- ammo boxes. they should also be lootable"; only the plain rounds, the special loads stay Ammo Maker's), by Extend
-- Loot Areas (the fifth field: "lore" = only with the option off, "extended" = only with it on):
-- - off: surplus and imported ammunition a gun store sold (Chinese 7.62x25 and 9x18 came in with the Tokarev and
--   Makarov pistols), so beside the 9mm boxes in gun store lists only ("gunstore" in the fourth field);
-- - on: beside the 9mm boxes in every list, homes too.
--------------------------------------------------
local WORLD = {
    { "GunsOfTienPost93.57x28_Box", "Base.Bullets9mmBox", 0.05 },
    { "GunsOfTienPost93.57x28_Carton", "Base.Bullets9mmCarton", 0.05 },
    { "GunsOfTien.22LR_Box", "Base.Bullets9mmBox", 0.1, true },
    { "GunsOfTien.22LR_Carton", "Base.Bullets9mmCarton", 0.05, true },
}
for _, calibre in ipairs({ "762x25", "9x18" }) do
    for _, pack in ipairs({ "Box", "Carton" }) do
        local item, base = "GunsOfTien." .. calibre .. "_" .. pack, "Base.Bullets9mm" .. pack
        WORLD[#WORLD + 1] = { item, base, 0.05, "gunstore", "lore" }
        WORLD[#WORLD + 1] = { item, base, 0.05, true, "extended" }
    end
end

local function isWantedList(name)
    local lower = string.lower(name)
    return string.find(lower, "police", 1, true) ~= nil
        or string.find(lower, "swat", 1, true) ~= nil
        or string.find(lower, "gunstore", 1, true) ~= nil
end

local function isGunStoreList(name)
    return string.find(string.lower(name), "gunstore", 1, true) ~= nil
end

local function addWorldAmmo()
    local multiplier = lootMultiplier()
    if multiplier <= 0 then return end
    local vars = SandboxVars and SandboxVars.GunsOfTien
    local extended = vars ~= nil and vars.ExtendLootAreas == true
    local tables = { ProceduralDistributions.list, VehicleDistributions, BagsAndContainers, SuburbsDistributions }
    for _, entry in ipairs(WORLD) do
        local newItem, baseItem, share, everywhere = entry[1], entry[2], entry[3] * multiplier, entry[4]
        local script = ScriptManager.instance:getItem(baseItem)
        local wanted = isWantedList
        if everywhere == "gunstore" then
            wanted, everywhere = isGunStoreList, false
        end
        if (entry[5] == "lore" and extended) or (entry[5] == "extended" and not extended) then
            script = nil              -- an entry of the other Extend Loot Areas setting
        end
        if script and ScriptManager.instance:getItem(newItem) then
            local name, fullName = script:getName(), script:getFullName()
            for _, lootTable in ipairs(tables) do
                for listName, data in pairs(lootTable or {}) do
                    local items = type(listName) == "string" and type(data) == "table" and data.items
                    if type(items) == "table" and (everywhere or wanted(listName)) then
                        local weights = {}
                        for i = 1, #items - 1, 2 do
                            if (items[i] == name or items[i] == fullName) and type(items[i + 1]) == "number" then
                                weights[#weights + 1] = items[i + 1]
                            end
                        end
                        for _, weight in ipairs(weights) do
                            items[#items + 1] = newItem
                            items[#items + 1] = weight * share
                        end
                    end
                end
            end
        end
    end
end

Events.OnPostDistributionMerge.Add(addWorldAmmo)
