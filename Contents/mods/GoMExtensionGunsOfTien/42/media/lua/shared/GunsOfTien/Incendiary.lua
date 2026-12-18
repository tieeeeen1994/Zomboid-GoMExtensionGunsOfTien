--[[
    Guns of Tien -- incendiary rounds set zombies on fire (user, 2026-11-25: "We can add incendiary rounds then"):
    the main mod's 7.62x54R B-32 and Post-93's 12 gauge Dragon's Breath. The fire stays on the zombie: it never
    lights the ground it walks over or the square it dies on. It does pass from zombie to zombie by contact (`spread`).

    How the game burns a zombie (42.22 decompile, CLAUDE.md "Incendiary rounds"):
    - `SetOnFire()` lights it; `ReduceHealthWhenBurning` then takes health every update, only on the machine that
      runs the zombie (its owner client, or the server / single player when nobody owns it), until it dies. A zombie
      never goes out by itself.
    - In multiplayer the owner's ZombiePacket carries an IsOnFire flag (NetworkZombieVariables): every other copy,
      the server's included, lights or puts out its own to match. So a zombie must be lit on its owner, or the
      owner's next packet puts it out again: the shooter's client asks the server, the server tells every client
      (`getOwnerPlayer()`), single player lights it at once.
    - Ground fire comes from two places, both on the server / single player only: `SpreadFireMP` / `SpreadFire`
      while it burns, a roll against the zombie's own `fireSpreadProbability` (6), and the corpse, which starts a
      fire on its square when the zombie died burning. Zombies lit here get spread 0 and a mark; `OnZombieDead`
      fires before the corpse is made (`IsoGameCharacter.die` -> `Kill` -> `onKilled` -> OnZombieDead, then
      `becomeCorpse`), so the mark puts it out first and gives the spread back (zombie objects are reused).
    - It burns from the last hit for the round's time (both 10 s) at BURN_RATE (4.7 health a burn,
      a normal zombie has about 2, a tough one 3.5-3.8), then goes out and gets
      vanilla's rate back; the machine running it puts it out, and its next ZombiePacket puts out the other copies.
      The spread comes back too, once the server's copy is out (or 1 s later), so a zombie that survived is a
      normal zombie again for the next fire.
    - Our fire is the weak one (user, 2026-11-26: "another kind of fire source ALWAYS overwrites it"): a zombie
      already burning from something else ignores our hit, and one of ours that stands on burning ground (a
      Molotov, any fire: the square's IsoFlagType.burning, what vanilla's FireCheck lights zombies from) is handed
      over on every machine: no end time, vanilla's rate, its spread and corpse fire back, never put out by us.
    - Zombie objects are recycled (42.22 `VirtualZombieManager.reuseZombie` -> `IsoZombie.resetForReuse`): the
      reset wipes the mod data and the online ID but keeps fireSpreadProbability and fireKillRate, so a zombie
      that despawns or dies while ours would hand spread 0 and our 18x burn rate to the next zombie built from
      its object. Every machine keeps the objects it changed (`touched`) with our mark in their mod data; one
      found dead or with the mark gone (wiped by the reset) gets vanilla's numbers back and drops its burn.
--]]

local MODULE, IGNITE, BURN = "GunsOfTien", "ignite", "burn"
local MARK = "GunsOfTien_Incendiary"
local VANILLA_SPREAD = 6
-- each hit starts it again (user, 2026-11-25); 10 s for both rounds since 2026-12-18 (the B-32 had 3 s)
local BURN_MS = 10000
-- user, 2026-11-25: "4 burns kill". ReduceHealthWhenBurning takes fireKillRate / 20 x GameTime multiplier a zombie
-- update (about 48 a real second at 1x whatever the frame rate: the multiplier carries 60 / fps and 0.8), so 3 s
-- of burning take 7.2 x rate. A normal-toughness zombie has 1.8-2.1 health (IsoZombie.DoZombieStats): a quarter of
-- 1.95 is 0.49, rate 0.068 (vanilla 0.0038). Raised to 0.196 (user, 2026-12-19: tough zombies outlived the fire):
-- 10 s = 4.7 health, so one lighting kills any zombie: fragile in ~2 s, normal ~4.5 s, tough (3.5-3.8) ~8 s.
local BURN_RATE = 0.196
local VANILLA_RATE = 0.0038

-- AmmoType -> { near = chance a hit lights the target at NEAR_TILES or closer, far = at the gun's MaxRange
-- (straight line between), ms = how long it burns } (Gunworks sets the gun's AmmoType to the round it fires)
local ROUNDS = {}
local NEAR_TILES = 3
local T, P = GunsOfTien_AmmoTypes, GunsOfTienPost93_AmmoTypes
-- B-32 (user, 2026-12-18: "We take the game-y route so that B-32 is like dragon's breath", "100% to ignite", and it
-- pierces): every zombie it hits; it was 25 %, 3 s. A real one only flashes on something hard.
if T and T.BULLET_762x54_B32 then ROUNDS[T.BULLET_762x54_B32] = { near = 1, far = 1, ms = BURN_MS } end
-- Dragon's breath (user, 2026-12-07: "it feels wrong" -> made to match reality): burning magnesium shards, hottest
-- at the muzzle and cooling over the ~30 m jet, so per pellet 80 % up close down to 50 % at max range (user, 2026-12-07: "min to 50%"; was 40 / 5); a lit zombie
-- burns 10 s from the last hit (user, 2026-12-07: "keep the timer. make it 10 seconds", each hit starts it again):
-- 10 x 0.47 = 4.7 health (see BURN_RATE)
if P and P.SHELL_12G_DragonsBreath then
    ROUNDS[P.SHELL_12G_DragonsBreath] = { near = 0.8, far = 0.5, ms = BURN_MS }
end

local function chanceAt(round, weapon, wielder, zombie)
    local range = weapon:getMaxRange()
    local dx, dy = zombie:getX() - wielder:getX(), zombie:getY() - wielder:getY()
    local t = (math.sqrt(dx * dx + dy * dy) - NEAR_TILES) / math.max(1, range - NEAR_TILES)
    t = math.max(0, math.min(1, t))
    return round.near + (round.far - round.near) * t
end

local touched = {}          -- zombie object -> its burn key: objects whose rate or spread this machine changed

-- mark an object we change (the mark is in its mod data, which a reuse of the object wipes)
local function touch(zombie, key)
    zombie:getModData()[MARK] = true
    touched[zombie] = key
end

local function contain(zombie, key)
    touch(zombie, key)
    zombie:setFireSpreadProbability(0)
end

-- a normal zombie again: vanilla's rate and spread (so its corpse fire too), no mark
local function release(zombie)
    zombie:getModData()[MARK] = nil
    zombie:setFireSpreadProbability(VANILLA_SPREAD)
    zombie:setFireKillRate(VANILLA_RATE)
    touched[zombie] = nil
end

local function onBurningGround(zombie)
    local sq = zombie:getCurrentSquare()
    return sq ~= nil and sq:has(IsoFlagType.burning)
end

local MP = isClient() or isServer()

-- The burns are the server's (user, 2026-11-25: "Can we not make the burns owned by the server?"): it decides
-- which zombie burns until when and tells every client (`burn {id, ms}`); each machine keeps the same table and the
-- one running the zombie now applies it every 100 ms: lit, at BURN_RATE, out when the time is up. The damage
-- itself cannot be the server's: the owner's ZombiePacket overwrites the server copy's health. So when another
-- client takes the zombie over mid-burn, it already has the entry and carries on with the same fire and rate.
-- Key: online ID in multiplayer, the zombie itself in single player (no online IDs there).
local burns = {}            -- key -> local real time (ms) the fire goes out
local cooling = {}          -- server / single player, key -> real time (ms): our fire is out, give the spread back
                            -- once this copy has stopped burning (the owner's packet), at the latest at that time

local function start(key, ms)
    burns[key] = getTimestampMs() + ms                 -- every hit starts the round's time again
end

-- multiplayer, key -> the zombie object last found for it (checked against its online ID before use), so the
-- server's 100 ms check need not index the whole zombie list
local known = {}

-- server / single player: light a zombie with our fire for ms (a hit, or caught from another burning zombie)
local function ignite(zombie, key, ms)
    contain(zombie, key)
    start(key, ms)
    if MP then
        known[key] = zombie
        sendServerCommand(MODULE, BURN, { id = key, ms = ms })    -- every client: whoever runs it now or later
    else
        zombie:SetOnFire()
        zombie:setFireKillRate(BURN_RATE)
    end
end

-- Fire spreads between zombies (user, 2026-12-19): a zombie that stays CONTACT_MS touching one of ours that burns
-- (on its square, or within CONTACT_TILES on the same level, so two sprinting side by side across square edges
-- count too) catches it for BURN_MS and spreads it on in turn. A zombie burning from any fire is left alone (ours
-- restarts only on a hit; another fire wins). Server / single player, from the zombies' positions there (the
-- server's copy moves by the owners' packets); checked every 100 ms, so contact is measured to about 0.1 s.
local CONTACT_MS, CONTACT_TILES = 1000, 0.5
local contact = {}          -- key -> real time (ms) its contact with a burning zombie began, while it lasts

local function spread(now, find)
    local seen, catch = {}, {}
    local cell = getCell()
    for key in pairs(burns) do
        local src = find(key)
        local sq = src and not src:isDead() and src:getCurrentSquare()
        if sq then
            local sx, sy = src:getX(), src:getY()
            for dx = -1, 1 do
                for dy = -1, 1 do
                    local s = cell:getGridSquare(sq:getX() + dx, sq:getY() + dy, sq:getZ())
                    local objects = s and s:getMovingObjects()
                    for i = 0, objects and objects:size() - 1 or -1 do
                        local z = objects:get(i)
                        local k = instanceof(z, "IsoZombie") and z ~= src and (MP and z:getOnlineID() or z)
                        if k and k ~= -1 and not seen[k] and not burns[k] and not z:isDead() and not z:isOnFire()
                                and not z:isReanimatedForGrappleOnly() then
                            local ox, oy = z:getX() - sx, z:getY() - sy
                            if s == sq or ox * ox + oy * oy < CONTACT_TILES * CONTACT_TILES then
                                seen[k] = true
                                contact[k] = contact[k] or now
                                if now - contact[k] >= CONTACT_MS then catch[k] = z end
                            end
                        end
                    end
                end
            end
        end
    end
    for k in pairs(contact) do
        if not seen[k] then contact[k] = nil end      -- contact broken: the next one counts from zero
    end
    for k, z in pairs(catch) do                        -- after the walk: no new keys in burns while it runs
        contact[k] = nil
        ignite(z, k, BURN_MS)
    end
end

local function findZombie(id)
    local list = getCell():getZombieList()
    for i = 0, list:size() - 1 do
        local zombie = list:get(i)
        if zombie:getOnlineID() == id then return zombie end
    end
end

-- does this machine run the zombie (and so apply its burn damage)?
local function runsHere(zombie)
    if isServer() then return zombie:getOwnerPlayer() == nil end
    if isClient() then return not zombie:isRemoteZombie() end
    return true
end

local lastCheck = 0
Events.OnTick.Add(function()
    local now = getTimestampMs()
    -- ~100 ms: every server update (90, so an update a few ms early is not skipped); the damage itself is the game's
    if now - lastCheck < 90 then return end
    lastCheck = now
    local byId
    local function find(key)                           -- the zombie for a table key (the list indexed once a check)
        if not MP then return key end
        local z = known[key]
        if z and z:getOnlineID() == key then return z end
        known[key] = nil
        if not byId then
            byId = {}
            local list = getCell():getZombieList()
            for i = 0, list:size() - 1 do
                local z = list:get(i)
                byId[z:getOnlineID()] = z
            end
        end
        known[key] = byId[key]
        return byId[key]
    end
    for zombie, key in pairs(touched) do
        if zombie:isDead() then
            release(zombie)
        elseif not zombie:getModData()[MARK] then
            release(zombie)                            -- recycled into another zombie (the reset wiped the mark)
            burns[key], cooling[key] = nil, nil
        end
    end
    for key, ends in pairs(burns) do
        local zombie = find(key)
        if zombie and zombie:isDead() then
            burns[key] = nil
        elseif zombie and onBurningGround(zombie) then
            burns[key] = nil                           -- another fire: vanilla's from here on
            release(zombie)
        elseif now >= ends then
            burns[key] = nil
            if zombie then
                if runsHere(zombie) and zombie:isOnFire() then zombie:StopBurning() end
                zombie:setFireKillRate(VANILLA_RATE)
                if isClient() then release(zombie) else cooling[key] = now + 1000 end
            end
        elseif zombie and runsHere(zombie) then
            if not zombie:isOnFire() then zombie:SetOnFire() end
            touch(zombie, key)
            zombie:setFireKillRate(BURN_RATE)
        end
    end
    for key, deadline in pairs(cooling) do
        local zombie = find(key)
        if burns[key] then
            cooling[key] = nil                         -- lit again by us: contain() still holds
        elseif not zombie or zombie:isDead() then
            cooling[key] = nil
        elseif not zombie:isOnFire() or now >= deadline then
            cooling[key] = nil
            release(zombie)
        end
    end
    if not isClient() then spread(now, find) end
    for key in pairs(known) do
        if not burns[key] and not cooling[key] then known[key] = nil end
    end
end)

-- the hit, on the shooter's machine only (OnHitZombie also fires on the server and on clients replaying the hit)
Events.OnHitZombie.Add(function(zombie, wielder, bodyPart, weapon)
    if isServer() or not weapon or not instanceof(wielder, "IsoPlayer") or not wielder:isLocalPlayer() then return end
    local round = weapon.getAmmoType and ROUNDS[weapon:getAmmoType()]
    if not round or zombie:isDead() or ZombRandFloat(0, 1) >= chanceAt(round, weapon, wielder, zombie) then return end
    if zombie:isOnFire() and not burns[MP and zombie:getOnlineID() or zombie] then return end   -- not ours
    if isClient() then
        -- lit less than a second ago: a PKM's 40 lighting hits a second need not all reach the server, which looks
        -- each zombie up in the whole list
        local ends = burns[zombie:getOnlineID()]
        if ends and ends - getTimestampMs() > round.ms - 1000 then return end
        sendClientCommand(wielder, MODULE, IGNITE, { id = zombie:getOnlineID() })
    else
        ignite(zombie, zombie, round.ms)
    end
end)

if isServer() then
    Events.OnClientCommand.Add(function(module, command, player, args)
        if module ~= MODULE or command ~= IGNITE or type(args) ~= "table" or type(args.id) ~= "number" then return end
        local weapon = player:getPrimaryHandItem()
        local round = instanceof(weapon, "HandWeapon") and ROUNDS[weapon:getAmmoType()]
        if not round then return end
        local zombie = findZombie(args.id)
        if not zombie or zombie:isDead() then return end
        if zombie:isOnFire() and not burns[args.id] then return end   -- another fire burns it: that one wins
        if math.abs(zombie:getX() - player:getX()) > 80 or math.abs(zombie:getY() - player:getY()) > 80 then return end
        ignite(zombie, args.id, round.ms)
    end)
elseif isClient() then
    Events.OnServerCommand.Add(function(module, command, args)
        if module ~= MODULE or command ~= BURN or type(args) ~= "table" or type(args.id) ~= "number" then return end
        start(args.id, tonumber(args.ms) or BURN_MS)
    end)
end

-- server / single player: out before the corpse is made, spread back for the next use of this zombie object
Events.OnZombieDead.Add(function(zombie)
    if isClient() then return end
    if not zombie:getModData()[MARK] then return end
    burns[MP and zombie:getOnlineID() or zombie] = nil
    zombie:StopBurning()
    release(zombie)
end)
