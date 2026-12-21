"""Hot Brass casing audit: every round a gun can fire throws a casing of its own calibre (real Lua, lupa).

Why (two player reports): a round whose calibre Hot Brass has no casing for was mapped to another calibre's casing,
so the brass on the floor was named for the wrong round (6.8x51 as 7.62x51mm, picked up at Hot Brass - Ammo
Crafting's bench as .308, 2026-12-15; the Makarov's 9x18 as ".380 Casing", 2026-12-21). CLAUDE.md "Casings of our own".

Runs the real casing tables: both mods' server/.../HotBrass.lua and Guns of Marz's HotBrass/CustomParams.lua (later
files win, as in the game), against a mock Hot Brass. The rounds are every AmmoType both mods, Gunworks and GoM
register (registries.lua): any of them can sit in the chamber. For each round of ours (GunsOfTien.*,
GunsOfTienPost93.*):
  - it has a casing, the casing is an item (Hot Brass's or ours), and it is the round's own calibre: the name before
    `_Bullet` / `_Shell` against the casing's before `_Casing` / `_Hull` (22LR = 22, 127x55STs = 127x55, .308 =
    7.62x51, .223 = 5.56x45: the same case);
  - no key in our tables names a round that does not exist (a typo ejects nothing).
GoM's and Gunworks' rounds are listed as notes only (not ours to fix).

Run: py tests/casing_test.py      Break (should print FAILED): py tests/casing_test.py standin
"""
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parent
sys.path.insert(0, str(here / '.lupa'))
import lupa  # noqa: E402

W = None
for base in (Path('C:/Program Files (x86)/Steam/steamapps/workshop/content/108600'),
             Path.home() / 'Library/Application Support/Steam/steamapps/workshop/content/108600'):
    if (base / '3610677934').exists():
        W = base
HB = W / '3610677934/mods/Hot_Brass_Visible_Casing_Ejection_Framework/42.15/media'
GOM = W / '3722134990/mods/GunsOfMarz/42.16/media'
GW = W / '3722064198/mods/Gunworks_gang_framework/42.13/media'
MAIN = repo / 'Contents/mods/GoMExtensionGunsOfTien/42/media'
P93 = repo / 'Contents/mods/GoMExtensionGunsOfTienPost93/42/media'
OURS = ('GunsOfTien.', 'GunsOfTienPost93.')


def text(p):
    return p.read_bytes().decode('utf-8').replace('\r\n', '\n')


def items(root, module_default):
    """Module.Item for every item block under root/scripts."""
    out = set()
    for f in (root / 'scripts').rglob('*.txt'):
        module = module_default
        for line in text(f).split('\n'):
            m = re.match(r'\s*module\s+(\w+)', line)
            if m:
                module = m.group(1)
            m = re.match(r'\s*item\s+(\w+)', line)
            if m:
                out.add(module + '.' + m.group(1))
    return out


lua = lupa.LuaRuntime(unpack_returned_tuples=True)
lua.execute(r'''
casings, sounds, rounds = {}, {}, {}
local HB = {}
function HB.RegisterCasingToAmmo(t, c)
    if type(t) == "table" then for k, v in pairs(t) do casings[k] = v end else casings[t] = c end
end
function HB.RegisterItemSound(t, c)
    if type(t) == "table" then for k, v in pairs(t) do sounds[k] = v end else sounds[t] = c end
end
local noop = function() end
setmetatable(HB, { __index = function() return noop end })
function require(name)
    if name == "SpentCasingPhysics/Init" then return HB end
    error("no " .. name)
end
function getActivatedMods() return { contains = function() return true end } end
AmmoType = { register = function(id, key) rounds[key] = true return key end }
-- registries.lua also registers tags, body locations...: any other global answers anything
local stub = setmetatable({}, { __index = function(t) return function() return t end end,
                                __call = function(t) return t end })
setmetatable(_G, { __index = function() return stub end })
''')
run = lua.eval('function(s, n) local f, e = load(s, n) if not f then error(e) end f() end')

for reg in (GW / 'registries.lua', MAIN / 'registries.lua', P93 / 'registries.lua'):
    run(text(reg), str(reg))

main_hb = text(MAIN / 'lua/server/GunsOfTien/HotBrass.lua')
if 'standin' in sys.argv:
    main_hb = main_hb.replace('["GunsOfTien.9x18_Bullet"] = "GunsOfTien.9x18_Casing"',
                              '["GunsOfTien.9x18_Bullet"] = "HBVCEF.380_Casing"')
for name, src in (('GoM CustomParams', text(GOM / 'lua/server/MarzWeapons/HotBrass/CustomParams.lua')),
                  ('main HotBrass.lua', main_hb),
                  ('Post-93 HotBrass.lua', text(P93 / 'lua/server/GunsOfTienPost93/HotBrass.lua'))):
    run(src, name)

casings = dict(lua.globals().casings.items())
rounds = set(lua.globals().rounds.keys())
known = items(HB, 'HBVCEF') | items(MAIN, 'GunsOfTien') | items(P93, 'GunsOfTienPost93')

SAME = {'308': '762x51', '223': '556x45', '22LR': '22'}


def calibre(full, suffixes):
    name = full.split('.', 1)[1]
    m = re.match(r'(.+?)_(?:' + suffixes + r')(?:_|$)', name)
    if not m:
        return None
    c = m.group(1).replace('STs', '')
    return SAME.get(c, c)


fails, notes = [], []
for rnd in sorted(rounds):
    ours = rnd.startswith(OURS)
    out = fails if ours else notes
    casing = casings.get(rnd)
    if not casing:
        out.append(f'{rnd}: no casing (ejects nothing)')
        continue
    if casing not in known:
        out.append(f'{rnd}: casing {casing} is no item')
    if calibre(rnd, 'Bullet|Shell|Round') != calibre(casing, 'Casing|Hull'):
        out.append(f'{rnd}: throws {casing}, another calibre\'s casing')
for key in sorted(casings):
    if key.startswith(OURS) and key not in rounds:
        fails.append(f'{key}: in a casing table but no such round')

for n in notes:
    print('note (not ours):', n)
mine = [r for r in rounds if r.startswith(OURS)]
print(f'rounds {len(rounds)}, ours {len(mine)}')
for f in fails:
    print('FAIL', f)
print('FAILED' if fails else 'ok')
