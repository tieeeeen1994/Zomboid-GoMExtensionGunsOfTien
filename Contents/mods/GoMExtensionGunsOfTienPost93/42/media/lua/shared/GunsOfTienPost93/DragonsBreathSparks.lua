--[[
    Guns of Tien - Post-93 -- Dragon's Breath sparks and their orange light (user, 2026-12-07: "try 3 but of course it
    should have orange lighting"). Visual only: the fire on the zombie is the main mod's Incendiary.lua.

    Why drawn from Lua (42.22 decompile):
    - Vanilla's tracers (IsoBulletTracerEffects) are set per AmmoType, but only from the game folder's
      media/effects/bullet_tracer_effect_<ammo>.txt (ZomboidFileSystem.getMediaRootPath, never a mod folder), and the
      class is not exposed to Lua. FBORenderTracerEffects is exposed but nothing ever calls its render (dead code).
    - So each spark is a hidden item (scripts items_effects.txt: a thin round's mesh, white texture) drawn with
      Render3DItem from RenderOpaqueObjectsInWorld, as our thrown items are. ItemModelRenderer lights a model by its
      square (interpolateLight -> the shader's ambient), which left sparks past the lamp dark grey, so the model uses
      the main mod's unlit laser shader (gunsoftien_laser: basicEffect without the lighting multiply; tint kept).
      Render3DItem passes its rotation as forcedRotation, and only a rotation >= 0 skips the world item atlas (which
      multiplies by the square's light again): keep it in 0..360. The tint is the item's colour
      (getColorRed/Green/Blue, read in ItemModelRenderer.init at the call), so the one spark item is recoloured before
      each draw: white-yellow out of the barrel, cooling through orange to dull red. Weapon / item models are drawn
      opaque (no alpha blend), so cooling is the fade. Nothing is drawn with the "3D ground items" option off, and
      RenderOpaqueObjectsInWorld does not fire while the mouse is over a window (the light still shows).
    - The lights are vanilla's muzzle flash kind (EffectsManager.startMuzzleFlash): IsoLightSource.new(x, y, z, r, g, b,
      radius, life) added to the cell's lamps with a life, which LightingJNI.checkLights hands to the native lighting as
      a temporary light (addTempLight: colour as given, not doubled; life in 30 fps frames, dimmed by life / startlife
      as it runs out, removed by itself), so nothing here removes them. Brightness as vanilla's flash: the night level
      x 0.8, or a dark room's darkness, at least 0.2. (Tried first: a plain lamp, addLamppost + removeLamppost after
      450 ms, which did not show in game, 2026-12-07.)
      A short flash at the muzzle, then a glow that travels with the sparks (user, 2026-12-07: "build the travelling
      glow"): every GLOW_MS while sparks fly, a small light at the middle of the live sparks of each half of the cone
      (one when both fall on one tile), coloured as they cool and dimmer as they die out. A light sits on a tile and
      every new one sets GameTime.lightSourceUpdate (a relight), so one light per spark (~120 a shot) was not built;
      this is 6-12 a shot, about vanilla's flash on an automatic gun.
    - The spark mesh (GoM's .30-06 round) already lies flat in a world item's frame, its length across Render3DItem's
      rotation 0, so ROT_OFFSET 90 points it along the flight (seen in game, 2026-12-07: without it the streaks lay
      across the flight; a `world` attachment rotate 90 0 0 only spun the round about its own length).
    - OnWeaponSwingHitPoint is the shot (vanilla's ISReloadWeaponAction.onShoot, Hot Brass and GoM use it the same
      way) and fires only on the shooter's machine (SwipeStatePlayer, the local player's state): the shooter draws at
      once and tells the server, which relays the shot to the other players within RELAY_TILES; each client rolls its
      own sparks (random looks, same cone).
    - A spark flies along the pellet cone (CONE x the gun's ProjectileSpread) for 40-100 % of the gun's range, slowing
      as it goes, and stops at the first wall, closed window or door (IsoGridSquare.isBlockedTo; a diagonal step must
      pass through one of its two corner squares).
--]]

local P = GunsOfTienPost93_AmmoTypes
if not P or not P.SHELL_12G_DragonsBreath then return end
local DB = { [P.SHELL_12G_DragonsBreath] = true }

local MODULE, CMD = "GunsOfTienPost93", "dragonsBreath"
local RELAY_TILES = 60

local function firesDB(weapon)
    return instanceof(weapon, "HandWeapon") and weapon:isRanged() and DB[weapon:getAmmoType()] == true
end

if isServer() then
    Events.OnClientCommand.Add(function(module, command, player, args)
        if module ~= MODULE or command ~= CMD or type(args) ~= "table" then return end
        if not firesDB(player:getPrimaryHandItem()) then return end
        local x, y, z = tonumber(args.x), tonumber(args.y), tonumber(args.z)
        local ax, ay = tonumber(args.ax), tonumber(args.ay)
        local spread, range = tonumber(args.spread), tonumber(args.range)
        if not (x and y and z and ax and ay and spread and range) then return end
        if math.abs(x - player:getX()) > 3 or math.abs(y - player:getY()) > 3 or math.abs(z - player:getZ()) > 2 then return end
        local out = {
            x = x, y = y, z = z, ax = ax, ay = ay,
            spread = math.max(0, math.min(5, spread)),
            range = math.max(0, math.min(40, range)),
        }
        local players = getOnlinePlayers()
        for i = 0, players:size() - 1 do
            local p = players:get(i)
            if p ~= player and math.abs(p:getX() - x) <= RELAY_TILES and math.abs(p:getY() - y) <= RELAY_TILES then
                sendServerCommand(p, MODULE, CMD, out)
            end
        end
    end)
    return
end

local SPARKS = 24
-- ponytail: visual guesses, tune in game: cone half-angle (radians) per point of ProjectileSpread (Dragon's Breath
-- has 2.5 on GoM's pumps: ~17 degrees), muzzle height in levels (~1.1 m), the mesh's axis against the flight
local CONE = 0.12
local HEIGHT = 0.45
local MUZZLE = 0.6
local ROT_OFFSET = 90
-- lights: life in 30 fps frames (vanilla's flash is radius 18 for 6 frames). A glow light lives a little longer
-- than GLOW_MS, so each fades out while the next one comes on.
local FLASH_FRAMES, FLASH_RADIUS = 3, 8
local GLOW_MS, GLOW_FRAMES, GLOW_RADIUS = 100, 4, 4

local floor = math.floor
local shots = {}
local sparkItem

-- can a spark cross from square a to the next square b (orthogonal or diagonal)?
local function via(a, c, b)
    return c ~= nil and not a:isBlockedTo(c) and not c:isBlockedTo(b)
end

local function open(cell, a, b, z)
    if a:getX() == b:getX() or a:getY() == b:getY() then return not a:isBlockedTo(b) end
    return via(a, cell:getGridSquare(b:getX(), a:getY(), z), b) or via(a, cell:getGridSquare(a:getX(), b:getY(), z), b)
end

-- how far a spark gets along (dx, dy) before a wall, up to dist
local function reach(x, y, z, dx, dy, dist)
    local cell = getCell()
    local sq = cell:getGridSquare(floor(x), floor(y), z)
    if not sq then return 0 end
    local d = 0
    while d < dist do
        d = math.min(dist, d + 0.25)
        local nx, ny = floor(x + dx * d), floor(y + dy * d)
        if nx ~= sq:getX() or ny ~= sq:getY() then
            local nsq = cell:getGridSquare(nx, ny, z)
            if not nsq or not open(cell, sq, nsq, z) then return math.max(0, d - 0.25) end
            sq = nsq
        end
    end
    return dist
end

local function spawn(a)
    local zf = floor(a.z)
    local base = math.atan2(a.ay, a.ax)
    local cone = CONE * a.spread
    local shot = { t0 = getTimestampMs(), x = a.x, y = a.y, z = a.z, zf = zf, sparks = {}, life = 0, nextGlow = GLOW_MS }
    for i = 1, SPARKS do
        -- two rolls averaged: denser in the middle of the cone, as the jet is
        local angle = base + (ZombRandFloat(-1, 1) + ZombRandFloat(-1, 1)) / 2 * cone
        local dx, dy = math.cos(angle), math.sin(angle)
        local spark = {
            dx = dx, dy = dy,
            left = dx * a.ay - dy * a.ax > 0,                  -- which half of the cone, for the glow
            dist = reach(a.x, a.y, zf, dx, dy, a.range * ZombRandFloat(0.4, 1.0)),
            life = ZombRandFloat(300, 600),
            drop = ZombRandFloat(0.05, 0.3),
            -- >= 0, see the header (atlas). Kahlua's % truncates (a - (int)(a / b) * b: -45 % 360 = -45, which left
            -- every north-west shot at the item's default angle), so add 360 first: deg + 90 is -90..270
            rot = (math.deg(angle) + ROT_OFFSET + 360) % 360,
        }
        shot.sparks[i] = spark
        shot.life = math.max(shot.life, spark.life)
    end
    local k = math.max(0.2, getGameTime():getNight() * 0.8)
    local player = getSpecificPlayer(0)
    if player and player:isInARoom() and player:getCurrentSquare() then
        k = math.max(k, 1 - player:getCurrentSquare():getLightLevel(0))
    end
    shot.k = k
    getCell():addLamppost(IsoLightSource.new(floor(a.x), floor(a.y), zf, k, 0.75 * k, 0.4 * k, FLASH_RADIUS, FLASH_FRAMES))
    shots[#shots + 1] = shot
end

-- where a spark is t ms after the shot (f = how far through its life)
local function sparkAt(shot, s, t)
    local f = t / s.life
    local d = s.dist * (1 - (1 - f) * (1 - f))             -- fast out of the barrel, slowing down
    return shot.x + s.dx * d, shot.y + s.dy * d, f
end

-- one glow light per half of the cone, at the middle of its live sparks
local function glow(shot, t)
    local halves = { { n = 0, x = 0, y = 0, f = 0 }, { n = 0, x = 0, y = 0, f = 0 } }
    for _, s in ipairs(shot.sparks) do
        if t < s.life then
            local h = halves[s.left and 1 or 2]
            local px, py, f = sparkAt(shot, s, t)
            h.n, h.x, h.y, h.f = h.n + 1, h.x + px, h.y + py, h.f + f
        end
    end
    local lit
    for _, h in ipairs(halves) do
        if h.n > 0 then
            local x, y, f = floor(h.x / h.n), floor(h.y / h.n), h.f / h.n
            local key = x .. "," .. y
            if key ~= lit then
                lit = key
                -- cooling as the sparks do, dimmer as fewer are left burning
                local k = shot.k * math.sqrt(h.n / (#shot.sparks / 2))
                getCell():addLamppost(IsoLightSource.new(x, y, shot.zf,
                    math.min(1, k), math.min(1, k * (0.55 - 0.4 * f)), math.min(1, k * 0.12 * (1 - f)),
                    GLOW_RADIUS, GLOW_FRAMES))
            end
        end
    end
end

Events.OnWeaponSwingHitPoint.Add(function(owner, weapon)
    if not instanceof(owner, "IsoPlayer") or not owner:isLocalPlayer() or not firesDB(weapon) then return end
    local fwd = owner:getForwardDirection()
    local ax, ay = fwd:getX(), fwd:getY()
    local args = {
        x = owner:getX() + ax * MUZZLE, y = owner:getY() + ay * MUZZLE, z = owner:getZ() + HEIGHT,
        ax = ax, ay = ay, spread = weapon:getProjectileSpread(), range = weapon:getMaxRange(),
    }
    spawn(args)
    if isClient() then sendClientCommand(owner, MODULE, CMD, args) end
end)

Events.OnServerCommand.Add(function(module, command, args)
    if module ~= MODULE or command ~= CMD or type(args) ~= "table" then return end
    local a = {}
    for _, k in ipairs({ "x", "y", "z", "ax", "ay", "spread", "range" }) do
        a[k] = tonumber(args[k])
        if not a[k] then return end
    end
    spawn(a)
end)

Events.OnTick.Add(function()
    if #shots == 0 then return end
    local now = getTimestampMs()
    for i = #shots, 1, -1 do
        local shot = shots[i]
        local t = now - shot.t0
        if t >= shot.life then
            table.remove(shots, i)
        elseif t >= shot.nextGlow then
            shot.nextGlow = t + GLOW_MS
            glow(shot, t)
        end
    end
end)

Events.RenderOpaqueObjectsInWorld.Add(function()
    if #shots == 0 then return end
    sparkItem = sparkItem or instanceItem("GunsOfTienPost93.DragonsBreathSpark")
    if not sparkItem then return end
    local cell, now = getCell(), getTimestampMs()
    for _, shot in ipairs(shots) do
        local t = now - shot.t0
        for _, s in ipairs(shot.sparks) do
            if t < s.life then
                local px, py, f = sparkAt(shot, s, t)
                local sq = cell:getGridSquare(floor(px), floor(py), shot.zf)
                if sq then
                    -- burning magnesium cooling: near white, orange by half way, dull red at the end
                    sparkItem:setColorRed(1 - 0.35 * f * f)
                    sparkItem:setColorGreen(math.max(0.12, 0.92 - 0.8 * f))
                    sparkItem:setColorBlue(math.max(0.02, 0.6 - 1.2 * f))
                    Render3DItem(sparkItem, sq, px, py, math.max(shot.zf + 0.02, shot.z - s.drop * f * f), s.rot)
                end
            end
        end
    end
end)
