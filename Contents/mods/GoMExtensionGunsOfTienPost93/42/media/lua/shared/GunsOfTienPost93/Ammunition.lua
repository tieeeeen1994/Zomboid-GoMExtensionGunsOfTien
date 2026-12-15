--[[
    Guns of Tien - Post-93 -- 4.6x30mm and 5.7x28mm in Gunworks' ammo families, and their stat profiles; the UMPs'
    magazines in Guns of Marz's .45 ACP and 9x19mm families, the SCAR-H's and the MDRx .308's in its 7.62x51mm family
    (the MDRx .223 takes GoM's STANAGs, already in its 5.56x45mm family).

    Two new families. As with Guns of Marz's magazine-fed guns, the magazines are in the family, not the guns.
    The standard rounds (DM11, SS190) are the guns' own script rounds, which Gunworks never gives an ammo profile
    (Ammo.AmmoProfileSetter returns early when the round's enum equals the gun's AmmoType), so their piercing is in
    the gun scripts (PiercingBullets, MaxHitcount 2). The other loads are profiles applied on top of that.
    How the families and profiles work: the main mod's shared/GunsOfTien/Ammunition.lua and CLAUDE.md.
--]]

local Ammo = require("WeaponSystems/Utils/Ammo")
local SF = require("WeaponSystems/Utils/StatsFactory")
pcall(require, "MarzWeapons/Registries/Ammunition")

local T = GunsOfTienPost93_AmmoTypes
local M = "GunsOfTienPost93."

Ammo.RegisterMultipleItemsWithFamilies({
    ["4.6x30mm"] = {
        M .. "46x30Magazine20_MP7",
        M .. "46x30Magazine30_MP7",
        M .. "46x30Magazine40_MP7",
        M .. "46x30Magazine20_UCP",
        M .. "46x30Magazine40_UCP",
    },
    -- the P90's magazine is in the family from the main mod (shared/GunsOfTien/Ammunition.lua)
    ["5.7x28mm"] = {
        M .. "57x28Magazine20_FIVESEVEN",
        M .. "57x28Magazine30_FIVESEVEN",
    },
    -- the UMPs' magazines join Guns of Marz's own families (its rounds and the main mod's special loads)
    [".45 ACP"] = {
        M .. "45Magazine25_UMP",
        M .. "45Magazine20_UMP",
        M .. "45Magazine10_UMP",
    },
    ["9x19mm"] = {
        M .. "9x19Magazine30_UMP",
    },
    -- the SCAR-H's and the MDRx .308's magazines, so they take GoM's .308 and the main mod's .308 Soft Point as well
    -- as its 7.62x51
    ["7.62x51mm"] = {
        M .. "762x51Magazine20_SCARH",
        M .. "762x51Magazine10_SCARH",
        M .. "762x51Magazine50_SCARH",
        M .. "762x51Magazine10_PMAG",
        M .. "762x51Magazine20_PMAG",
        M .. "762x51Magazine25_PMAG",
        M .. "762x51Magazine50_PMAG",
    },
})

Ammo.RegisterMultipleAmmoFamilies({
    ["4.6x30mm"] = {
        { type = M .. "46x30_Bullet", enum = T.BULLET_46x30, profile = "GunsOfTienPost93_46x30DM11" },
        { type = M .. "46x30_Bullet_Subsonic", enum = T.BULLET_46x30_Subsonic, profile = "GunsOfTienPost93_46x30Subsonic" },
        -- here, not in an entry of its own further down: a second "4.6x30mm" key replaced this one, so from
        -- 3.25.0 to 3.27.0 the DM11 and the subsonic were in no family (the main mod's Ammunition.lua has the story)
        { type = M .. "46x30_Bullet_DM21", enum = T.BULLET_46x30_DM21, profile = "GunsOfTienPost93_46x30DM21" },
    },
    -- SS190 and its profile are the main mod's (moved 2026-11-03 for its P90); these two are added to its family
    ["5.7x28mm"] = {
        { type = M .. "57x28_Bullet_SB193", enum = T.BULLET_57x28_SB193, profile = "GunsOfTienPost93_57x28SB193" },
        { type = M .. "57x28_Bullet_SS197SR", enum = T.BULLET_57x28_SS197SR, profile = "GunsOfTienPost93_57x28SS197SR" },
    },
    -- the main mod's Tokarev family (its plain round, Steel Core and Subsonic); no hollow point dated before 1993
    ["7.62x25mm"] = {
        { type = M .. "762x25_Bullet_HollowPoint", enum = T.BULLET_762x25_HollowPoint, profile = "GunsOfTienPost93_762x25HollowPoint" },
    },
    -- Special rounds audit (2026-11-25, TODO.md): later or undated loads, into the main mod's and GoM's families
    ["9x18mm"] = {
        { type = M .. "9x18_Bullet_PMM", enum = T.BULLET_9x18_PMM, profile = "GunsOfTienPost93_9x18PMM" },
        { type = M .. "9x18_Bullet_RG028", enum = T.BULLET_9x18_RG028, profile = "GunsOfTienPost93_PistolAP" },
    },
    ["7.62x54mm"] = {
        { type = M .. "762x54_Bullet_SP", enum = T.BULLET_762x54_SP, profile = "GunsOfTien_RifleSoftPoint" },
        { type = M .. "762x54_Bullet_7N13", enum = T.BULLET_762x54_7N13, profile = "GunsOfTienPost93_762x54_7N13" },
    },
    ["5.45x39mm"] = {
        { type = M .. "545x39_Bullet_7N22", enum = T.BULLET_545x39_7N22, profile = "GunsOfTienPost93_545x39_7N22" },
    },
    ["9x19mm"] = {
        { type = M .. "9x19_Bullet_7N21", enum = T.BULLET_9x19_7N21, profile = "GunsOfTienPost93_9x19_7N21" },
    },
    ["7.62x39mm"] = {
        { type = M .. "762x39_Bullet_HollowPoint", enum = T.BULLET_762x39_HollowPoint, profile = "GunsOfTienPost93_762x39HollowPoint" },
    },
    [".30-30 Winchester"] = {
        { type = M .. "3030_Bullet_FTX", enum = T.BULLET_3030_FTX, profile = "GunsOfTienPost93_3030FTX" },
    },
    [".50 AE"] = {
        { type = M .. "50_Bullet_HollowPoint", enum = T.BULLET_50_HollowPoint, profile = "GunsOfTien_HandgunHollowPoint" },
    },
    ["9x39mm"] = {
        { type = M .. "9x39_Bullet_PAB9", enum = T.BULLET_9x39_PAB9, profile = "GunsOfTienPost93_9x39PAB9" },
    },
    ["12Gauge"] = {
        { type = M .. "12Gauge_Shell_DragonsBreath", enum = T.SHELL_12G_DragonsBreath, profile = "GunsOfTienPost93_12GaugeDragonsBreath" },
    },
    -- 12.7x55mm, the ASh-12.7's (2026-12-05): the PS-12 heavy subsonic first (the reload default), then its loads;
    -- the magazines join where the gun is defined
    ["12.7x55mm"] = {
        { type = M .. "127x55_Bullet", enum = T.BULLET_127x55, profile = "GunsOfTienPost93_127x55PS12" },
        { type = M .. "127x55_Bullet_PS12A", enum = T.BULLET_127x55_PS12A, profile = "GunsOfTienPost93_127x55PS12A" },
        { type = M .. "127x55_Bullet_PS12B", enum = T.BULLET_127x55_PS12B, profile = "GunsOfTienPost93_127x55PS12B" },
        { type = M .. "127x55_Bullet_PD12", enum = T.BULLET_127x55_PD12, profile = "GunsOfTienPost93_127x55PD12" },
    },
    -- 6.8x51mm, the M7's, M8's and M250s' (2026-12-14): the brass-cased FMJ first (the reload default), then its
    -- loads; the magazines and belt pouches join where the guns are defined
    ["6.8x51mm"] = {
        { type = M .. "68x51_Bullet", enum = T.BULLET_68x51, profile = "GunsOfTienPost93_68x51FMJ" },
        { type = M .. "68x51_Bullet_Hybrid", enum = T.BULLET_68x51_Hybrid, profile = "GunsOfTienPost93_68x51Hybrid" },
        { type = M .. "68x51_Bullet_AP", enum = T.BULLET_68x51_AP, profile = "GunsOfTien_RifleAP" },
        { type = M .. "68x51_Bullet_Hunting", enum = T.BULLET_68x51_Hunting, profile = "GunsOfTien_RifleSoftPoint" },
    },
    -- 12.7x55mm STs-130, the VKS's (2026-12-15): 97 mm long, so a family of its own beside the ASh-12's short
    -- PS-12 family (same case); the standard round first (the reload default), then its loads; the magazine joins
    -- where the gun is defined
    ["12.7x55mm STs-130"] = {
        { type = M .. "127x55STs_Bullet", enum = T.BULLET_127x55STs, profile = "GunsOfTienPost93_127x55STs130" },
        { type = M .. "127x55STs_Bullet_PT", enum = T.BULLET_127x55STs_PT, profile = "GunsOfTienPost93_127x55STs130PT" },
        { type = M .. "127x55STs_Bullet_PT2", enum = T.BULLET_127x55STs_PT2, profile = "GunsOfTienPost93_127x55STs130PT2" },
        { type = M .. "127x55STs_Bullet_VPS", enum = T.BULLET_127x55STs_VPS, profile = "GunsOfTienPost93_127x55STs130VPS" },
    },
})

local function pierce(targets)
    return SF.Set("PiercingBullets", targets > 1), SF.Set("MaxHitCount", targets)
end

-- Kept explicit so switching back from another load always restores the standard round's piercing, even on a gun
-- whose script were changed.
local function standard()
    local a, b = pierce(2)
    return { a, b }
end

-- Sound x0.7 as the main mod's 147gr 9mm (user, 2026-10-24; it was GoM's 5.56 subsonic x0.5, which made a suppressed
-- MP7 quieter than the MP5SD); damage 4.6x30 x0.6, SB193 x0.7.
local function subsonic(damage)
    local a, b = pierce(1)
    return {
        SF.Multiply("MaxDamage", damage), SF.Multiply("MinDamage", damage),
        SF.Multiply("SoundRadius", 0.7), SF.Multiply("SoundVolume", 0.7),
        a, b,
    }
end

-- Balanced on Guns of Marz's 5.56 numbers like the main mod's (its shared/GunsOfTien/Ammunition.lua, 2026-11-25):
-- best penetrator x0.85 / 5 targets, hollow points x1.2 with wear x0.85, overpressure x1.5 with 2 targets; the
-- 4.6x30 / 5.7x28 subsonics keep their own (user, 2026-10-24, sound x0.7). Comments below give the reasons only.
Ammo.RegisterMultipleAmmoStats({
    ["GunsOfTienPost93_46x30DM11"] = standard(),
    ["GunsOfTienPost93_46x30Subsonic"] = subsonic(0.6),
    ["GunsOfTienPost93_57x28SB193"] = subsonic(0.7),
    ["GunsOfTienPost93_57x28SS197SR"] = (function()
        local a, b = pierce(1)
        return {
            SF.Multiply("MaxDamage", 1.2), SF.Multiply("MinDamage", 1.2),
            SF.Multiply("CritDmgMultiplier", 1.15),
            SF.Multiply("CriticalChance", 1.05),
            SF.Multiply("ConditionLowerChanceOneIn", 0.85),
            a, b,
        }
    end)(),
    -- the main mod's 9x19 / .45 hollow points' numbers, and no piercing (the Tokarev's plain round is famous for it)
    -- Special rounds audit (2026-11-25). DM21: the soft lead-cored ball beside the DM11's steel penetrator, so it
    -- hits harder and stops in the first target
    ["GunsOfTienPost93_46x30DM21"] = (function()
        local a, b = pierce(1)
        return { SF.Multiply("MaxDamage", 1.1), SF.Multiply("MinDamage", 1.1), SF.Multiply("CritDmgMultiplier", 1.1), a, b }
    end)(),
    -- PMM (early 1990s): the hot Makarov load, as the 9x19 +P+
    ["GunsOfTienPost93_9x18PMM"] = (function()
        local a, b = pierce(2)
        return {
            SF.Multiply("MaxDamage", 1.5), SF.Multiply("MinDamage", 1.5),
            SF.Multiply("CritDmgMultiplier", 1.5),
            SF.Multiply("CriticalChance", 1.05),
            SF.Multiply("ConditionLowerChanceOneIn", 0.5),
            a, b,
        }
    end)(),
    -- pistol armour piercing (RG028): the main mod's Tokarev steel core
    ["GunsOfTienPost93_PistolAP"] = (function()
        local a, b = pierce(5)
        return {
            SF.Multiply("MaxDamage", 0.85), SF.Multiply("MinDamage", 0.85),
            SF.Multiply("CritDmgMultiplier", 0.95),
            SF.Multiply("CriticalChance", 0.9),
            a, b,
        }
    end)(),
    -- 7N21: a hot 9x19 with a steel penetrator: the pistol AP's piercing and damage, the +P+'s wear
    ["GunsOfTienPost93_9x19_7N21"] = (function()
        local a, b = pierce(5)
        return {
            SF.Multiply("MaxDamage", 0.85), SF.Multiply("MinDamage", 0.85),
            SF.Multiply("CritDmgMultiplier", 0.95),
            SF.Multiply("CriticalChance", 0.9),
            a, b,
        }
    end)(),
    -- 7N13 (1990s): the better penetrator than the B-32 (1932; x0.9, 3 targets), so a target more and lighter
    ["GunsOfTienPost93_762x54_7N13"] = (function()
        local a, b = pierce(5)
        return {
            SF.Multiply("MaxDamage", 0.85), SF.Multiply("MinDamage", 0.85),
            SF.Multiply("CritDmgMultiplier", 0.95),
            SF.Multiply("CriticalChance", 0.9),
            a, b,
        }
    end)(),
    -- 7N22 (1998): the AP 5.45, two targets more than the plain 7N6's 3 and one more than the 7N10
    ["GunsOfTienPost93_545x39_7N22"] = (function()
        local a, b = pierce(5)
        return {
            SF.Multiply("MaxDamage", 0.85), SF.Multiply("MinDamage", 0.85),
            SF.Multiply("CritDmgMultiplier", 0.95),
            SF.Multiply("CriticalChance", 0.9),
            a, b,
        }
    end)(),
    -- 7.62x39 hollow point: opens wider than the main mod's soft point, which reaches a little further in
    ["GunsOfTienPost93_762x39HollowPoint"] = (function()
        local a, b = pierce(1)
        return {
            SF.Multiply("MaxDamage", 1.2), SF.Multiply("MinDamage", 1.2),
            SF.Multiply("CritDmgMultiplier", 1.15),
            SF.Multiply("CriticalChance", 1.05),
            SF.Multiply("ConditionLowerChanceOneIn", 0.85),
            a, b,
        }
    end)(),
    -- .30-30 FTX (2005): a pointed polymer tip safe in a tube magazine, so it flies flatter and further and opens
    -- on impact
    ["GunsOfTienPost93_3030FTX"] = (function()
        local a, b = pierce(1)
        return {
            SF.Multiply("MaxDamage", 1.2), SF.Multiply("MinDamage", 1.2),
            SF.Multiply("CritDmgMultiplier", 1.15),
            SF.Multiply("CriticalChance", 1.05),
            SF.Multiply("ConditionLowerChanceOneIn", 0.85),
            SF.Multiply("MaxRange", 1.15),
            a, b,
        }
    end)(),
    -- Dragon's breath (2026-12-07, made to match reality): burning magnesium shards, too light to hurt much (at x0.15
    -- nine pellets did ~2.5, a normal zombie's whole health, so the impact killed before the fire), a jet reaching
    -- ~30 m (x0.75 = 15 tiles), corrosive residue (wears the gun faster); the fire, hotter up close, is the main
    -- mod's Incendiary.lua
    ["GunsOfTienPost93_12GaugeDragonsBreath"] = {
        SF.Multiply("MaxDamage", 0.01), SF.Multiply("MinDamage", 0.01),
        SF.Multiply("CriticalChance", 0.3),
        SF.Multiply("CritDmgMultiplier", 0.5),
        SF.Multiply("MaxRange", 0.75),
        SF.Multiply("ConditionLowerChanceOneIn", 0.7),
        function(weapon)
            weapon:setProjectileSpread(math.max(0.3, weapon:getProjectileSpread() * 2.5))
        end,
    },
    -- Within a calibre, the better the penetrator, the more targets and the less damage (user, 2026-11-25:
    -- "whatever has a higher pierce tech will get more pierces but lower damage of the family").
    -- PAB-9 (1995): the cheaper armour piercing 9x39, a worse penetrator than the SP-6 (x0.9, 3 targets), so
    -- between it and the plain SP-5
    ["GunsOfTienPost93_9x39PAB9"] = (function()
        local a, b = pierce(3)
        return {
            SF.Multiply("MaxDamage", 0.9), SF.Multiply("MinDamage", 0.9),
            a, b,
        }
    end)(),
    -- 12.7x55mm (2026-12-05). The gun's script carries the plain PS-12 (33 g heavy subsonic lead bullet: quiet,
    -- short reach, two targets); the loads below are Modern Firearms' / Wikipedia's descriptions in GoM's terms.
    ["GunsOfTienPost93_127x55PS12"] = standard(),
    -- PS-12A: a 7 g aluminium-cored bullet in a sabot, supersonic: flatter and further, but the crack of a
    -- supersonic round (GoM's subsonic 5.56 is x0.5 of its plain; this goes the other way, x1.5) and a light hit
    -- that stops in the first target
    ["GunsOfTienPost93_127x55PS12A"] = (function()
        local a, b = pierce(1)
        return {
            SF.Multiply("MaxDamage", 0.7), SF.Multiply("MinDamage", 0.7),
            SF.Multiply("MaxRange", 1.4),
            SF.Multiply("SoundRadius", 1.5), SF.Multiply("SoundVolume", 1.5),
            a, b,
        }
    end)(),
    -- PS-12B: an 18 g bullet with a steel penetrator: the calibre's best penetrator, so the AP numbers above
    ["GunsOfTienPost93_127x55PS12B"] = (function()
        local a, b = pierce(5)
        return {
            SF.Multiply("MaxDamage", 0.85), SF.Multiply("MinDamage", 0.85),
            SF.Multiply("CritDmgMultiplier", 0.95),
            SF.Multiply("CriticalChance", 0.9),
            a, b,
        }
    end)(),
    -- PD-12: two 17 g bullets in line, each about half the plain one: two projectiles a shot, each x0.6, opening a
    -- little (GoM's tightest shotgun spread is 0.6) and stopping in their first target
    ["GunsOfTienPost93_127x55PD12"] = (function()
        local a, b = pierce(1)
        return {
            SF.Set("ProjectileCount", 2),
            SF.Multiply("MaxDamage", 0.6), SF.Multiply("MinDamage", 0.6),
            function(weapon)
                weapon:setProjectileSpread(math.max(weapon:getProjectileSpread(), 0.15))
            end,
            a, b,
        }
    end)(),
    -- 6.8x51mm (2026-12-14). The guns' scripts carry the plain round, SIG's brass-cased 135 gr FMJ (2,750 ft/s):
    -- two targets as the plain 7.62x51 under Realistic Piercing. The armour piercing load is the main mod's
    -- GunsOfTien_RifleAP (the M61's: x0.85, 5 targets) and the 150 gr bonded hunting load its
    -- GunsOfTien_RifleSoftPoint (the .308 soft point's: x1.2, stops in its first target).
    ["GunsOfTienPost93_68x51FMJ"] = standard(),
    -- 12.7x55mm STs-130 (2026-12-15). The VKS's script carries the standard round (a heavy subsonic sniper bullet, two
    -- targets as the PS-12); the loads in GoM's terms after ru.wikipedia's and Wikipedia's descriptions.
    ["GunsOfTienPost93_127x55STs130"] = standard(),
    -- PT: the sniper load, about 1 MOA: hits more often and crits a little more (a guess of the size: x1.15 / x1.1)
    ["GunsOfTienPost93_127x55STs130PT"] = (function()
        local a, b = pierce(2)
        return {
            SF.Multiply("HitChance", 1.15),
            SF.Multiply("CriticalChance", 1.1),
            a, b,
        }
    end)(),
    -- PT2: a solid bronze sniper bullet: nearly the PT's accuracy and a better penetrator than the lead core, so a
    -- target more and a little less damage (the calibre rule below)
    ["GunsOfTienPost93_127x55STs130PT2"] = (function()
        local a, b = pierce(3)
        return {
            SF.Multiply("HitChance", 1.1),
            SF.Multiply("MaxDamage", 0.95), SF.Multiply("MinDamage", 0.95),
            a, b,
        }
    end)(),
    -- VPS: the 76 g higher-penetration bullet (16 mm of steel at 200 m): the calibre's best penetrator, so the AP
    -- numbers (the PS-12B's)
    ["GunsOfTienPost93_127x55STs130VPS"] = (function()
        local a, b = pierce(5)
        return {
            SF.Multiply("MaxDamage", 0.85), SF.Multiply("MinDamage", 0.85),
            SF.Multiply("CritDmgMultiplier", 0.95),
            SF.Multiply("CriticalChance", 0.9),
            a, b,
        }
    end)(),
    -- Hybrid: the steel-based case holds 80,000 psi, a 113 gr bullet at 3,200 ft/s against the FMJ's 2,750: the
    -- main mod's +P numbers (half way to GoM's overpressure: x1.25, wear x0.75), with the flatter flight's reach
    -- (the .30-30 FTX's x1.15) and a louder shot (x1.15, a guess)
    ["GunsOfTienPost93_68x51Hybrid"] = (function()
        local a, b = pierce(2)
        return {
            SF.Multiply("MaxDamage", 1.25), SF.Multiply("MinDamage", 1.25),
            SF.Multiply("CritDmgMultiplier", 1.25),
            SF.Multiply("CriticalChance", 1.05),
            SF.Multiply("ConditionLowerChanceOneIn", 0.75),
            SF.Multiply("MaxRange", 1.15),
            SF.Multiply("SoundRadius", 1.15), SF.Multiply("SoundVolume", 1.15),
            a, b,
        }
    end)(),
    ["GunsOfTienPost93_762x25HollowPoint"] = (function()
        local a, b = pierce(1)
        return {
            SF.Multiply("MaxDamage", 1.2), SF.Multiply("MinDamage", 1.2),
            SF.Multiply("CritDmgMultiplier", 1.15),
            SF.Multiply("CriticalChance", 1.05),
            SF.Multiply("ConditionLowerChanceOneIn", 0.85),
            a, b,
        }
    end)(),
})
