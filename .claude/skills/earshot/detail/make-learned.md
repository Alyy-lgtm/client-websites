# Learned sounds and the engines

Detail for [docs/MAKE.md](../docs/MAKE.md#learned-sounds). How recordings are kept as numbers, the stores, the controls as transforms, performances and counted actions, and how each engine works.

309 designs of everyday, interface, game and film sounds, animals, people, street, house and kitchen sounds, 25
ambience beds, 33 drum and percussion designs and the notes of four instruments are learned from recordings whose authors put them in the public domain. They are not
invented and they are not the recordings: each recording is kept
as a few kilobytes of numbers (`earshot/synth/resyn.py`: 56 bands from 40 Hz to 20 kHz, each band's level every
2 ms and every 0.25 ms around an onset, how much of each band is one tone and at which frequency, the stereo image),
and every render draws fresh noise on those numbers. A take is a new performance of that recording; it is not a
sound made from nothing, and it exists only because someone recorded the thing and gave the recording away.

| | one-shots | ambience beds | drums | instrument notes |
|---|---|---|---|---|
| designs | 309 (`earshot/sounds/learned.py`) | 25 (`earshot/sounds/nature.py`) | 33 (`earshot/sounds/drums.py`) | the voices `marimba`, `harp`, `pizzicato`, `felt_piano` (`earshot/synth/played.py`) |
| recordings | 692 recorded members (44 hold several events, such as a whole walk) | 24 textures | 138 strokes | 97 single notes (marimba 14, harp 24, pizzicato 45, upright piano 14) |
| store | `earshot/data/resyn/`: `index.json`, `CREDITS.md` | `earshot/data/textures/`: `index.json`, `CREDITS.md` | `earshot/data/drums/`: `index.json`, `CREDITS.md` | `earshot/data/notes/`: `index.json`, `CREDITS.md` |
| sources | BigSoundBank, Kenney, VCSL, VSCO-2 CE, Freesound | BigSoundBank, Freesound | VCSL, Karoryfer, Freesound (the hand claps) | VSCO-2 CE, VCSL |
| a take | the member the seed picks, fresh noise, the request's controls | takes stitched endlessly (`earshot/synth/quilt.py`) | the stroke the seed picks near the velocity `energy` asks for | the note nearest the pitch and dynamic asked for, moved to the pitch |

All the sources together: BigSoundBank, Kenney, VCSL, VSCO-2 CE, Karoryfer and CC0 uploads on Freesound, all CC0 or
an explicit public-domain dedication; every recording is credited in the `CREDITS.md` of `earshot/data/resyn/`,
`textures/`, `drums/` and `notes/`. No audio file is shipped or played back.

**A design is one thing; its recordings are its variations.** `step/pebbles` holds nine recordings of footsteps
on gravel, `switch/lamp` three recordings of lamp switches, `keyboard/laptop` several keys. Seeds 0, 1, 2 ... walk
through the members in a fixed order (`walk` in the index: the member with the best listening score first, a member
scored 1 of 5 left out), so `--n 3` gives three different real footsteps; seeds past the last member are new takes
of the same recordings, and a take that fails its audit is rendered again from the same recording. A request at bright -0.5 or below (or 0.5 and above) walks only the
darker (brighter) half of the members, by their measured centroid, and tilts the take as well. `--json` says which
recording each take played, by its number (the titles stay in the credits):

```
$ earshot make "a footstep on pebbles" -o peb.wav --n 3 --json
... "member": {"n": 6, "of": 9, "recording": "recording 6 of 9"}
... "member": {"n": 7, "of": 9, "recording": "recording 7 of 9"}
... "member": {"n": 8, "of": 9, "recording": "recording 8 of 9"}
```

In Python: `y, meta = sounds.render('step/heels', seed=1)` and `meta['member']`.

**The controls are transforms of the model**, so they stay physical:

| control | what it does to a learned sound |
|---|---|
| `size` | the thing 0.7 .. 1.4 times as big: every frequency divided and every duration multiplied by it |
| `bright` | a spectral tilt of up to 2 dB per octave around 1 kHz, and the darker or brighter members |
| `hard` | the strikes 6 dB softer and duller .. louder and brighter |
| `ring` | the ringing bands decay 0.5 .. 2 times as long |
| `energy` | level +-6 dB and a harder, slightly brighter strike |
| `dur` | the time between onsets warped, onsets as sharp as before, within 0.6-1.8 times the natural length (beyond that the grain of the envelopes turns into a buzz or a flutter) |
| `pitch` | tonal designs only: moved to the note asked for, at most 7 semitones |
| `space`, `width` | the shared room; the stereo image (a mono recording is spread by decorrelation) |

Short dry members (clicks, taps, ticks, pops, knocks under 0.6 s) get a gentle finish (some body, presence and air,
no limiter); airy sounds never do: an airy whoosh sounded worse with it.

**Which requests reach them.** A learned design answers only a request that names its thing ("a footstep on gravel",
"a camera shutter", "a wooden drawer"), the interface job it plays (through the interface designs: "hover" is a
fingertip on wood, "toggle" a rocker switch, "next" a page flicked forward), or its family's own word. A feeling
alone never reaches a recording, and a request for "a heavy impact" does not reach a recorded dumbbell. Where a
learned and an invented design answer the same request, the learned one wins a tie (`registry.LEARNED` = 1.1);
learned designs that the store marks as not a default choice (`"default": false` in its index) rank lower (0.6
times that prior).

### Performances

A footstep, one knuckle on a door or one key is heard as a fragment; what a listener recognises is the action. A
learned thing a person does several times in a row (a walk, a knock, typing, coins, keys, clinking glasses) is
played as that action when the request asks for it (`earshot/synth/perform.py`, `learned.perform`): a recording of
the whole action where the store has one (walks on gravel, wood, tiles and in heels, a knock on a door and on a table, toasts, keys, coin handfuls, a dog barking, a heartbeat, a car horn, a
hammer on a nail), else its single recordings in
a pattern: `walk` (two feet in turn, 100-120 steps a minute; the feet are the two single steps of one session most
alike in loudness, brightness and length, so one walker does not limp, and a gravel walk recorded at the feet is
heard from standing height), `knock` (three or four hits about 0.2 s apart),
`type` (5-8 keys a second, irregular gaps, a deeper space bar between words), `scatter` (impacts that come sooner
and softer), `shake` (dense impacts in two or three swings), `pair` (an event and its answer). Never the same
recording twice in a row, never on a grid, every event its own take, one room for all.

| the request | what is played |
|---|---|
| a plural, an action word, a count or a length: "footsteps on gravel", "knocking", "three knocks", "5 seconds of typing", "typing on a keyboard" | the action (a length is the file's, below) |
| a bare singular or "a single": "a footstep on gravel", "a single knock on a door" | one event |
| a singular that names the action: "a knock on the door", "a toast" | the action |
| `--events N` (`events=` in Python and in the MCP tool) | 1: one event; 2 or more: the action with N events |

The answer says what was played (`played: 7 events as a walk at 1.8 a second; one event: events=1 or "a single
..."`) and a take's `meta['performance']` holds it.

A counted action is one file for any one-shot design, recorded as an action or not (`make.row`): a count of
knocks, steps or footsteps, claps, taps, clicks, beeps or bleeps ("four knocks on the table", "three claps", "two
mouse clicks"), or a countdown "3 2 1", plays that many events in one file, each event a new seed of the design and
a little firmer or softer, early or late, in the `knock`, `walk`, `row` (2.5-3.5 a second) or `count` (one a
second, on the clock) pattern (`lexicon.ROW_WORDS`). A count of anything else is that many separate files, each its
own take: "five coin pickups", "3 variations", "two versions", "a few takes". `--events N` plays any one-shot as a
row of N; "a single ..." and `--events 1` stay one event. Loops, beds, pads and music are never played as a row.

```
$ earshot make "four knocks on the table" -o knocks.wav
knocks.wav: knock/table (0.96 s, peak at 0.02 s, -14 LUFS, clean) [knocks table]
played: 4 events as a knock at 4.8 a second; one event: events=1 or "a single ..."
also: knock/desk, knock/door, knock/soft
```

A length asked with an action is the length of the file, recorded design or not: the first event at the start,
the last early enough to ring out (the design's usual length, 0.35 to 0.6 s, before the end), the gaps even around
the pattern's own small spread (`perform.fill`). Without a count ("footsteps on gravel, 5 seconds") the count is
what the pattern's natural pace fits into the length. A countdown stays one a second. Where the gaps would be closer
than a hand plays (0.12 s for knocks, claps, taps and clicks, 0.25 s for steps) or further apart than 1.5 s, they
are held there, the file is as long as the events then need, and one line says so. The result line shows the real
length; `played:` the count and pace.

The action form of a row word as the sound ("clapping, 4 seconds", "clicking", "knocking") is the action: a row at
the pattern's pace over the length asked, or about 2 to 3 s; a scatter or a shake settles or swings over a length, and
a recording of the whole action plays its busiest stretch of it, or says it is shorter than asked.

```
$ earshot make "three knocks on the table, 2 seconds" -o knocks2.wav
knocks2.wav: knock/table (2.00 s, peak at 0.02 s, -18 LUFS, clean) [knocks table]
played: 3 events as a knock at 1.2 a second; one event: events=1 or "a single ..."
also: knock/desk, knock/door, knock/soft
```

**Credits.** Every member is credited with its title, author, page and licence in
`earshot/data/resyn/CREDITS.md`, `earshot/data/textures/CREDITS.md`, `earshot/data/drums/CREDITS.md` and
`earshot/data/notes/CREDITS.md` (`learned.credit(id, member)` in Python). CC0 asks for no credit; the files keep it.



**Learned sounds** (`earshot/synth/resyn.py`): analysis and resynthesis at the resolution of hearing
([Learned sounds](../docs/MAKE.md#learned-sounds)). On 41 public-domain sources the band envelopes of a take sit a median 2.4 to
3.2 dB from the recording's at 2 ms, the spectral shape within 0.7 to 1.3 dB, a click's rise within 1 ms; a render
takes 0.26 to 0.33 s per second of sound on one thread.

**Learned beds** (`earshot/synth/quilt.py`): fresh takes of a texture's models, cut into pieces of 1 to 3 s (whole
waves for the sea) and stitched where the band levels on both sides match; a piece is not played again within 20 s
where the material allows it.

**Real instruments** (`earshot/synth/played.py`, `earshot/data/notes/`): single notes of a marimba, a harp,
pizzicato strings and an upright piano learned through the learned-sound engine; the take nearest in pitch and
dynamic is moved to the note asked for and damped as a player damps it. Inner notes of a figure ring on under the
next one, the last rings out, and a figure whose top note lies above C6 is played an octave lower.

**Performances** (`earshot/synth/perform.py`): when each event of a walk, a knock, typing, a scatter, a shake or a
pair starts, how loud it is and which recording plays it; never the same recording twice in a row, never on a grid.

**Drums** (`earshot/sounds/drums.py`, `earshot/data/drums/`): the acoustic kit and hand percussion are takes of
recorded strokes through the learned-sound engine; the drum-machine voices, the brush snare, the finger snap and the
stick count are invented (`earshot/synth/drums.py`).

**Struck instruments and strings** (`modal.py`, `struck.py`, `strings.py`): modes at the ratios their geometry
gives, each dying at the rate its material gives it, struck by a contact pulse whose length follows the mallet's
hardness; stiff strings, felt hammers, soundboards and electric pianos. They were compared note by note with freely
usable recordings (University of Iowa Musical Instrument Samples; VSCO-2 Community Edition, CC0); no recording is in
the repository.

**Synthesizer** (`voice.py`, `patches.py`): band-limited oscillators, unison with drift, a ladder filter, FM
operators, chorus and echo; 28 patches.

**Chip** (`chip.py`): pulse, triangle, noise and wavetable channels with every level step band-limited.

**Textures from rules** (`texture.py`): rain, wind, forests and nights from many small events per second with
physical size statistics and band-wise noise, rendered around a circle so they loop.

**The shared room** (`space.py`): seven spaces (dry, booth, room, studio, hall, plate, cathedral) that every design
uses, so a family of sounds sits in one room.

**Recipes** (`earshot/recipe.py`): layers of catalogue designs or plain sources, each a take of its own, shaped and
mixed in one room ([When earshot has no such sound](../docs/MAKE.md#when-earshot-has-no-such-sound-build-it)).
