# Make detail

## How to ask

Name the thing, the job or the sound first; then feelings, material and numbers.

| the words | what they do | example |
|---|---|---|
| the thing, the job or the sound | choose the design: things ("a light switch", "a cork"), jobs ("success", "coin pickup", "toggle") and sounds ("chime", "whoosh", "rain") | `"a notification"` -> `notify/knock` |
| feelings | offsets on eight shared axes: bright, hard, ring, size, space, width, energy, motion | `"a much bigger, darker whoosh"`: size +0.84, bright -0.6 |
| negation, comparison | "not harsh", "not too loud", "the opposite of a success sound", "like a ..." | `"the opposite of a success sound"` -> `error/knock` |
| a surface or a place | what follows "on" or "in" is where the sound happens; a surface it lacks gets the nearest and says so | `"rain on a tarp"` -> `rain/tent`, "the nearest surface" |
| one event or the action | a plural, an action word, a count or a length plays the action a person performs; a singular or "a single" one event | `"footsteps on gravel"` (a walk), `"a footstep on gravel"` (one step), `"three knocks"` |
| voice | the instrument that plays a tonal sound, when the words ask for music | `"a notification on a harp"`, `"a kalimba note in E"` |
| material | picks the voice of a tonal sound (wooden: a marimba) and steers the ranking; "8-bit", "retro", "chiptune" allow only chip sound | `"8-bit coin pickup"` -> `coin/chip` |
| numbers | length, gap, pitch, key, how many takes, how many events | `"400 ms"`, `"200 ms apart"`, `"in D minor"`, `"three variations"` |
| loop or not | ambience loops by default; "no loop" or `--no-loop` renders it once with fades | `"rain on a tent, no loop"` |

The moment may follow the sound ("a soft thump when the pricing card settles"); words for the place or the product ("in my running app, a success sound") choose nothing. A request in German is read through a table of common sound words ("Regen auf Holz" as rain on wood); other languages get "write it in English". Options win over the words: `--pitch`, `--dur`, `--voice`, `--events`, `--lufs` and the axes `--bright` ... `--motion` (each -1 to 1), and `--sound ID` takes a design by name. To steer, ask again with adjectives ("softer", "drier", "longer") rather than browsing.

## The catalogue

`earshot sounds` lists every design (`--search`, `--domain`, `--family` narrow it). Ids are `family/name`: what the sound is, then its character.

| group | designs | how it is made | examples |
|---|---|---|---|
| learned things | 309 | learned from 692 recordings in the public domain: footsteps, doors, switches, keyboards, glass, water, animals, people without words, street, house and kitchen sounds | `step/pebbles`, `door/shut`, `switch/lamp`, `camera/shutter`, `dog/bark`, `rocket/launch` |
| interface | 29 | things a hand does, built from those recordings: a key going down and coming up, a page, a drawer, a cork, knocks, a camera shutter, scissors | `toggle/key_down`, `next/page`, `notify/knock`, `success/shutter`, `delete/snip` |
| interface and game figures | 45 (and 3 ticks) | notes in time on a real instrument (a marimba by default); for interfaces only when the words ask for music or a theme is named | `success/rise`, `coin/bright`, `level_up/fanfare`, `logo/bloom` |
| ambience | 43 | 25 learned from recordings of real places and textures, 18 from rules | `fire/camp`, `waves/sand`, `rain/tin_roof`, `cafe/busy`; `rain/window`, `forest/morning` |
| film and motion | 69 | 55 built from learned recordings as motion films use them (small real actions cut short: a door falling shut, a heavy bag dropped, a stick swung, a breath of air; hits, whooshes and risers); 14 small ones invented | `thump/door`, `title/bag`, `logo/bag`, `whoosh/sweep`, `rise/breath` |
| drums | 40 | 33 played from recorded strokes in the public domain (the acoustic kit and hand percussion); 7 invented | `kick/soft`, `snare/tight`, `conga/muted`; `kick/electro` |
| chip | 24 | the channels of 8-bit consoles; only when asked for | `coin/chip`, `jump/chip`, `laser/chip` |
| action and objects | 83 | invented from physics | `jump/soft`, `hit/punch`, `coin/drop`, `bell/desk` |
| notes and synthesizer | 51 and 14 | real instruments learned note by note, struck and string models, synth patches | `note/kalimba`, `pad/warm` |
| music loops | 3 | short beds for a game menu or a demo; earshot does not make music | `bed/warm`, `bed/playful`, `bed/8bit` |
| bank | 209 | the film sound bank, stored as code | `whoosh_fast/crisp`, `riser/tension` |

When a learned design and an invented one answer the same request, the learned one wins. When the two are the same thing (`knock/door` and `door/knock`: 34 such pairs), a request that names the thing gets the learned one, and the invented one is still there by its id.

## Learned sounds

A learned design is not a recording that is played back. earshot keeps each recording as numbers (the level of 56 bands every 2 ms, how tonal each band is, the stereo image) and renders a new take from them with fresh noise and the request's controls. Seeds 0, 1, 2 walk through a design's recordings, the fullest clean one first. A thing a person does several times in a row (a walk, a knock, typing, coins) is played as that action when the words ask for it. Every recording is credited in a `CREDITS.md` next to its numbers.

How each engine works (learned sounds, stitched beds, real instruments, performances, drums, chip, rooms): [docs/MAKE.md](../docs/MAKE.md#the-engines).

## Examples

The footstep example is in the README. Two more:

```
$ earshot make "a soft success sound for a finance app" -o success.ogg
success.ogg: success/shutter (0.36 s, peak at 0.10 s, -15 LUFS, clean) [success]
also: complete/shutter, success/click, complete/chop

$ earshot make "a campfire" -o fire.ogg --dur 24
fire.ogg: fire/camp (24.00 s, peak at 19.96 s, -22 LUFS, seamless loop, clean) [campfire]
also: fire/large, fire/small, fire/whoosh
```

The first line of each file is the result: the design chosen, the length, where the loudest moment is (`peak at`), the loudness, `seamless loop` for a loop, `clean` or what the check found, and the words that decided. `also` gives three alternatives, to be taken with `--sound ID`. A request that names something the catalogue does not have still gets a file, and the answer says so: `earshot makes no fire alarm; timer/done is only the nearest sound it has`, with three starting points and the `earshot build` line that builds it. Lines such as `not followed`, `not in this sound` and `not understood` name what the request asked that this sound does not do.

## Sets

A ready-made set makes the sounds a kind of product needs in one call, with a `manifest.json`: `ui` (17 interface sounds), `game` (22: menus, rewards, jingles, actions), `arcade` (16 chip sounds) and `film` (17 motion-design sounds). Every one-shot of a set is as loud as it is made alone, turned down only so that none lies more than 2.5 dB over the quietest. A JSON spec adds your own sounds to a set or lists only your own (`earshot make --spec sounds.json`, MCP `make_set`).

```
$ earshot make --set ui -o public/sounds --format webm,mp3 --sprite sprite
17 sounds in public/sounds (webm, mp3), manifest.json
tap.{webm,mp3}: keyboard/mechanical (0.32 s, peak at 0.02 s, -18 LUFS, clean) [named]
hover.{webm,mp3}: hover/fingertip (0.34 s, peak at 0.07 s, -22 LUFS, clean) [named]
toggle_on.{webm,mp3}: toggle/key_down (0.24 s, peak at 0.03 s, -19 LUFS, clean) [named]
...
success.{webm,mp3}: success/shutter (0.36 s, peak at 0.10 s, -15 LUFS, clean) [named]
error.{webm,mp3}: error/knock (0.58 s, peak at 0.19 s, -18 LUFS, clean) [named]
17 sounds in public/sounds\sprite.webm + sprite.mp3 (11.7 s, 101 kB, 183 kB), map sprite.json
```

Every sound of `ui` is a thing a hand does, with no instrument: a mechanical key for a tap, a page for next and back, a drawer for open and close, a camera shutter for success, knocks for a notification, a warning and an error. A plain interface request ("a success sound", "a notification") gets the same design. A theme (`soft`, `glass`, `wood`, `felt`, `tine`, `metal`, `electric`, `digital`, `retro`, or a dict such as `{"base": "wood", "key": "D"}`) gives a family one voice, key and room; with a theme named, `ui` plays tonal figures in that voice instead.

`film` is cut to measurements of professional motion videos and plays small real actions, no instrument: a door falling shut when something appears (`pop`, `thump/door`), the top of a mechanical key for a tick (`tick/key`), a heavy bag dropped under a title and a logo (`title/bag`, `logo/bag`), a stick and a broom through the air (`whoosh/fast`, `whoosh/sweep`), a page sliding (`slide/paper`), a car door for an impact (`impact/car`), a breath of air rising (`rise/breath`), a sword drawn for a glint (`shine/blade`). The table of roles and the spec: [docs/MAKE.md](../docs/MAKE.md#a-whole-set).

## Files

- **Formats**: the extension picks it: wav and flac directly; ogg, webm, m4a and mp3 through ffmpeg. For the web write `webm,mp3`: Ogg Vorbis does not play in Safari before 18.4. 48 kHz stereo, or `--mono`.
- **Sprites**: `--sprite sprite` on a set, or `earshot pack FOLDER -o sprite.webm`, lays every sound in one file with a map in the format howler.js reads.
- **Loops**: ambience beds and music loops are seamless; a learned bed is stitched from pieces of its recording and has no loop point at all. `--dur` sets the length, "no loop" or `--no-loop` renders it once with fades. Write loops as ogg, webm, wav or flac: an mp3 or m4a loop has a gap at its seam in many players.
- **Loudness**: a single sound peaks at -1 dBFS true peak and no louder than -14 LUFS momentary (ambience beds -22, music loops -16); `--lufs` sets it. A set levels its sounds against each other.
- **Takes**: the same arguments give the same samples; `--seed` and `--n` give other takes.
