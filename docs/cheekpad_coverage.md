# Cheek pads and risers: coverage (2026-12-10; checks done the same day)

User, 2026-12-10: "we need to cover all guns in their reality that they support cheek pads or risers. Some are
already integrated like the PS90, so they get a bonus off of that, or bake it into the base stats." Every cheek part
needs a screwdriver (one part type, `Cheekpad`; TODO.md "Cheek pads").

Checked 2026-12-10: stock toggles from GoM's `Registries/Stocks.lua` and our FoldingStock registrations, real parts
by web search (sources in the rows). Each model still gets its own reference photos before it is built. Guns not listed take none: pistols, machine pistols, SMGs and
carbines with folding, wire, tube or skeleton stocks, bullpups without a comb, launchers, belt-fed MGs.

## Kinds of part

| Part | Real thing | Fits |
|---|---|---|
| Leather Cheek Pad | lace-on / strap-on leather pad (the M1C / M1D Garand's, the M21's; no source shows one issued with the Mosin's 91/30 PU, searched 2026-12-11), with foam inserts for height; universal Velcro / strap pads (Bradley) mount "to any rifle stock" | any solid rifle or shotgun stock with a comb: wood, fixed synthetic, the fixed AKs, RPK / RPD |
| AR Cheek Riser | Magpul MOE / CTR riser, snapped onto the stock | AR-15 A1 / A2 fixed stocks (the CAR / M4 stocks too in reality; left out, see "None") |
| AUG Cheek Riser | Tact-Wrap's Cordura cheek rest made for the AUG stock only (tactwrap.com "Steyr AUG Cheekrest"); Steyr made a CQC cheek rest that was never sold, and owners build their own with a case deflector (ar15.com "AUG / MSAR Cheek Rest w/ Case Deflector project"); Heresy Design lists cheek risers among AUG mods. A first search found none (user, 2026-12-10: "AUG have cheek risers") | the AUG family: AUG (main), AUG A3, AUG Para, AUG HBAR |
| P90 Cheek Riser | aftermarket riser on the factory P90 / PS90 stock: Haga Defense Gen 4 (fnspecialties.com "PS90 Cheek Riser", fits PS90 and P90, factory attachment points, ~1 in), Tact-Wrap's P90 / PS90 cheek rest. The plain P90 stock has none (user, 2026-12-11: "p90 tr and ps90 doesn't have the same stock") | P90 TR (Post-93; the PS90 model's riser drawn as a part). Not the main mod's P90: no such part before July 1993 |
| HK Cheek Piece | HK's clip-on cheek piece for its fixed stocks, held by the stock's push-pin bushings (hkparts.net "AC Unity HK cheek piece", robertrtg.com "HK cheek piece": G3, HK91, PTR91, HK33, HK94, MP5) | HK fixed stocks: MP5A2, G3 |

Dropped: a separate AK riser. Magpul's AK riser (0.25 / 0.5 / 0.75 in) clips only onto Magpul's own MOE AK and
Zhukov-S stocks, which no AK here has (GoM's AK-47 wood, AK-74 standard stock); the fixed AKs take the leather pad.

## Integrated (built into the stock): no part, the same bonus (see "Stats")

| Gun | Mod | Real feature |
|---|---|---|
| PS90 | P93 | our PS90 uses the stock with the cheek riser (user, 2026-12-11; CLAUDE.md "PS90 Carbine", build_ps90.py; the user's first example) |
| PSG-1 | GoM | adjustable comb |
| SVU | GoT | fixed cheek rest on the receiver cover, wood on Kuzmin's SVU-A (references/svu/SOURCES.txt); build_svu.py models it. Listed under None until 2026-12-13 (user: "shouldn't SVU also get this?") |
| SV-98 | P93 | adjustable cheek piece |
| Mk 14 EBR | P93 | adjustable cheek piece on the Sage stock |
| MDRx .223, .308 | P93 | the cheek riser on the butt (build_mdr.py models it; first listed under None) |

Checked against our models (user, 2026-12-11: "I don't think the Scars have pads in our models"): the SCAR-L / H
(folding stocks, no riser modelled) and GoM's SVD (a plain thumbhole stock: its real detachable cheek rest is not
modelled) take neither a part nor the bonus. A real SVD cheek rest part is possible later (the thumbhole stock's
upper bar needs its own wrap).


## Leather Cheek Pad

| Guns | Mod | Notes |
|---|---|---|
| Mosin-Nagant | GoM | the M1D-style lace-on pad (first model, docs/cheekpad_mosin_review.jpg); not on the Obrez or a sawn-off stock |
| M24, Remington 700, Model 70, M1903 | GoM | bolt rifles; the M24's stock has no riser of its own |
| M1 Garand, M14 | GoM | M1C / M1D pad, M21 pad |
| SKS, Mini-14, Camp Carbine, AC-556 | GoM / GoT | fixed stocks (our AC-556 is the fixed-stock model: no stock toggle) |
| FAL | GoM | fixed stock (GoM registers no stock toggle) |
| W1894, M1895, W1873, W1873 Carbine | GoM | lever guns: leather buttstock pads with shell loops exist |
| Remington 870, Mossberg 590, Trench Gun | GoM | fixed-stock pumps (GoM registers no stock toggle) |
| Double Barrel, Stevens 555, TOZ-34 | GoM | comb pads; not with the sawn-off stock |
| RPD, RPK, RPK-74 | GoT | wooden stocks; nothing made for them, the universal pad straps on |
| AK-47, AK-74 | GoM | fixed stocks (GoM registers no stock toggle for them) |
| SV-99 | P93 | two-part wooden stock (biathlon BI-7 base; modernfirearms.net); no cheek piece of its own found |

## AR Cheek Riser

| Guns | Mod | Notes |
|---|---|---|
| M16A1, M16A2, M16A2 M203, M16A3, AR-15 | GoM | A1 / A2 fixed stocks |
| SR-25, Mk 11 | GoT / P93 | A2 fixed stocks |

## AUG Cheek Riser

| Guns | Mod | Notes |
|---|---|---|
| AUG (main), AUG A3, AUG Para, AUG HBAR | GoT / P93 | user's example (screwdriver) |

## HK Cheek Piece

| Guns | Mod | Notes |
|---|---|---|
| MP5A2 | GoM | fixed A2 stock (user, 2026-12-10: "MP5A2 could probably?") |
| G3 | GoM | fixed stock (no stock toggle) |

## None (checked)

| Gun | Why |
|---|---|
| FNC, Galil SAR / ARM, Saiga-12K | folding stocks (FoldingStock toggles) |
| CAR-15, XM177, M4A1, Colt 635, HK416, HK417, HK417S, MP5, MP5SD | collapsible stocks (GoM's Stocks.lua / our FoldingStock toggles; GoM's MP5SD is the SD3 style). Real AR risers fit them, but none for now (user, 2026-12-11: "let's make all collapsible stocks not have pads for now"; until then planned as a second batch) |
| VSK-94 | fixed polymer thumbhole stock joined to the grip (weaponsystems.net, rambler.ru); nothing made for it |
| P90 (main mod) | smooth factory stock; the risers made for it are modern (see "P90 Cheek Riser") |
| BAR, M60, AA-12, Benelli M4, Double Deuce, Thompson, PPSh-41, M249, PKM, ASh-12 | fixed or skeleton stocks that rarely or never wear one (SMGs, belt-feds, shotguns without optics); proposed none 2026-12-10, the user added only the MP5A2 |

## Stats (decided: user, 2026-12-11, "let's go with your suggestion"; numbers still to check)

Only while a magnified optic is fitted (`getWeaponPart("Scope")` with magnification), as a real riser lifts the eye
to the scope: Aiming Time -5, Hit Chance +3%. Without one: looks only. Integrated guns get the same bonus from a
small modifier layer of ours (gun listed as integrated), not baked into the base stats: baking it in would give it
without a scope too, and a fitted pad and an integrated rest should read the same. The way is decided (scope-only,
integrated through our layer); the -5 / +3% still to check against GoM's foregrip / stock numbers before locking.

## One design per family (user, 2026-12-11)

User: "let's just invent a different stock for each gun rather than just one stock for everything like how we did
the muzzle devices ... but of course each pad or riser should share with some guns. maybe if it's close to the
family." So the Leather Cheek Pad rows above are split into designs, each its own item, modelled per gun:

| Item | Look | Guns |
|---|---|---|
| Lace-On Leather Cheek Pad | the M1D pad: molded panel, grommets, open laced gap (built on the Mosin) | Mosin, M1 Garand, M1903, M14, SKS |
| Universal Cheek Pad (2026-12-13, build_universal_pad.py; replaces the parked AR riser) | adjustable saddle on two side plates, star knobs (the user's picture) | M16A1, M16A2 / A3, M16A2 M203, AR-15, SR-25, Mk 11; beside their own pads MP5A2, G3, the AUGs |
| Nylon Cheek Rest (rebuilt 2026-12-13, build_nylon_rest.py) | laced Cordura sleeve, webbing edges, Velcro panels, a foam roll on the comb | Mini-14, AC-556, Camp Carbine, FAL |
| UP-1 Cheek Riser | the real Russian УП-1: polymer bar on the comb, steel I-plate screwed to the stock's left side, height slot (replaced the invented strap-on riser: a real AK part was found, references/cheekpad_strap/) | AK-47, AK-74, RPK, RPK-74, RPD |

Cartridge Holder (2026-12-13): not a cheek pad, GoM's shell holder with the rifle's own rounds for the M24, Remington 700,
Model 70, M1903, Mosin, W1894, M1895 and W1873 (CLAUDE.md "Cartridge Holder"). The W1873 Short Carbine gets nothing
(user, 2026-12-13: "carbine gets no pads and no slots").

Shell Holder Cheek Pad dropped 2026-12-12 (user: "shell holder is good enough. let's remove our version and
just reuse GoM's shell holder"): Guns of Marz's Shellholder (Recoil Delay x0.6) already sits on the buttstock of
the Double Barrel, Stevens 555 and TOZ-34. Leather Cartridge Cuff dropped the same day (it read as a shell holder;
user: "These are rifles. It does not make sense it have shell holders on rifles"): the W1894, M1895, W1873, W1873
Carbine, Model 70 and Remington 700 have no cheek pad for now (TODO.md). SV-99 dropped: its thumbhole stock leaves no closed section for a wrap-on pad. Stats the same for every design.

Built and wired 2026-12-11 (items in gen_scripts.py CHEEKPADS): Leather_Cheek_Pad ("Lace-On Leather Cheek Pad"),
UP1_Cheek_Riser, Nylon_Cheek_Rest,
AR_Cheek_Riser (parked 2026-12-12, TODO.md; "A2 Stock Cheek Riser": M16A1, M16A2 and M16A3 (one model), M16A2 M203, AR-15, SR-25, Mk 11),
HK_Cheek_Piece, P90_Cheek_Riser, AUG_Cheek_Rest. Reworked in review 2026-12-12 as moulded shells (build_cheekpads.py
hk_shell): the HK piece after photos 03, 14, 16 (window over the sling slot); the P90 riser after Haga's Gen 4
(ps90_p90_cheek_riser_haga/02-08: a cap on the butt top, M-LOK slot, two screws; centred and 18 mm up at the user's
request); the AUG riser after the user's CoD screenshot (raised rear, scoop to a tapered tongue, side panel with two
knobs, black polymer; Tact-Wrap's Cordura rest dropped: "that's not how an AUG riser looks like"). Riser references:
references/cheekpad_risers/search/.
