"""Runs Post-93's real shared/GunsOfTienPost93/AN94.lua on Gunworks' real RateOfFire.lua in a real Lua (lupa), with
Gunworks' attack hook (Hooks/CustomSystemHooks.lua RAFattackHook) and its burst tick copied in, frames every 16 ms.

- Auto, trigger held: the second round follows the first at the 1800 rpm interval, every later one at 600; the
  second round adds no spread (both leave before the recoil); a new pull after a pause is fast again.
- Burst, trigger held: each burst's two rounds at 1800 rpm, the second without spread; bursts 500 ms apart.
- Single and another gun: untouched (600 rpm).

Setup once: py -m pip install --target tests/.lupa lupa      Run: py tests/an94_burst_test.py
Break (should print FAILED): py tests/an94_burst_test.py nowrap"""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parent
sys.path.insert(0, str(here / '.lupa'))
import lupa

ROF = None
for base in (Path('C:/Program Files (x86)/Steam/steamapps/workshop/content/108600'),
             Path.home() / 'Library/Application Support/Steam/steamapps/workshop/content/108600'):
    p = base / '3722064198/mods/Gunworks_gang_framework/42.13/media/lua/shared/WeaponSystems/Utils/RateOfFire.lua'
    if p.exists():
        ROF = p
AN94 = repo / 'Contents/mods/GoMExtensionGunsOfTienPost93/42/media/lua/shared/GunsOfTienPost93/AN94.lua'

HARNESS = r'''
now = 0
function getTimestampMs() return now end
Events = setmetatable({}, { __index = function() return { Add = function() end } end })
ScriptManager = { instance = { getItem = function() return nil end } }
ISReloadWeaponAction = { canShoot = function() return true end }
local modules = {}
local real_require = require
function require(name)
    if modules[name] then return modules[name] end
    return {}
end
modules["WeaponSystems/Utils/StatsFactory"] = { RegisterModifierLayer = function() end, Set = function() return {} end }
modules["GunsOfTien/HandMagazines"] = { mapOf = function() return {} end, register = function() end,
    props = function() return {} end }
modules["GunsOfTien/GoMReloads"] = { profile = function() return {} end }
modules["WeaponSystems/Utils/FoldingStock"] = { RegisterWeapon = function() end }
modules["WeaponSystems/Utils/CustomStatsAttachments"] = { RegisterMultipleParts = function() end }
modules["WeaponSystems/Utils/StatsFactory"].Adjust = function() return {} end
modules["WeaponSystems/Utils/Magazine"] = { RegisterWeaponWithProfile = function() end }
modules["WeaponSystems/Utils/Animations"] = { RegisterWeaponWithAnimatedParts = function() end }
modules["WeaponSystems/ReloadAnim/HandlerFactory"] = { RegisterWeapon = function() end }

local rof = loadfile(ROF_PATH)()
modules["WeaponSystems/Utils/RateOfFire"] = rof
rof.getMoodleSpreadMult = function() return 1 end
if not NOWRAP then loadfile(AN94_PATH)() end

local player = { getPlayerNum = function() return 0 end, getVariableBoolean = function() return false end,
    isDead = function() return false end, isAiming = function() return true end }
function getSpecificPlayer() return player end

local function gun(fullType, mode)
    local w = { spread = 0, mode = mode }
    function w:getFullType() return fullType end
    function w:getFireMode() return self.mode end
    function w:getAllWeaponParts() return nil end
    function w:getAmmoType() return { getItemKey = function() return nil end } end
    function w:setRangeFalloff() end
    function w:setProjectileSpread(v) self.spread = v end
    function w:isRackAfterShoot() return false end
    return w
end
rof.RegisterWeapon("Other.GUN", { rpm = 600, burstCount = 2, enableSpread = true, sustainedSpread = 0.2, maxSpread = 3 })

-- Gunworks' RAFattackHook (CustomSystemHooks.lua, 42.13) with the shot recorded instead of vanilla's attack
function run(fullType, mode, schedule)
    rof.lastFireTime = {}; rof.burstState = {}; rof.burstCooldown = {}; rof.spreadState = {}; rof.triggerLatched = {}
    local w = gun(fullType, mode)
    local shots = {}
    local function fire() shots[#shots + 1] = { t = now, spread = w.spread } end
    local function hook()
        local singleFire = w:getFireMode() == "RealSingle"
        if singleFire and rof.isTriggerLatched(player) then return end
        local canFire, intervalMs = rof.canFire(player, w)
        if not canFire then return end
        if singleFire then rof.latchTrigger(player) end
        rof.applySpreadOnShot(player, w, intervalMs)
        if w:getFireMode() == "RealBurst" then
            if rof.burstState[0] then return end
            if not rof.canStartBurst(player) then return end
            fire()
            rof.startBurst(player, w, intervalMs, function() fire() end, 0)
            return
        end
        fire()
    end
    for _, span in ipairs(schedule) do        -- { from, to } in ms: trigger held
        now = span[1]
        while now <= span[2] do
            hook()
            rof.burstTickHandler()
            now = now + 16
        end
    end
    return shots
end
'''


def main():
    nowrap = 'nowrap' in sys.argv[1:]
    L = lupa.LuaRuntime()
    L.execute('ROF_PATH = [[%s]]; AN94_PATH = [[%s]]; NOWRAP = %s' % (ROF, AN94, 'true' if nowrap else 'false'))
    L.execute(HARNESS)
    run = L.globals().run
    fails = []

    def shots(gun, mode, schedule):
        t = run(gun, mode, L.table_from([L.table_from(s) for s in schedule]))
        return [(t[i].t, round(t[i].spread, 3)) for i in range(1, len(t) + 1)]

    def check(name, cond, detail):
        print(('ok      ' if cond else 'FAILED  ') + name + ('' if cond else '  ' + str(detail)))
        if not cond:
            fails.append(name)

    a = shots('GunsOfTienPost93.AN94', 'RealAuto', [(0, 600), (1000, 1300)])
    gaps = [a[i + 1][0] - a[i][0] for i in range(len(a) - 1)]
    check('auto: second round at 1800 rpm', gaps[0] <= 48, a)
    check('auto: later rounds at 600 rpm', all(90 <= g <= 116 for g in gaps[1:5]), a)
    check('auto: the second round adds no spread', a[1][1] == a[0][1] and a[2][1] > a[1][1], a)
    second = [s for s in a if s[0] >= 1000]
    check('auto: a new pull is fast again', second[1][0] - second[0][0] <= 48, second)

    b = shots('GunsOfTienPost93.AN94', 'RealBurst', [(0, 1400)])
    check('burst: two rounds at 1800 rpm', b[1][0] - b[0][0] <= 48, b)
    check('burst: the next burst after the cooldown, fast again',
          len(b) >= 4 and b[2][0] - b[1][0] >= 500 and b[3][0] - b[2][0] <= 48, b)
    check('burst: the second round adds no spread', b[1][1] == b[0][1] and b[3][1] == b[2][1], b)

    o = shots('Other.GUN', 'RealAuto', [(0, 600)])
    check('another gun: 600 rpm throughout', o[1][0] - o[0][0] >= 96, o)
    s = shots('GunsOfTienPost93.AN94', 'RealSingle', [(0, 100)])
    check('single: one round a pull', len(s) == 1, s)

    print('\nFAILED: ' + ', '.join(fails) if fails else '\nall passed')
    sys.exit(1 if fails else 0)


main()
