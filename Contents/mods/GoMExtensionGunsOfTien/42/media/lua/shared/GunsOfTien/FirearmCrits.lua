--[[
    Guns of Tien -- firearm critical hits per target (user, 2026-11-11; sandbox FirearmCritRule / FirearmCritLead).

    What changed in Build 42.22 (42.21 and 42.22.2 Java compared, CombatManager / IsoPlayer):
    - 42.21 rolled a gun's crit once per target: `CombatManager.processHit` (~2927) ran
      `setCriticalHit(Rand.Next(100) < calculateCritChance(target))` for every bullet or pellet that hit (hit reaction
      SHOT), before that target's damage. 42.22 removed that line (and the one in `IsoPlayer.hitConsequences`), so
      only the roll in `pressedAttack` (`CombatManager.isCriticalHit` ~3185, one per trigger pull, for the closest
      target) is left: a shot hitting several targets (shotgun pellets, piercing rounds) crits on all of them or none.
    - What the flag does to each target, in `attackCollisionCheck`'s per-target order (~1050-1240):
      1. `getHitDamage` → `processHit` → `resolveHitReaction` (~2911): with the flag set, a head hit reaction (and so
         `applyRangeHitLocationDamage`'s head x3) for a target that is not the ballistics camera target (the one under
         the reticle takes the body part it was aimed at instead);
      2. `target:Hit` → Lua `OnWeaponHitCharacter(wielder, target, weapon, damage)` → `processHitDamage` (crit x
         max(2, CritDmgMultiplier), IsoGameCharacter ~6037) → zombie `hitConsequences` (knocked down on a crit, ~4206).
      No Lua event fires between one target's step 2 and the next target's step 1, so a per-target roll can only be
      made in step 2: it decides that target's crit damage and knockdown, and the next target's head reaction follows
      it. The first target of a shot keeps the trigger-pull roll, so a shot hitting one target is unchanged.
    - Who rolls (42.22 "damage calculated on the server"): a hit on a zombie is rolled by the shooter's client and the
      server takes its damage as sent (`Hit.process`, remote damage 0..200); hits on players and animals are rolled
      by the server, whose `PlayerHitPacket.processServer` sets one crit for the batch (the client's for a zombie as
      closest target, else its own `isCriticalHit` roll) and then fires `OnWeaponSwingHitPoint` for aimed firearms.
      So this file runs on both: a client for its local players' zombie hits, the server for player and animal
      targets, single player for everything.

    What changed again in Build 42.23 (traced in 42.23.0-RC4, 2026-12-14): `processHit` (~2928) rolls per target
    again, `setCriticalHit(Rand.Next(100) < calculateCritChance(target))` for a SHOT hit reaction when the wielder
    `isLocal()` (a client's own player, single player), before `resolveHitReaction`, the first target included, and
    without the NoCriticals test `isCriticalHit` makes. So a client's zombie hits and every single player hit roll
    per target as in 42.21; the server still sets one crit for a batch (it never calls `processHit`: `Hit.process`
    ~158 only off the server), so MP hits on players and animals stay per shot.

    Rules (FirearmCritRule; values keep their meaning, labels and default moved 2026-12-14 so that the default is the
    42.23 rule, user: "the new defaults would be the same default as B42.23 behaviour"): 1 "Old" = one roll per
    shot (42.22's rule), 2 "Default" = one roll per target at `calculateCritChance(target)` (42.21's and 42.23's), 3
    "Enhanced" = per target but led by the trigger-pull roll: with lead k (FirearmCritLead / 100) and the target's
    chance p, a crit pull gives p + (1 - p) k, no crit p (1 - k). The average stays p for any k; k = 0 is rule 2,
    k = 1 is rule 1. Weapons tagged NoCriticals never crit (as `isCriticalHit`).
    The same result on both builds:
    - Where the build itself rolls per target (42.23's `processHit`: not on a server), rules 1 and 3 and NoCriticals
      weapons make its roll give the trigger pull's answer: the gun's crit chance is +/- 10000 from this shot's
      `OnWeaponSwingHitPoint` to the next tick (`calculateCritChance` adds the weapon's `getCriticalChance` and
      clamps nothing), so every target's head reaction follows the pull, as 42.22's did for the first target. Rule 2
      leaves that roll alone there. The weapon's own value is put back unconditionally on the next tick: Tien's
      Skill Mastery (client file, its handler runs after this shared one) adds its Firearms.Crit on top and puts
      back only a value still its own, so the two never leave a change behind.
    - Rule 3's per-target roll in step 2 (and rule 2's where the build rolls per shot: 42.22, a 42.23 server) works
      as described above; the first target takes the pull back from 42.23's reroll.
    Read live: both options are read at every hit.
--]]

GunsOfTien_FirearmCrits = GunsOfTien_FirearmCrits or {}
local Crits = GunsOfTien_FirearmCrits

Crits.RULE_PER_SHOT = 1
Crits.RULE_PER_TARGET = 2
Crits.RULE_LED = 3

local function vars()
    return SandboxVars and SandboxVars.GunsOfTien
end

--- The rule chosen in the sandbox (2, the default, when unknown).
function Crits.rule()
    local v = vars()
    local rule = v and tonumber(v.FirearmCritRule)
    if rule == Crits.RULE_PER_SHOT or rule == Crits.RULE_LED then return rule end
    return Crits.RULE_PER_TARGET
end

--- True where the game rolls a gun's crit per target by itself: Build 42.23 on, off a server.
function Crits.gameRollsPerTarget()
    if Crits.perTargetBuild == nil then
        Crits.perTargetBuild = getCore():getGameVersion():getInt() >= 42023000
    end
    return Crits.perTargetBuild and not isServer()
end

--- How far later targets follow the trigger-pull roll under rule 3, 0..1.
function Crits.lead()
    local v = vars()
    local lead = v and tonumber(v.FirearmCritLead) or 50
    if lead < 0 then lead = 0 elseif lead > 100 then lead = 100 end
    return lead / 100
end

--- A target's own crit chance (0..100), as 42.21's per-target roll had it.
function Crits.chance(wielder, weapon, target)
    if weapon:hasTag(ItemTag.NO_CRITICALS) then return 0 end
    local chance = wielder:calculateCritChance(target)
    if chance < 0 then return 0 elseif chance > 100 then return 100 end
    return chance
end

--- The chance led by the trigger pull: p + (100 - p) k after a crit pull, p (1 - k) after none.
function Crits.led(chance, pullCrit, lead)
    if pullCrit then return chance + (100 - chance) * lead end
    return chance * (1 - lead)
end

-- wielder -> { weapon, pull, hits } for the shot being processed right now; cleared on the next tick
local attacks = {}
local pending = false

--- Whether this side rolls that target's damage (see the header).
local function rollsHere(wielder, target)
    if isServer() then return not instanceof(target, "IsoZombie") end
    if isClient() then return wielder:isLocalPlayer() and instanceof(target, "IsoZombie") end
    return true
end

-- weapons whose crit chance this shot forced: { { weapon, before } }; put back on the next tick
local forced = {}

local function unforce()
    for i = #forced, 1, -1 do
        forced[i].weapon:setCriticalChance(forced[i].before)
        forced[i] = nil
    end
end

local function onSwingHitPoint(owner, weapon)
    if not (owner and weapon and instanceof(owner, "IsoPlayer") and instanceof(weapon, "HandWeapon")) then return end
    if not weapon:isAimedFirearm() then return end
    if isClient() and not owner:isLocalPlayer() then return end
    local pull = owner:isCriticalHit()
    attacks[owner] = { weapon = weapon, pull = pull, hits = 0 }
    pending = true

    -- 42.23's own per-target roll made to give the pull's answer (see the header)
    if Crits.gameRollsPerTarget() then
        local noCrit = weapon:hasTag(ItemTag.NO_CRITICALS)
        if noCrit or Crits.rule() ~= Crits.RULE_PER_TARGET then
            for _, f in ipairs(forced) do
                if f.weapon == weapon then return end
            end
            forced[#forced + 1] = { weapon = weapon, before = weapon:getCriticalChance() }
            weapon:setCriticalChance((pull and not noCrit) and 10000 or -10000)
        end
    end
end

local function onWeaponHitCharacter(wielder, target, weapon, damage)
    local attack = wielder and attacks[wielder]
    if not attack or attack.weapon ~= weapon or not target then return end
    local rule = Crits.rule()
    if rule == Crits.RULE_PER_SHOT then return end
    if not rollsHere(wielder, target) then return end
    if rule == Crits.RULE_PER_TARGET and Crits.gameRollsPerTarget() then return end   -- 42.23 rolled it

    attack.hits = attack.hits + 1
    if attack.hits == 1 then
        -- the first target keeps the trigger pull's roll (and its head reaction, made with it)
        wielder:setCriticalHit(attack.pull)
        return
    end
    local chance = Crits.chance(wielder, weapon, target)
    if rule == Crits.RULE_LED then
        chance = Crits.led(chance, attack.pull, Crits.lead())
    end
    wielder:setCriticalHit(ZombRandFloat(0, 100) < chance)
end

local function onTick()
    if not pending then return end
    unforce()
    attacks = {}
    pending = false
end

Events.OnWeaponSwingHitPoint.Add(onSwingHitPoint)
Events.OnWeaponHitCharacter.Add(onWeaponHitCharacter)
Events.OnTick.Add(onTick)
