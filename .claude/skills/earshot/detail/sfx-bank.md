# SFX bank — detail

## Files

`earshot/forge/bank/*.json` (package data): forge file 275 KB, 64 KB gzipped; the 0.4 file 70 KB; the fit file 0.5 MB. 252 sounds in total; `earshot doctor` reports the version and the counts.

| file | version | entries | what |
|---|---|---|---|
| `forge_v2.json` | `forge_v2r6` | 183 | every delivered forge v2 final (34 categories, 4–6 named members each) |
| `forge04.json` | `forge04r1` | 51 | the 0.4 recipe members |
| `fit.json` | `fit1` | 15 | recipes fitted from CC0 recordings (`fit/<role>/<name>`) |
| `pluck.json` | `pluck1` | 3 | the tuned kalimba voices (`pluck/kalimba`, `pluck/kalimba_soft`, `pluck/kalimba_ring`) |

`bank.VERSION` joins the file versions (`forge_v2r6+forge04r1+fit1+pluck1`: forge_v2 first, the other forge files, then by name). Extra bank files load from `EARSHOT_BANK` (paths joined by the OS path separator, `os.pathsep`: `;` on Windows, `:` elsewhere; a missing or unreadable file is an error that names it).

Ids are `<category>/<member>`. The category is the public name; a user never needs the recipe module behind it (for example `typing_key` renders with `recipes/keypress.py`, `pro_pop` with `pop.render_v2`, `pro_typing_run` with `typing.render_run`).

## Faithful build

An entry is the final's schema-2 render block (`earshot.forge.schema`): recipe module, render function, member, the complete parameters at full precision, seed, peak and palette gain. The build re-renders every pick and compares it with its delivered WAV; one pick off by more than one 24-bit step (1e-6) and nothing is written:

```bash
python -m earshot.forge.bank build out/forge_v2/*/final -o earshot/forge/bank/forge_v2.json   # 183 / 183 within 1.2e-7
python -m earshot.forge.bank build --pluck -o earshot/forge/bank/pluck.json
python -m earshot.forge.bank build --forge04 -o earshot/forge/bank/forge04.json   # the 0.4 members, from the recipes
python -m earshot.forge.bank check [IDS ...]          # re-render against the stored fingerprints: 252 / 252
```

The forge's seed banks (`earshot/forge/seeds/`) are search starting points, not this: rounded parameters without their render function. Re-rendered from them, 34 of 94 checked finals come out as different sounds.

## Meta

Each entry stores, measured on its render at −1 dBFS: `dur_s`, `onset_s` (the 1 ms envelope's first point within 30 dB of its maximum), `peak_s` (the loudest 5 ms, 1 ms hop), `end_s` (the last 5 ms within 50 dB of the loudest), `attack_ms`, `centroid_hz`, `lufs_m_max`, `channels`, and a fingerprint (50 ms RMS frames in dB re the loudest, to where the sound stays 60 dB down). A re-render on another machine is checked against it: length exact, peak within 5 ms, envelope within 0.5 dB (`bank.check`, `tests/test_bank.py`). On the build machine every entry re-renders bit-exactly. Bit-exactness does not hold across platforms (numpy, scipy, numba versions can differ by tiny amounts), which is why entries carry fingerprints with tolerances instead of hashes.

## Categories

`earshot sfx list` has every member; `kinds` = the cue kinds / kit roles a category serves.

| category | kinds | for |
|---|---|---|
| click, pro_click | click, tick.crisp | cursor presses; bright designed UI ticks |
| hover_tick, pro_hover_tick | tick, tick.crisp | hover, rows passing, cursor blinks, counters |
| tap, pro_tap | tock, land.light, click, tick | taps and touches on a surface; the soft thump of a touch |
| toggle | snap, click | switches and lock-ins (press + latch) |
| pop, pro_pop, pro_pop_in | pop, land, snap | bubble pops; tonal pops; an element popping in (round low thump) |
| notify, pro_notify | bell, hit, text, click.confirm | struck bell chimes A4–E6; short clean dings a semitone apart |
| shimmer, pro_shimmer | shimmer | chimes ringing out, granular sparkle |
| whoosh_fast, whoosh_big, pro_whoosh_big | whoosh.short, whoosh.long, suck, swell | fast passes; big air transitions; the designed low sub swell |
| swish, swipe | whoosh.short | thin flicks and text slides; cloth and paper swipes |
| riser, pro_riser, downlifter | riser, drop | builds into a cut (forge_v2's stop on their loudest sample; 0.4's riser members peak and then fall, so a kit aligns them on `peak`); energy falling away |
| pro_zip | zip | tonal sweeps across a cut (up / up_hi / arc rise in pitch) |
| impact, pro_impact | hit, land | a cinematic hit (3–6 s tails); a designed gated sub impact (0.7–1.3 s) |
| sub_drop, pro_sub_drop | drop | weight under a hit; the designed drop that blooms after the cut |
| logo_sting, pro_logo_sting | sting | composite logo reveals; launch gestures onto a tone |
| glitch, pro_glitch | glitch | glitch transitions; a designed stutter ending on the cut |
| typing_key, pro_typing_key, pro_typing_run | key, key.space, key.return, key.run | mechanical keys; designed key ticks; a whole run |
| pluck | bell, text, hit | a kalimba tine: tuned notes (native C5) |
| fit | the role in the id, plus its `kinds` | recordings fitted as code: clicks, a tick, pops, light touches, keys, a space bar, a snap, a bell, a whoosh, a knock |
| ui_pop (0.4) | pop, land.light | soft rounded mid pops: chips, bubbles, rows arriving |
| knock (0.4) | tock, land.light | mid-band wood and plastic knocks |
| cut_hit (0.4) | hit, drop, land | a short sub hit with a kick, or a short punchy hit, on a cut |
| mallet (0.4) | bell, text | short gated mallet notes (glockenspiel, celesta, marimba), a soft pluck, chime runs |
| drip (0.4) | pop | water drops: a bubble whose pitch rises |
| shutter (0.4) | snap, click | camera shutters: a two-stage mechanical click for snap zooms and whip-cuts |
| reverse_swell (0.4) | swell | reverse cymbals and swells that peak just after a cut (at most one a film) |
