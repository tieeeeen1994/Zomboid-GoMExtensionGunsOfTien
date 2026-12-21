"""Hot Brass - Ammo Crafting support (shared/GunsOfTien/HotBrassAmmoCrafting.lua and the generated rounds) in a real
Lua (lupa), against both mods' real HotBrass.lua casing tables and Hot Brass - Ammo Crafting's real scripts:

- With it on: every round of both mods has a recipe, either its own (its RecipeControl.lua) or ours, never both;
  each of ours is filled with the casing Hot Brass throws for that round, items that exist (its projectiles and
  primers, Hot Brass's casings, ours, vanilla's magnesium shavings), the round itself as output; the flechettes
  come back as single uses. Every recipe name has a placeholder and a translation.
- SS190 stays hidden while Post-93 is on (its own recipe covers it then).
- With it off: every recipe hidden.

Run: py tests/hbac_test.py      Break (should print FAILED): py tests/hbac_test.py nocasing
"""
import json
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
        W = base / '3610677934/mods'
HBAC = W / 'Hot_Brass_Ammo_Crafting/42.19/media'
HB = W / 'Hot_Brass_Visible_Casing_Ejection_Framework/42.15/media'
MAIN = repo / 'Contents/mods/GoMExtensionGunsOfTien/42/media'
P93 = repo / 'Contents/mods/GoMExtensionGunsOfTienPost93/42/media'
MODS = {'GoMExtensionGunsOfTien': MAIN, 'GoMExtensionGunsOfTienPost93': P93}


def script_items(*roots):
    found = set()
    for root in roots:
        for f in root.rglob('scripts/**/*.txt'):
            t = f.read_text(encoding='utf-8', errors='replace')
            module = None
            for m in re.finditer(r'^\s*module\s+(\S+)|^\s*item\s+(\S+)', t, re.M):
                if m.group(1):
                    module = m.group(1)
                else:
                    found.add(f'{module}.{m.group(2)}')
    return found


ITEMS = script_items(HBAC, HB, MAIN, P93) | {'Base.MagnesiumShavings', 'Base.GunPowder'}

# every round of both mods (an AmmoType line in an item named *_Bullet* / *_Shell*)
ROUNDS = {}
for mod, root in MODS.items():
    for f in root.rglob('scripts/**/*.txt'):
        t = f.read_text(encoding='utf-8')
        module = re.search(r'module\s+(\S+)', t).group(1)
        for m in re.finditer(r'item (\S+)\s*\{(.*?)\}', t, re.S):
            if re.search(r'_(Bullet|Shell)', m.group(1)) and re.search(r'^\s*AmmoType\s*=', m.group(2), re.M):
                ROUNDS[f'{module}.{m.group(1)}'] = mod

# Hot Brass - Ammo Crafting's own recipes for our rounds: { round -> mod id it needs }
control = (HBAC / 'lua/shared/SpentCasingPhysicsAmmoCraft/RecipeControl.lua').read_text(encoding='utf-8')
OWN = {}
for part in control.split('modID = "')[1:]:
    for ammo in re.findall(r'ammo\s*=\s*"([^"]+)",\s*recipeType\s*=\s*"make"', part):
        OWN[ammo] = part.split('"')[0]

PLACEHOLDERS = set()
TRANSLATED = set()
for root in (MAIN, P93):
    PLACEHOLDERS |= set(re.findall(r'craftRecipe (\S+)', (root / f'scripts/{"GunsOfTien" if root is MAIN else "GunsOfTienPost93"}/recipes_hbac.txt').read_text(encoding='utf-8')))
    TRANSLATED |= set(json.load(open(root / 'lua/shared/Translate/EN/Recipes.json', encoding='utf-8')))

HARNESS = r'''
local active, loads, hidden, handlers = {}, {}, {}, {}
local casings = {}
SpentCasing = {
    AMMO_TO_CASING = casings,
    RegisterCasingToAmmo = function(t) for k, v in pairs(t) do casings[k] = v end end,
}
setmetatable(SpentCasing, { __index = function() return function() end end })
package.preload["SpentCasingPhysics/Init"] = function() return SpentCasing end
Events = setmetatable({}, { __index = function(_, k)
    return { Add = function(fn) handlers[k] = handlers[k] or {}; table.insert(handlers[k], fn) end } end })
function getActivatedMods() return { contains = function(_, id) return active[id] == true end } end
ItemType = { DRAINABLE = "drainable" }
local drainables = { ["GunsOfTien.Flechettes"] = true }
function getScriptManager() return { getItem = function(_, t) return { getItemType = function()
    return drainables[t] and "drainable" or "normal" end } end } end
local function recipe(name)
    return { getInputs = function() return { clear = function() end } end,
             getOutputs = function() return { clear = function() end } end,
             Load = function(_, n, text) loads[n] = text end }
end
ScriptManager = { instance = { getCraftRecipe = function(_, n) return recipe(n) end } }
function GunsOfTien_HideAmmoMakerRecipe(n) hidden[n] = true end
function print() end
function setup(mods)
    for k in pairs(active) do active[k] = nil end
    for k in pairs(loads) do loads[k] = nil end
    for k in pairs(hidden) do hidden[k] = nil end
    for _, id in ipairs(mods) do active[id] = true end
end
function fire() for _, fn in ipairs(handlers.OnInitGlobalModData) do fn() end end
function state() return loads, hidden end
function dropCasing(round) casings[round] = nil end
'''

lua = lupa.LuaRuntime()
lua.execute(HARNESS)
lua.execute(f'package.path = "{(MAIN / "lua/shared").as_posix()}/?.lua;" .. package.path')
setup = lua.globals().setup
setup(lua.table('HBVCEFb42'))


# the casing tables, as Hot Brass fills them (both mods' HotBrass.lua, then Hot Brass's own vanilla table)
for f in (MAIN / 'lua/server/GunsOfTien/HotBrass.lua', P93 / 'lua/server/GunsOfTienPost93/HotBrass.lua'):
    lua.execute(f.read_text(encoding='utf-8'))
lua.execute('require "GunsOfTien/HotBrassAmmoCrafting"')
for f in (MAIN / 'lua/shared/GunsOfTien/HotBrassAmmoCraftingRounds.lua',
          P93 / 'lua/shared/GunsOfTienPost93/HotBrassAmmoCrafting.lua'):
    lua.execute(f.read_text(encoding='utf-8'))
if 'nocasing' in sys.argv:
    lua.globals().dropCasing('GunsOfTienPost93.68x51_Bullet')

ours = dict(lua.eval('GunsOfTien_HotBrassAmmoCrafting.rounds').items())
names = lua.eval('GunsOfTien_HotBrassAmmoCrafting.RecipeNames')
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def scenario(mods):
    setup(lua.table(*mods))
    lua.globals().fire()
    loads, hidden = lua.globals().state()
    return dict(loads.items()), dict(hidden.items())


# 1. with Hot Brass - Ammo Crafting and both mods
loads, hidden = scenario(['HBVCEFb42', 'HBAmmoCraft', 'GoMExtensionGunsOfTien', 'GoMExtensionGunsOfTienPost93'])
for rnd, mod in ROUNDS.items():
    own = OWN.get(rnd) in ('GoMExtensionGunsOfTien', 'GoMExtensionGunsOfTienPost93')
    make, dis = names(rnd)
    filled = make in loads
    check(own != filled, f'{rnd}: {"two recipes" if own and filled else "no recipe"}')
    if rnd in ours:
        check(make in PLACEHOLDERS and dis in PLACEHOLDERS, f'{rnd}: no placeholder')
        check(make in TRANSLATED and dis in TRANSLATED, f'{rnd}: no translation')
    if not filled:
        continue
    for text in (loads[make], loads[dis]):
        check(text.count('{') == text.count('}'), f'{rnd}: braces')
        for item in re.findall(r'item \d+ \[([^\]]+)\]', text):
            for t in item.split(';'):
                check(t.startswith('base:') or t in ITEMS, f'{rnd}: unknown item {t}')
        for t in re.findall(r'item \d+ ([A-Za-z0-9_]+\.[A-Za-z0-9_]+)', text):
            check(t in ITEMS, f'{rnd}: unknown output {t}')
    check(re.search(r'outputs \{\s*item 1 ' + re.escape(rnd) + r',', loads[make]), f'{rnd}: Make output')
    check(re.search(r'item 1 \[' + re.escape(rnd) + r'\] mode:destroy', loads[dis]), f'{rnd}: Disassemble input')
flech = loads.get(names('GunsOfTien.12Gauge_Shell_Flechette')[1], '')
check('item 10 GunsOfTien.Flechettes flags[HasOneUse]' in flech, 'flechettes not single uses')
check('item 10 [GunsOfTien.Flechettes]' in loads.get(names('GunsOfTien.12Gauge_Shell_Flechette')[0], ''), 'flechette shell')
m7 = loads.get(names('GunsOfTienPost93.68x51_Bullet')[0], '')
check('[GunsOfTienPost93.68x51_Casing]' in m7, '6.8x51 not from the casing the M7 throws')

# 2. main mod alone: SS190 is ours then
loads, hidden = scenario(['HBVCEFb42', 'HBAmmoCraft', 'GoMExtensionGunsOfTien'])
check(names('GunsOfTienPost93.57x28_Bullet')[0] in loads, 'SS190 missing without Post-93')

# 3. without it: everything hidden
loads, hidden = scenario(['HBVCEFb42', 'GoMExtensionGunsOfTien', 'GoMExtensionGunsOfTienPost93'])
check(not loads, 'filled without Hot Brass - Ammo Crafting')
check(all(names(r)[0] in hidden and names(r)[1] in hidden for r in ours), 'not hidden without it')

print(f'rounds {len(ROUNDS)}, its own {sum(1 for r in ROUNDS if r in OWN)}, ours {len(ours)}')
for f in fails:
    print(f)
print('FAILED' if fails else 'ok')
sys.exit(1 if fails else 0)
