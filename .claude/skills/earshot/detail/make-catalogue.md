# The catalogue, family by family

Detail for [docs/MAKE.md](../docs/MAKE.md#the-catalogue-family-by-family). The full group-by-group id lists, the film-and-motion designs and their material, the music loops and the drums.

`earshot sounds` lists the designs and prints how many there are. Ids are `family/name`; the family is what the
sound is or does, the name its character.

| group | designs | ids | for | controls |
|---|---|---|---|---|
| learned (`sounds/learned.py`) | 309 | air and swings: `whoosh/stick`, `whoosh/rope`, `swipe/hand`, `sword/swing`, `whip/swish`, `wings/flap`, `cloth/flag`; action: `punch/body`, `person/fall`, `sword/draw`, `whip/crack`, `explosion/far`, `explosion/near`, `match/light`; steps: `step/concrete`, `step/pebbles`, `step/heels`, `step/tile`, `step/floorboard` ...; doors and furniture: `door/shut`, `door/creak`, `drawer/wood`, `lock/key`, `floor/creak`; objects: `bag/drop`, `book/shut`, `page/turn`, `cork/bottle`, `dice/throw`, `zipper/jacket`, `scissors/cut`, `stapler/desk`; glass and water: `glass/cheers`, `ice/cubes`, `water/plop`, `splash/plunge`; metal: `anvil/strike`, `pot/clang`, `chain/rattle`, `can/drop`; interface: `click/mouse`, `switch/lamp`, `switch/wall`, `switch/small`, `dial/click`, `keyboard/laptop`, `keyboard/desktop`, `keyboard/mechanical`, `keyboard/space`, `typewriter/key`, `camera/shutter`, `buzzer/deny` | foley for games, 3D, video and interfaces | size, bright, hard, ring, energy, space, width; dur within 0.6-1.8x; pitch on tonal ones |
| interface (`sounds/interface.py`) | 29 | `hover/fingertip`, `toggle/key_down`, `toggle/key_up`, `type/mechanical`, `next/page`, `back/turn`, `open/drawer`, `close/drawer`, `send/swoosh`, `receive/cork`, `notify/knock`, `success/shutter`, `complete/shutter`, `warning/knock`, `error/knock`, `delete/snip`; other candidates `toggle/shutter_open`, `toggle/shutter_shut`, `toggle/rocker_on`, `toggle/rocker_off`, `type/light`, `back/leaf`, `close/door`, `complete/chop`, `error/chop`, `delete/sweep`, `notify/pop`, `success/click`, `like/pop` | the `ui` set and interface jobs asked in words: things a hand does, from learned recordings | the axes of the recordings they play |
| interface figures (`sounds/ui.py` on `figure.py`) | 25 | `success/rise`, `error/fall`, `notify/pair`, `open/lift`, `send/lift`, `warning/pulse`, `delete/drop`, `purchase/chime` ... | confirmations, errors, warnings, notifications, navigation, when the words ask for music or a theme is named | all 8 axes, pitch (the root), voice or material, dur |
| game figures (`sounds/game.py`) | 15 | `coin/bright`, `pickup/blip`, `gem/sparkle`, `power_up/rise`, `level_up/fanfare`, `win/fanfare`, `lose/descend`, `menu/select` ... | rewards, signals, jingles, menus | all 8 axes, pitch, voice or material, dur |
| brand figures (`sounds/brand.py`) | 5 | `logo/bloom`, `logo/duo`, `logo/motif`, `startup/rise`, `shutdown/fall` | sonic logos, openings, endings | all 8 axes, pitch, voice or material, dur |
| material ticks (`sounds/ui.py`) | 3 | `tick/wood`, `tick/glass`, `tick/metal` | taps and detents that should not be a note | 7 axes (not motion), pitch |
| ambience (`sounds/nature.py`) | 43 in 22 families | learned from real textures (25): `fire/camp`, `waves/sand`, `waves/pebbles`, `waves/rocks`, `night/crickets`, `stream/brook`, `room_tone/quiet`, `city/street`, `city/distant`, `cafe/busy`, `underwater/deep`, `rain/street`, `rain/wood`, `rain/tin_roof`, `rain/umbrella`, `wind/trees`; from rules (18): `rain/window`, `rain/leaves`, `rain/roof`, `rain/tent`, `rain/water`, `wind/open`, `wind/window`, `wind/mountain`, `fire/small`, `fire/large`, `stream/trickle`, `stream/river`, `forest/morning`, `space_hum/ship`, `crackle/vinyl`, `sparkle/magic`, `thunder/clap`, `thunder/distant` | beds for games, pages, timers and films | learned: energy (calmer or busier moments), size, space, bright, width; rules: energy, size, space, bright, width; dur = loop length; `--no-loop` |
| drums (`sounds/drums.py`) | 40 in 21 families | from recorded strokes (33): `kick/soft`, `kick/punch`, `kick/deep`, `snare/tight`, `snare/fat`, `rim/click`, `rim/shot`, `tom/high`, `tom/mid`, `tom/floor`, `hat/closed`, `hat/open`, `hat/pedal`, `crash/bright`, `crash/dark`, `ride/ping`, `clap/hands`, `clap/group`, `shaker/tick`, `tambourine/hit`, `tambourine/shake`, `conga/open`, `conga/muted`, `bongo/high`, `bongo/low`, `cajon/bass`, `darbuka/hit`, `frame_drum/deep`, `clave/click`, `cabasa/hit`, `slapstick/crack`, `drum/roll`, `shaker/roll`; invented (7): `kick/electro`, `snare/electro`, `hat/electro`, `clap/electro`, `snare/brush`, `snap/finger`, `sticks/count` | music loops, motion design, games | energy (velocity: softer or harder strokes), size, bright, hard, ring, space, width; pitch on tuned drums |
| film and motion (`sounds/motion.py`) | see below | | product films, title sequences, interface animation | |
| action (`sounds/action.py`) | 47 in 23 families | `jump/*`, `land/*`, `step/grass` .. `step/metal` (6 surfaces), `swing/*`, `hit/punch` ..., `explosion/*`, `shot/*`, `door/*`, `break/*`, `splash/*`, `teleport/*`, `magic/*`, `countdown/*`, `laser/beam` and `rumble/quake` (loops) | games and animation; invented from physics | energy, size, bright, hard, ring, space, width; pitch for the tonal ones; dur for loops |
| objects (`sounds/object.py`) | 36 in 26 families | `coin/drop`, `glass/clink`, `paper/*`, `cards/*`, `dice/*`, `water/drop`, `clock/ticktock` (loop), `switch/*`, `keys/*`, `bell/desk`, `zipper/*`, `cork/*` ... | foley; invented from physics | the same 7 axes; dur for poured, pulled and looped ones |
| notes (`sounds/tonal.py`) | 51 | `note/<voice>`: 36 instruments and 15 synth patches | a named instrument, a product's own motifs | all 8 axes, pitch, dur |
| synthesizer (`sounds/synth.py`) | 14 | `pad/warm`, `pad/air`, `drone/dark`, `sub/swell`, `braam/hit`, `riser/tone`, `sweep/noise`, `stab/chord`, `zap/laser`, `power_up/synth` ... | finished synth sounds | all 8 axes, pitch (root), dur (held) |
| chip (`sounds/retro.py`) | 24 | `coin/chip`, `jump/chip`, `laser/chip`, `explosion/chip`, `win/chip`, `text/chip`, `engine/chip` (a loop) ... | 8-bit games; only when asked for | bright (output filter), energy (>= 0.5: a 6-bit output), pitch, dur |
| music loops (`sounds/beds.py`) | 3 | `bed/warm` (electric piano, soft drums), `bed/playful` (muted guitar), `bed/8bit` (chip; only when asked for) | a game menu, a demo, under a voice-over | pitch (the key), dur (whole bars), motion (tempo), energy, voice, bright, space, width; `--no-loop` ends on a held chord |
| bank (`sounds/bank.py`) | 209 in 38 families | `whoosh_fast/crisp`, `riser/tension`, `impact/deep`, `ui_pop/soft`, `cut_hit/punch`, `typing_key/light`, `logo_sting/*`, `pro_*` ... | motion design and film ([SFX.md](../docs/SFX.md)) | pitch and dur where the recipe has those knobs; no axes |

Where a learned and an invented design answer the same request, the learned one wins a tie. Bank sounds rank under
the designs written for the catalogue (prior 0.8, the `pro_` families 0.7), so a request that fits both gets the
newer design; members that carry only a number in the bank (`pop/3`) stay reachable through `earshot sfx`. Chip
designs answer only requests that ask for chip sound.

**Music.** earshot is a sound-effects tool and does not make music. Of twelve short music styles that were written,
three were kept after listening; the other nine are gone, and nothing more is planned. The three loops are a whole number of bars in a key and a tempo;
each seed is another progression and voicing with the same instruments.

```
$ earshot make "a warm music bed" -o bed.ogg --dur 16
bed.ogg: bed/warm (17.14 s, peak at 0.73 s, F3, electric_piano, -16 LUFS, seamless loop, clean) [music bed]
also: bed/playful, bed/creak, bed/8bit
17.14 s: a music loop is whole bars, and these are the nearest to the 16 s asked
```

**Drums.** The acoustic kit and the hand percussion are takes of real strokes: 138 recorded strokes in the public domain
(VCSL and Karoryfer Big Rusty Drums), kept as numbers in `earshot/data/drums/` like the other learned sounds and
played softest first by velocity. The seed walks through a drum's strokes (a drummer never hits twice the same) and
`energy` picks softer or harder ones; `drum/roll` and `shaker/roll` are performances of those strokes. Invented,
because no public-domain recording covers them or because they are synthesizers by nature: `kick/electro`,
`snare/electro`, `hat/electro`, `clap/electro`, `snare/brush`, `snap/finger`, `sticks/count`
(`earshot/synth/drums.py`: a beater's contact, modes, wires and jingles as collisions). The earlier drums invented
from physics were judged poor by ear; the recorded ones have not been judged by ear yet.

```
$ earshot make "a tight snare drum hit" -o snare.wav
snare.wav: snare/tight (0.38 s, peak at 0.00 s, -18 LUFS, clean) [snare drum, hit]
also: snare/brush, snare/fat, snare/electro
```

### Film and motion

The sounds a product film, a title sequence or an interface animation is cut with, by role: air and movement (a
fast and a soft whoosh, a deep pass, a sliding panel, a flick), hits (a short hit under a title or a logo, the hit
after a stop, a long boom, a thump when something appears), builds and falls (a riser of air, a reversed swell, a
tape stop), small arrivals (a tick, pops, key presses), light (a shine of air, a glint), a glitch and short
stingers.

They follow measurements of professional motion videos ([motion-sfx-study.md](../docs/motion-sfx-study.md)): such films
are led by music and add few effects, and those are short, dry, near mono and either low or very bright. The `film`
set and a plain film request play small real actions cut to those shapes, each naming its recordings by file: a
thing appearing gets a door falling shut, deep and short (`thump/door`), a click the bright top of a mechanical key
(`tick/key`) or a whole mouse button (`click/cursor`), a title a stick swung into a heavy bag dropped (`title/bag`),
the logo a heavy bag dropped, low and short (`logo/bag`), the moment after the music stops a heavy bag on a deep thud
(`drop/sack`), an impact a car door with the bag under it (`impact/car`), a move a stick swung (`whoosh/fast`) or a
broom's stroke (`whoosh/sweep`), a card sliding in a sheet of paper (`slide/paper`), a reveal a breath of air
growing to a cut (`rise/breath`) or a slam played backwards (`rise/hit`), a glint a sword drawn, only its edge
(`shine/blade`). None of them uses an instrument note, a bell or a synthesised tone, and a motion request gets no
design made of notes unless its words ask for music (an instrument, a melody, a chord) or for a game.

55 of the 69 designs of `earshot/sounds/motion.py` are built from real material, the way a sound designer builds
them: 23 named small actions (those above and a book shut, a lamp switch, a sword swung, a cloth flapping, a match
struck, a zip and a snare roll running down), and the 32 designs below, made of takes of learned recordings (car
doors and a bag slammed and dropped, explosions, whooshes, swells of air, flames, rolls, low brass, thunder, a gong
and cymbals, a mouse click and switches, and the close-miked strokes of the drum store) reshaped by
`earshot/synth/design.py` (reverse, layer at a moment, stretch, contour, carry past the listener, halt, fade) within
the range where a take stays natural, and glued by one room. The seed is a performance: it picks the recordings and
every take draws fresh noise; `meta['member']` names the main recording.

| family | designs | made of |
|---|---|---|
| air | `whoosh/fast` | a real stick swung through the air, as recorded: close and dry, nothing layered over it |
| | `whoosh/soft` | a real whoosh that is noise and not a whistle (a heavy whoosh, a deep whoosh or a calm burst of flame, by the seed), swelling for three quarters of the length and gone within tens of ms after its peak, near mono, dry |
| | `whoosh/deep` | a real deep or heavy whoosh, a real bass drum's decay played backwards 12 dB under it |
| | `whoosh/long` | a real deep whoosh, bigger and slower, led in by a swell of real air played backwards |
| | `swoosh/in`, `swoosh/out` | a real airy whoosh up to its peak and stopped there; from just before its peak on |
| | `flick/thin` | a short real whip of air (a whip or a swung stick, by the seed) with nothing under 1.5 kHz, mono, dry: "a soft swish" |
| | `flick/paper` | a real page turned, fitted to the length |
| | `pass/air` | a real deep whoosh carried past the listener: across the stereo field, level by distance, pitch falling 1.5 semitones |
| hits | `slam/title` | 0.15 s of a real low whoosh's build swelling into a real heavy bag dropped on the low end of a real close explosion; the whoosh's decay goes on after the strike as the air of the hit; about a third of a second, close, near mono. No door, no drum |
| | `boom/short` | a real heavy bag dropped (nothing over 900 Hz) on the low end of a real close explosion, led in by 0.1 s of a low whoosh's build: a quarter second |
| | `boom/deep` | the low end of a real close explosion with the heavy bag a quarter bigger 3 dB under it, led in by a whoosh's build: a short deep hit |
| | `hit/drop` | the heavy bag on the explosion's low end with a puff of real air after the strike, 0.2 s; the silence before it is the edit |
| | `slam/door`, `boom/door` | the same hits built of a real car door and a car boot slammed shut, by name only |
| | `thump/appear` | a real soft kick drum with a muted conga 9 dB under it and a faint real mouse click, cut 50 ms after the strike |
| | `thump/soft` | a real soft kick drum and a cajon's bass stroke, 80 ms, dry |
| | `impact/suck` | real air drawn in backwards (a breath, a burst of flame or a deep whoosh) ending on the heavy bag a fifth bigger with the explosion's low end under it |
| | `fall/sub` | the long boom by name: the low end of a real deep kick drum with a real close explosion's low end under it, only falling, 2 s |
| | `boom/wide` | a real tam-tam struck hard over a real bass drum, wider than recorded |
| | `explosion/huge` | a real near explosion, a real bass drum 3 dB and a real roll of thunder 9 dB under it, in a hall |
| builds | `rise/reverse` | real air played backwards (a breath, a deep whoosh or a burst of flame), louder and brighter to a 10 ms close |
| | `rise/air` | two builds of real air played backwards, lined up at their ends, growing louder and brighter to a clean cut; no cymbal, no tone |
| | `rise/tension` | a real drum or timpani roll in crescendo, a real suspended cymbal rolled 6 dB under it |
| | `suck/in` | a real airy whoosh's tail played backwards, stopped where its peak was |
| | `stop/tape` | a real timpani or snare roll with a held low brass note under it, read at a speed that falls to a halt |
| falls | `fall/air` | the decay of a recorded swell of air, fading straight in dB |
| small | `tick/soft` | a real small click (a mouse button or a small switch) with nothing under 1.2 kHz, cut 40 ms after the strike |
| | `shine/air` | the build of real air above 2.5 kHz with a real shaker struck once on its top: light without a note |
| | `glitch/short` | slices of a real electric buzzer, an electronic switch and a mouse click on a gate that speeds up |
| stingers | `sting/reveal` | a build of real air played backwards into the low hit of `boom/short` |
| | `braam/brass` | real low brass (tubas, trombones, horns) on the root, fifth and octave over a low end of real recordings, led in by a reversed cymbal, no added room |

Invented, from class statistics of small film sounds (0.1-0.25 s, a 10-20 ms rise, mono): `slide/panel`,
`knock/soft`, `pop/soft`, `pop/bubble`, `pop/pluck`, `tock/wood`, `tock/glass`, `blip/soft`, `shine/glint`,
`shine/sweep`, `sparkle/burst`, `type/soft`, `type/run`, `sting/soft`. The learned film things answer by their own
names too (`timpani/hit`, `gong/hit`, `cymbal/orchestral`, `brass/low`, `thunder/roll`, `pass/car`,
`car_door/slam`, `explosion/far` ...), and the bank's film sounds (`whoosh_fast/crisp`) stay reachable. "An
explosion far away" is `explosion/far`, a long rolling blast; "a fire whoosh" plays a real burst of flame first.

Controls: energy (a harder, brighter strike and more of the lower layers), size (the takes 0.8-1.25 times the
design's own size: bigger is lower and longer), bright (2 dB per octave), hard (the strike; not on `slam/title`,
`boom/short`, `boom/deep` and `hit/drop`, whose body has no strike to raise), ring (on the hits that ring), space,
width, and motion on `pass/air` (how far it travels, 0.5-2.5 semitones of fall). `dur` sets a build's length (it
ends on its peak), a whoosh's length and how much of a tail is heard. A cymbal in a film request is the film's
crash cymbal (`cymbal/orchestral`); with a word of the drum kit ("fill", "kit", "beat", "drums") it is the kit's
`crash/*`.

```
$ earshot make "a fast whoosh as the title flies in" -o whoosh.wav
whoosh.wav: whoosh/fast (0.30 s, peak at 0.04 s, -19 LUFS, clean) [whoosh, fast]
also: whoosh/blade, whoosh/soft, whoosh/deep
not understood: flies
$ earshot make "a deep cinematic boom for the logo" -o boom.wav
boom.wav: boom/deep (0.37 s, peak at 0.13 s, -16 LUFS, clean) [cinematic boom]
also: boom/short, boom/door, boom/wide
$ earshot make "a trailer braam" -o braam.wav
braam.wav: braam/brass (3.17 s, peak at 0.66 s, Bb1, -14 LUFS, clean) [braam]
also: braam/hit, braam/swell, boom/wide
```

`--json` gives the number of the main recording each take played (`member`: `n` of `of`); `learned.credit(id, n -
1)` names the recording and its author.
