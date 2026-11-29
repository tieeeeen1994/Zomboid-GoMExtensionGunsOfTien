"""Runs the real server/GunsOfTien/CasingCleanUp.lua (and the server BeltLinks.lua) in a real Lua against mocks.

- Take-over: Ammo Maker's list ("type;x;y;z;day" strings, any order) and the old links list move onto the queue
  oldest first, and both old lists end empty.
- A run removes one matching item for each entry that came due on a loaded square (casings matched as Ammo Maker
  does, "ammomaker." .. getType(); links by full type), drops entries whose item is gone, and stops at the first
  entry still too young.
- A due entry on an unloaded square waits for its chunk; LoadChunk hands it to the next run, which removes it.
- New casings dropped through Ammo Maker's add function come to the queue; belt links go through BeltLinks.
- Lifetime 0: nothing is noted and nothing runs.

Setup once: py -m pip install --target tests/.lupa lupa      Run: py tests/cleanup_test.py"""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parent
sys.path.insert(0, str(here / '.lupa'))
import lupa

SERVER = repo / 'Contents/mods/GoMExtensionGunsOfTien/42/media/lua/server/GunsOfTien'
cleanup = (SERVER / 'CasingCleanUp.lua').read_bytes().decode('utf-8').replace('\r\n', '\n')
belt = (SERVER / 'BeltLinks.lua').read_bytes().decode('utf-8').replace('\r\n', '\n')

MOCKS = r'''
modData = {}
ModData = {
  get = function(k) return modData[k] end,
  getOrCreate = function(k) modData[k] = modData[k] or {}; return modData[k] end,
  add = function(k, t) modData[k] = t end,
  remove = function(k) local t = modData[k]; modData[k] = nil; return t end,
}
day = 10
function getWorld() return { getWorldAgeDays = function() return day end } end
SandboxVars = { ammomakerOptions = { DroppedCasingsLifetime = 24 } }  -- one day
function isClient() return false end
removed = {}
squares = {}  -- "x,y,z" -> square, only for loaded ones
local function list(t) return { size = function() return #t end, get = function(_, i) return t[i + 1] end } end
function newSquare(x, y, z, items)
  local sq = { objs = {} }
  for _, full in ipairs(items) do
    local mod, typ = full:match("^(.-)%.(.*)$")
    local obj = { item = { getType = function() return typ end, getFullType = function() return full end } }
    obj.getItem = function(o) return o.item end
    obj.removeFromWorld = function() end
    obj.removeFromSquare = function(o)
      for i, v in ipairs(sq.objs) do if v == o then table.remove(sq.objs, i) end end
    end
    sq.objs[#sq.objs + 1] = obj
  end
  sq.getWorldObjects = function() return list(sq.objs) end
  sq.transmitRemoveItemFromSquare = function(_, o) removed[#removed + 1] = o.item:getFullType() .. "@" .. x .. "," .. y end
  sq.getX = function() return x end
  sq.getY = function() return y end
  squares[x .. "," .. y .. "," .. z] = sq
  return sq
end
function getCell() return { getGridSquare = function(_, x, y, z) return squares[x .. "," .. y .. "," .. z] end } end
handlers = {}
Events = setmetatable({}, { __index = function(_, name)
  return { Add = function(f) handlers[name] = handlers[name] or {}; table.insert(handlers[name], f) end } end })
function fire(name, ...) for _, f in ipairs(handlers[name] or {}) do f(...) end end
function require() end
GunsOfTien_BeltLinks = { EJECT = { ["GunsOfTien.Link556"] = true } }
noted = {}
function ammoMakerItemCleanUpAddModData(itemType, x, y, z)  -- Ammo Maker's own, shadowed by BeltLinks' wrapper
  noted[#noted + 1] = itemType
end
'''

def fresh():
    lua = lupa.LuaRuntime()
    lua.execute(MOCKS)
    return lua

failures = []
def check(name, cond):
    print(('ok     ' if cond else 'FAILED ') + name)
    if not cond:
        failures.append(name)

# --- take-over, runs, waiting chunks -----------------------------------------------------------------------------
lua = fresh()
lua.execute(r'''
modData["ammoMakerDroppedCasings"] = {
  "ammomaker.Casing9mm;100;100;0;8.7",   -- due (lifetime 1 day, now 10)
  "ammomaker.Casing9mm;300;300;0;8.9",   -- due, square not loaded
  "ammomaker.Casing9mm;100;101;0;9.8",   -- young
  "ammomaker.Casing9mm;100;102;0;8.0",   -- due, picked up already (square has other items)
}
modData["GunsOfTien_DroppedLinks"] = { { link = "GunsOfTien.Link556", x = 100, y = 103, z = 0, t = 8.5 } }
newSquare(100, 100, 0, { "Base.Apple", "ammomaker.Casing9mm" })
newSquare(100, 101, 0, { "ammomaker.Casing9mm" })
newSquare(100, 102, 0, { "Base.Apple" })
newSquare(100, 103, 0, { "GunsOfTien.Link556" })
''')
lua.execute(cleanup)
lua.execute(belt)
lua.execute('fire("OnInitGlobalModData")')
q = lua.eval('modData["GunsOfTien_CleanUpQueue"]')
order = [q[i].t for i in range(q.head, q.tail + 1)]
check('take-over: five entries, oldest first', order == [8.0, 8.5, 8.7, 8.9, 9.8])
check('take-over: Ammo Maker list emptied', lua.eval('next(modData["ammoMakerDroppedCasings"]) == nil'))
check('take-over: old links list removed', lua.eval('modData["GunsOfTien_DroppedLinks"] == nil'))

lua.execute('fire("EveryTenMinutes")')
rem = list(lua.eval('removed').values())
check('run: due casing on a loaded square removed', 'ammomaker.Casing9mm@100,100' in rem)
check('run: due link removed by full type', 'GunsOfTien.Link556@100,103' in rem)
check('run: young casing left', 'ammomaker.Casing9mm@100,101' not in rem)
check('run: square with only other items untouched', len(rem) == 2)
q = lua.eval('modData["GunsOfTien_CleanUpQueue"]')
check('run: only the young entry is left on the queue', q.tail - q.head == 0 and q[q.head].t == 9.8)
check('run: unloaded entry waits under its chunk', lua.eval('modData["GunsOfTien_CleanUpWaiting"]["37,37"] ~= nil'))

lua.execute(r'''
local sq = newSquare(300, 300, 0, { "ammomaker.Casing9mm" })
fire("LoadChunk", { getMinLevel = function() return 0 end, getMaxLevel = function() return 0 end,
  getGridSquare = function(_, x, y, z) return x == 0 and y == 0 and z == 0 and sq or nil end })
''')
check('LoadChunk: nothing removed during the chunk load', len(list(lua.eval('removed').values())) == 2)
lua.execute('fire("EveryTenMinutes")')
check('LoadChunk: removed at the next run', 'ammomaker.Casing9mm@300,300' in list(lua.eval('removed').values()))
check('LoadChunk: waiting entry gone', lua.eval('modData["GunsOfTien_CleanUpWaiting"]["37,37"] == nil'))

lua.execute('day = 11; fire("EveryTenMinutes")')
check('later run: young casing removed once due', 'ammomaker.Casing9mm@100,101' in list(lua.eval('removed').values()))

# --- new drops through Ammo Maker's function ----------------------------------------------------------------------
lua.execute('ammoMakerItemCleanUpAddModData("ammomaker.Casing556", 5, 6, 0)')
q = lua.eval('modData["GunsOfTien_CleanUpQueue"]')
check('new casing goes on the queue', q.tail >= q.head and q[q.tail].type == 'ammomaker.Casing556')
check('new casing not on Ammo Maker\'s list', len(list(lua.eval('noted').values())) == 0)
lua.execute('ammoMakerItemCleanUpAddModData("GunsOfTien.Link556", 5, 6, 0)')
check('a link goes to the inner function (BeltLinks\' wrapper)', list(lua.eval('noted').values()) == ['GunsOfTien.Link556'])

# --- lifetime 0 -----------------------------------------------------------------------------------------------------
lua = fresh()
lua.execute('SandboxVars.ammomakerOptions.DroppedCasingsLifetime = 0')
lua.execute(cleanup)
lua.execute('fire("OnInitGlobalModData"); ammoMakerItemCleanUpAddModData("ammomaker.Casing9mm", 1, 1, 0)')
q = lua.eval('modData["GunsOfTien_CleanUpQueue"]')
check('lifetime 0: nothing noted', q is None or q.tail < q.head)

print()
print('FAILED: ' + ', '.join(failures) if failures else 'all passed')
sys.exit(1 if failures else 0)
