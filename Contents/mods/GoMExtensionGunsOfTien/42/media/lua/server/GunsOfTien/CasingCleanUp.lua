--[[
    Guns of Tien -- one clean-up list for dropped casings and links, in drop order.

    Ammo Maker (with STIMP's permission to extend it) puts every casing it drops on a list
    (ammoMakerItemCleanUpAddModData, mod data "ammoMakerDroppedCasings", one "type;x;y;z;day" string each), and every
    ten in-game minutes its server file walks the whole list: each entry is split into a table, checked against the
    DroppedCasingsLifetime option (hours, default 168, 0 = never) and, once old enough with its square loaded, one
    casing of that type is removed. An entry only leaves the list that way, or when its square holds no item at all, so
    a casing a player picked up from a square that still has other items is kept for good, and a whole week of
    shooting is split and checked again on every run. Seen on the server (Zomboid Fixes' profile, 2026-11-30): ~160 ms
    a run, a lag spike every ten in-game minutes, more often under fast forward. Guns of Tien's own list for belt links
    (BeltLinks.lua) walked all its entries each run the same way.

    Here both go on one queue in drop order. A run looks only at the head, which holds the oldest entries, and stops at
    the first one still too young, so it costs the entries that came due. A due entry on a loaded square removes one
    item of its type there (casings matched as Ammo Maker matches them, "ammomaker." .. getType(); links by full type)
    and is dropped whether or not the item was still there. A due entry on an unloaded square waits under its chunk,
    and LoadChunk hands it back to the next run (no work inside the chunk load itself). At most PER_RUN entries a run.
    At world load Ammo Maker's own list (and the links list) is moved over once, oldest first, and emptied, so its
    file's run finds nothing; its add function is wrapped so new casings come here. Nothing is noted while the
    lifetime is 0 (Ammo Maker noted them and never removed them). Server and single player only.
--]]

if isClient() then return end

GunsOfTien_CleanUp = GunsOfTien_CleanUp or {}
local CleanUp = GunsOfTien_CleanUp

local QUEUE = "GunsOfTien_CleanUpQueue"     -- { head, tail, [i] = entry }
local WAITING = "GunsOfTien_CleanUpWaiting" -- [chunk key] = { entry... }
local READY = "GunsOfTien_CleanUpReady"     -- { entry... } handed back by LoadChunk
local AM_LIST = "ammoMakerDroppedCasings"   -- ammomaker_modDataIds.droppedCasings (42.20)
local AM_LIST_OLD = "droppedCasings"        -- its list before 2026-10-01, moved by its own file
local LINKS_OLD = "GunsOfTien_DroppedLinks" -- BeltLinks.lua's list before 2026-11-30
local PER_RUN = 400

local function lifetimeHours()
    local vars = SandboxVars.ammomakerOptions
    return vars and tonumber(vars.DroppedCasingsLifetime) or 0
end

local function chunkKey(x, y)
    return math.floor(x / 8) .. "," .. math.floor(y / 8)
end

local function queue()
    local q = ModData.getOrCreate(QUEUE)
    q.head = q.head or 1
    q.tail = q.tail or 0
    return q
end

local function push(q, entry)
    q.tail = q.tail + 1
    q[q.tail] = entry
end

--- Note a dropped item for clean-up: fullType as dropped, linkType true to match the full type (belt links), else
--- Ammo Maker's own match.
function CleanUp.note(fullType, x, y, z, linkType)
    if lifetimeHours() <= 0 or type(fullType) ~= "string" then return end
    push(queue(), { type = fullType, x = x, y = y, z = z, t = getWorld():getWorldAgeDays(), full = linkType or nil })
end

local function matches(entry, item)
    if entry.full then return item:getFullType() == entry.type end
    return "ammomaker." .. item:getType() == entry.type
end

local function removeOne(square, entry)
    local objects = square:getWorldObjects()
    for j = objects:size() - 1, 0, -1 do
        local object = objects:get(j)
        local item = object:getItem()
        if item and matches(entry, item) then
            -- as Ammo Maker removes its casings
            square:transmitRemoveItemFromSquare(object)
            object:removeFromWorld()
            object:removeFromSquare()
            return
        end
    end
end

-- Removes the entry's item if its square is loaded; else files it under its chunk. Returns nothing.
local function handle(cell, entry)
    local square = cell:getGridSquare(entry.x, entry.y, entry.z)
    if square then
        removeOne(square, entry)
        return
    end
    local waiting = ModData.getOrCreate(WAITING)
    local key = chunkKey(entry.x, entry.y)
    local list = waiting[key]
    if not list then
        list = {}
        waiting[key] = list
    end
    list[#list + 1] = entry
end

local function run()
    if lifetimeHours() <= 0 then return end
    local cell = getCell()
    if not cell then return end
    local budget = PER_RUN

    local ready = ModData.get(READY)
    if ready and ready[1] then
        ModData.add(READY, {})
        for _, entry in ipairs(ready) do
            handle(cell, entry)
            budget = budget - 1
        end
    end

    local q = queue()
    local oldest = getWorld():getWorldAgeDays() - lifetimeHours() / 24
    while budget > 0 and q.head <= q.tail do
        local entry = q[q.head]
        if entry and entry.t >= oldest then break end
        q[q.head] = nil
        q.head = q.head + 1
        if entry then handle(cell, entry) end
        budget = budget - 1
    end
    if q.head > q.tail then
        q.head, q.tail = 1, 0
    end
end

local function onLoadChunk(chunk)
    local waiting = ModData.get(WAITING)
    if not waiting then return end
    local square
    for z = chunk:getMinLevel(), chunk:getMaxLevel() do
        square = chunk:getGridSquare(0, 0, z)
        if square then break end
    end
    if not square then return end
    local key = chunkKey(square:getX(), square:getY())
    local list = waiting[key]
    if not list then return end
    waiting[key] = nil
    local ready = ModData.getOrCreate(READY)
    for _, entry in ipairs(list) do
        ready[#ready + 1] = entry
    end
end

-- Moves Ammo Maker's list (strings) and the old links list (tables) onto the queue, oldest first, and empties them.
local function takeOver()
    local moved = {}
    for _, id in ipairs({ AM_LIST, AM_LIST_OLD }) do
        local list = ModData.get(id)
        if type(list) == "table" and list[1] ~= "obsolete" then
            for _, s in pairs(list) do
                local t, x, y, z, day
                if type(s) == "string" then
                    t, x, y, z, day = string.match(s, "^([^;]+);([^;]+);([^;]+);([^;]+);([^;]+)$")
                end
                if t and tonumber(x) and tonumber(day) then
                    moved[#moved + 1] = { type = t, x = tonumber(x), y = tonumber(y), z = tonumber(z), t = tonumber(day) }
                end
            end
            for k in pairs(list) do list[k] = nil end
            if id == AM_LIST_OLD then list[1] = "obsolete" end -- as Ammo Maker marks it once moved
            ModData.add(id, list)
        end
    end
    local links = ModData.get(LINKS_OLD)
    if type(links) == "table" then
        for _, e in ipairs(links) do
            moved[#moved + 1] = { type = e.link, x = e.x, y = e.y, z = e.z, t = e.t, full = true }
        end
        ModData.remove(LINKS_OLD)
    end
    if #moved == 0 then return end
    table.sort(moved, function(a, b) return a.t < b.t end)
    local q = queue()
    -- entries already queued are newer than anything left on the old lists (those were emptied at the last world load)
    local rest = {}
    for i = q.head, q.tail do rest[#rest + 1] = q[i]; q[i] = nil end
    q.head, q.tail = 1, 0
    for _, e in ipairs(moved) do push(q, e) end
    for _, e in ipairs(rest) do push(q, e) end
    print("[GunsOfTien] clean-up: moved " .. #moved .. " dropped casings and links onto the queue")
end

local ours = {}

local function install()
    takeOver()
    local inner = ammoMakerItemCleanUpAddModData
    if not inner or ours[inner] then return end
    local BeltLinks = GunsOfTien_BeltLinks
    local wrapper = function(itemType, x, y, z)
        local fullType = type(itemType) == "string" and itemType or (itemType and itemType:getFullType())
        if BeltLinks and BeltLinks.EJECT and BeltLinks.EJECT[fullType] then
            return inner(itemType, x, y, z) -- BeltLinks' own wrapper notes links (as full types)
        end
        CleanUp.note(fullType, x, y, z, false)
    end
    ours[wrapper] = true
    ammoMakerItemCleanUpAddModData = wrapper
end

Events.OnInitGlobalModData.Add(install)
Events.EveryTenMinutes.Add(run)
Events.LoadChunk.Add(onLoadChunk)
