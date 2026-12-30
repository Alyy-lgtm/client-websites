# A whole set, sounds, and pack

Detail for [docs/MAKE.md](../docs/MAKE.md#a-whole-set). The ready-made sets, the seventeen ui roles, the spec form and a worked spec, the `sounds` listing, and `pack` / sprites.

```
earshot make --set ui|game|arcade|film [-o FOLDER] [--theme NAME] [--format webm,mp3] [--sprite sprite] [--mono]
             [--lufs L] [--seed S]
earshot make --spec sounds.json [-o FOLDER] [--theme NAME] [--format ...] [--sprite ...]
```

```
$ earshot make --set ui -o public/sounds --format webm,mp3 --sprite sprite
17 sounds in public/sounds (webm, mp3), manifest.json
tap.{webm,mp3}: keyboard/mechanical (0.32 s, peak at 0.02 s, -18 LUFS, clean) [named]
hover.{webm,mp3}: hover/fingertip (0.34 s, peak at 0.07 s, -22 LUFS, clean) [named]
toggle_on.{webm,mp3}: toggle/key_down (0.24 s, peak at 0.03 s, -19 LUFS, clean) [named]
toggle_off.{webm,mp3}: toggle/key_up (0.21 s, peak at 0.04 s, -18 LUFS, clean) [named]
type.{webm,mp3}: type/mechanical (0.30 s, peak at 0.01 s, -19 LUFS, clean) [named]
back.{webm,mp3}: back/turn (0.51 s, peak at 0.05 s, -14 LUFS, clean) [named]
next.{webm,mp3}: next/page (0.54 s, peak at 0.33 s, -15 LUFS, clean) [named]
open.{webm,mp3}: open/drawer (0.68 s, peak at 0.39 s, -14 LUFS, clean) [named]
close.{webm,mp3}: close/drawer (0.73 s, peak at 0.48 s, -17 LUFS, clean) [named]
send.{webm,mp3}: send/swoosh (0.33 s, peak at 0.03 s, -21 LUFS, clean) [named]
receive.{webm,mp3}: receive/cork (0.41 s, peak at 0.03 s, -19 LUFS, clean) [named]
notify.{webm,mp3}: notify/knock (0.40 s, peak at 0.01 s, -18 LUFS, clean) [named]
success.{webm,mp3}: success/shutter (0.36 s, peak at 0.10 s, -15 LUFS, clean) [named]
complete.{webm,mp3}: complete/shutter (0.59 s, peak at 0.08 s, -14 LUFS, clean) [named]
warning.{webm,mp3}: warning/knock (0.48 s, peak at 0.01 s, -19 LUFS, clean) [named]
error.{webm,mp3}: error/knock (0.58 s, peak at 0.19 s, -18 LUFS, clean) [named]
delete.{webm,mp3}: delete/snip (0.66 s, peak at 0.39 s, -14 LUFS, clean) [named]
17 sounds in public/sounds\sprite.webm + sprite.mp3 (11.7 s, 101 kB, 183 kB), map sprite.json
```

Every sound of the `ui` set is a normal sound, a thing a hand does with an object, built from learned recordings
(`earshot/sounds/interface.py`); no note, no instrument, no synthesised tone. A row of pitched notes on a website
reads as a toy or a ringtone. The seventeen roles:

| role | design | made of |
|---|---|---|
| tap | `keyboard/mechanical` | the fullest key of a mechanical keyboard |
| hover | `hover/fingertip` | a fingertip touching a wooden table very lightly, no click (the quietest of the set) |
| toggle_on, toggle_off | `toggle/key_down`, `toggle/key_up` | the tap's key going down (bigger, darker) and coming back up (smaller, brighter): the two halves of one keystroke |
| type | `type/mechanical` | the tap's mechanical key pressed more softly |
| next, back | `next/page`, `back/turn` | a page flicked forward; the same turn darker and played the other way |
| open, close | `open/drawer`, `close/drawer` | a wooden drawer pulled out; another pushed shut, the end of its slide and the knock |
| send | `send/swoosh` | a thin stick swung fast through the air |
| receive | `receive/cork` | a small cork pulled out of a bottle, a short hollow plop |
| notify | `notify/knock` | two light knuckle knocks on hollow wood |
| success | `success/shutter` | a camera shutter fired, a quick two-part mechanical click |
| complete | `complete/shutter` | a bigger camera's shutter, a fuller and slower clack |
| warning | `warning/knock` | two firm, dull knocks on a door |
| error | `error/knock` | two heavy knocks on a door that fall: lower than the warning's, the second lower than the first |
| delete | `delete/snip` | one cut of a pair of scissors, the blades sliding shut and their snip |

A pair is two actions of one thing, so a listener tells them apart without seeing the name; a signal of two strikes
keeps them 90 to 180 ms apart, the second of a positive one brighter, of a negative one lower. Each design plays
fixed recordings of the learned store, so a set always sounds like the same objects. One other candidate per
rebuilt role takes it by name in a spec: `toggle/shutter_open` and `toggle/shutter_shut` (a film camera's shutter
opening and closing), `type/light`, `back/leaf` (a heavier page falling back), `close/door`, `complete/chop` (one
chop of a knife on a board), `error/chop`, `delete/sweep` (a stroke of a broom), `notify/pop`, `success/click`,
`toggle/rocker_on` and `toggle/rocker_off`. A request for one interface
job in words ("a success sound", "a notification", "like button tapped") gets the same design as the set, and a thing
of the world named in words ("a door closing", "a camera shutter") gets the recording of that thing, not the
interface sound made of it (`door/shut`, `camera/shutter`, not `close/door`, `success/shutter`). A like ("like
button tapped") gets `like/pop`, a small bright pop of the lips over a fingertip; a figure on an
instrument answers only when the words ask for music (an instrument, a chime, a jingle, a melody) or for chip sound,
or when a theme is named: a set with a theme plays the tonal figures (`success/rise`, `notify/pair` ...) in that
theme's voice, key and room.

**Several formats.** `--format webm,mp3` (a list or a comma string in a spec, in the MCP tool) writes every sound
once per format; `manifest.json` names each sound's `file` (the first format) and `files` (all), and the set's
`formats`. A sprite named without an extension, or with one of the set's formats, is written in each format, and
its map's `src` lists them in that order: a browser or howler.js plays the first it can. A loop is the exception:
in place of mp3 or m4a it is written once as flac (below).

**The ready-made sets** (`earshot.sounds.sets`; file name -> design):

| set | theme | sounds |
|---|---|---|
| `ui` | none | 17: tap, hover, toggle_on, toggle_off, type, back, next, open, close, send, receive, notify, success, complete, warning, error, delete (things a hand does, from recordings; with a theme: tonal figures in its voice) |
| `game` | tine | 22: menu_move, menu_select, menu_back, coin, pickup, gem, heal, power_up, power_down, level_up, checkpoint, secret, win, lose, jump, land, step, hit, hurt, explosion, splash, door |
| `arcade` | retro | 16 chip sounds: menu_move, menu_select, menu_back, coin, pickup, jump, laser, explosion, hurt, power_up, power_down, one_up, level_up, win, lose, text |
| `film` | none | 17: a product film's moves, arrivals, hits, builds and a logo ([Film and motion](../docs/MAKE.md#the-catalogue-family-by-family)) |

`earshot.sounds.sets.SETS` has the design of every name. The `game` set's jump, land, step, hit, hurt, explosion,
splash and door are still invented designs, which sound less real than the learned ones; for a game that wants them realistic, name the
learned ones in a spec (`step/floorboard`, `person/fall`, `punch/body`, `explosion/near`, `splash/plunge`,
`door/shut`).

**Levels in a set.** Every one-shot is made as a single `make` makes it (true peak -1 dBFS, a short one raised as in [make-make.md](make-make.md)) and then only turned down: by its loudest 50 ms none lies more than 2.5 dB over the quietest
(one quieter than -18 LUFS does not count), and a ready-made set's `quiet` names (`hover` in `ui`) sit 0.5 dB
under the quietest (`make.balance`). Gain only: nothing is folded or limited again, so a set's sounds are as full
as the same takes made alone. Loops, beds, pads and music, and every sound when the spec or `--lufs` gives a
loudness, are levelled by momentary-max loudness: the loudest allowed is `lufs` (default -16), and each sound sits
under it by its kind:

| kind | LU under the top | kind | LU under the top |
|---|---|---|---|
| boom, stinger | 0 | chime, rise, fall, zap, thud | -3 |
| hit | -1 | note, whoosh, voice | -5 |
| figure | -2 | object | -6 |
| pop | -7 | noise, music | -8 |
| click | -9 | tap, pad | -10 |
| tick, texture | -12 | bed | -14 |

A set's wav files are 16-bit; `--mono` leaves loops stereo. `manifest.json` in the folder lists every file with its
design, length, loudness, loop flag, pitch and whether its audit was clean. A sound asked for in words gets its
`not in this sound`, guess and `also` lines only where the pick is in doubt, so a set's answer stays short; the
result (`--json`) carries `also` and `not_in_sound` for every such sound.

**The spec** (a JSON file for `--spec`, or a dict for `make_set`; the MCP tool `make_set` takes `set`, `sounds`,
`theme`, `format` and `sprite`):

```json
{"set": "ui", "theme": {"base": "wood", "key": "D"}, "format": ["webm", "mp3"], "sprite": "sprite",
 "sounds": [{"name": "success", "want": "a happy two-note success chime", "dur": 0.5, "axes": {"bright": 0.2}},
            {"name": "coin", "want": "coin pickup", "n": 2},
            {"name": "rain", "sound": "rain/window", "dur": 12}]}
```

| key | meaning |
|---|---|
| `set` | start from a ready-made set; `sounds` then adds to it or replaces a sound of the same name |
| `theme` | a preset name or a theme dict (`base` + changes) |
| `format`, `out`, `mono`, `lufs`, `sprite` | file format(s) (a string, "webm,mp3" or a list), folder, mono, the loudest level, a sprite file name |
| `sounds[]` | each: `name` (the file name, required, unique) and `want` (words) and / or `sound` (an id), plus `pitch`, `dur`, `voice`, `material`, `seed`, `n`, `axes` ({axis: -1 .. 1}), `lufs` (this sound's own level), `events` (as `--events`), `loop` (false: an ambience once, as `--no-loop`) |

```
$ earshot make --spec spec.json -o myset
20 sounds in myset (webm, mp3), manifest.json
tap.{webm,mp3}: tap/tone (0.22 s, peak at 0.03 s, D6, marimba, -16 LUFS, clean) [named]
...
type.{webm,mp3}: tap/tone (0.23 s, peak at 0.04 s, D6, marimba, -16 LUFS, clean) [named]
  same design as tap: ask for a different one with "sound" (the nearest: tap/glass)
...
open.{webm,mp3}: open/lift (2.85 s, peak at 0.14 s, D4, marimba, -14 LUFS, clean) [named]
...
success.{webm,mp3}: success/rise (0.50 s, peak at 0.21 s, D4, marimba, -14 LUFS, clean) [success, chime]
coin_1.{webm,mp3}: coin/bright (2.02 s, peak at 0.09 s, D6, marimba, -14 LUFS, clean) [coin pickup]
coin_2.{webm,mp3}: coin/bright (1.80 s, peak at 0.09 s, D6, marimba, -14 LUFS, clean) [coin pickup]
rain.{webm,flac}: rain/window (12.00 s, peak at 8.98 s, -30 LUFS, seamless loop, clean) [named]
  a loop: flac instead of mp3, which leaves a gap at the seam
20 sounds in myset\sprite.webm + sprite.mp3 (38.6 s, 333 kB, 593 kB), map sprite.json
```

With a theme, the tonal `ui` set plays `tap/tone` for both tap and type, and the answer flags it: give `type` its own
`"sound"` in the spec when the two must differ.

With a theme named, `ui` is its tonal figures: the wood theme plays them on a marimba in D. A
loop in a set with several formats is written as flac in place of mp3 or m4a, once, and says so under its line; its
manifest `files` list what was written. The sprite still holds every sound in every sprite format: the loop plays
without a seam from the sprite's webm, and may not from its mp3.

Without `set`, only the listed sounds are made (a landing page's or a scene's own handful: the recipes below). An
entry's `events` and `loop` are the single call's `--events` and `--no-loop`: `{"name": "steps", "want":
"footsteps on wet pavement", "events": 4}` is played as `make("footsteps on wet pavement", events=4)` plays it:
`step/concrete (2.55 s, peak at 2.20 s, -18 LUFS, clean) [footsteps]`, `played: 4 events as a walk`, and `no
footsteps on wet pavement: step/concrete is the nearest surface`. `"loop": false` makes a bed once, with a fade in
and out. A count, a length and "no loop" said in the `want` do the same as in a single `make`.

Re-running a spec into the same folder rewrites its files and `manifest.json`; it does not delete the files of names
removed from the spec. An unknown field is an error that lists the fields. A design id of a set that this catalogue
does not have is left out and named on the last line.



```
earshot sounds [--search WORDS] [--domain ui|game|motion|ambience|music] [--kind KIND] [--family FAMILY] [--json]
```

```
$ earshot sounds
922 sounds in 384 families
success/rise                0.73 s  three quick rising notes, a short soft confirmation
success/fifth               0.69 s  two notes a fifth apart rising, an open clear signal
...

$ earshot sounds --search notification
20 sounds for 'notification'
notify/knock                0.55 s  two light knuckle knocks on hollow wood
notify/pop                  0.55 s  two soft pops of the lips, the second a little higher
notify/pair                 0.92 s  two notes falling by a major third, a gentle two-note call
notify/motif                1.06 s  three notes: up a fifth, then settling on the third, a small melodic call
...

$ earshot sounds --family step
17 sounds in 1 families
step/concrete               0.28 s  a hard shoe stepping on concrete
step/lawn                   0.67 s  a footstep on a grass lawn
step/pebbles                1.20 s  footsteps on gravel
step/heels                  0.47 s  a high-heeled shoe stepping on a hard floor
step/powder                 0.37 s  a footstep in fresh snow
step/tile                   0.51 s  hard shoes stepping on a tiled floor
step/twigs                  0.61 s  a footstep on dry twigs in a forest
step/floorboard             0.46 s  a footstep on an old wooden floor
step/mud                    0.66 s  a footstep in thick wet mud
step/puddle                 0.78 s  a footstep splashing in shallow water
step/leaves                 0.76 s  a footstep in dry fallen leaves
step/grass                  0.25 s  a soft crunchy footstep in dry grass
step/wood                   0.25 s  a footstep on a wooden floor, heel then toe
step/stone                  0.25 s  a hard footstep on stone, a sharp heel click
step/gravel                 0.25 s  a crunchy footstep on gravel
step/snow                   0.25 s  a crunchy squeaky footstep in snow
step/metal                  0.25 s  a heavy boot step on a metal floor
```

One line per design: id, usual length, the first of its descriptions, `(loop)` for a loop. The first eleven steps
are learned (`--json` shows the tag `real`); the last six are invented. `--search` ranks exactly as `make` would (top
20). `--json` adds every field of a design: kind, all descriptions (`says`), jobs (`uses`), tags, domains, default
pitch, the axes it reads, voice, material, loop, prior. The MCP tool without a filter answers with the families only.
Kinds: tap, click, tick, pop, note, chime, figure, hit, thud, whoosh, rise, fall, zap, boom, noise, texture, bed,
pad, stinger, voice, object, music.



```
earshot pack FILES... | FOLDER -o sprite.EXT [--gap 0.25] [--mono]
```

```
$ earshot make --set arcade -o assets/arcade --format ogg --sprite sprite.ogg
16 sounds in assets/arcade (ogg), manifest.json
...
16 sounds in assets/arcade\sprite.ogg (14.5 s, 114 kB), map sprite.json

$ earshot pack assets/arcade -o assets/arcade_all.webm
16 sounds in assets/arcade_all.webm (14.5 s, 152 kB), map arcade_all.json
```

`pack` lays sounds end to end in one file with `gap` seconds of silence between them (lossy codecs smear a little
in time; without a gap the tail of one sound leaks into the next) and writes the map next to it as
`<name>.json` in the format howler.js reads:

```json
{"src": ["arcade_all.webm"], "sprite": {"menu_move": [0, 192], "menu_select": [442, 264], "menu_back": [955, 243], ...}}
```

Each entry is `[offset_ms, duration_ms]`, and `[offset_ms, duration_ms, true]` for a loop; loops get four times the
gap. Given a folder with a `manifest.json` (a set made by `make`), it packs exactly the manifest's sounds in the
manifest's order and leaves out an earlier sprite (any file a sprite map in the folder names), as above: 16 sounds,
not the earlier `sprite.ogg` as a seventeenth. A folder without a manifest packs every audio file in it by name,
again leaving out sprites. `make --set ... --sprite` packs what it rendered, not the lossy files decoded again. In
Python: `from earshot.pack import pack; pack('assets/arcade', 'assets/arcade_all.webm')`, or a list of outputs
(`['sprite.webm', 'sprite.mp3']`) for the same sprite in several formats.
