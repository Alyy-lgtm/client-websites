# Making sounds: `make`, `sounds`, `pack`

An agent asks for a sound in words; earshot reads the request, ranks its catalogue, renders a new take of the best design, audits it without models and writes the file. No model is loaded and nothing is downloaded. Every sound is computed when asked for; no audio file is shipped or played back. Everything rendered belongs to whoever rendered it: free for any use, commercial too, without credit.

## make

```
earshot make "WORDS" [-o FILE] [--n N] [--seed S] [--theme NAME] [--sound ID] [--pitch NOTE] [--dur S]
  [--voice NAME] [--material NAME] [--bright X] [--hard X] [--ring X] [--size X] [--space X]
  [--width X] [--energy X] [--motion X] [--lufs L] [--mono] [--no-loop] [--listen] [--json] [--out F]
```

```
$ earshot make "a soft success sound for a finance app" -o success.ogg
success.ogg: success/shutter (0.36 s, peak at 0.10 s, -15 LUFS, clean) [success]
```

One line per file: the design chosen, its length, its loudest moment, the note and voice it played, its momentary-max loudness, `seamless loop` for a loop, and `clean` or the audit's warnings. The line ends with the words that decided. Further lines name what the pick does not cover, up to three alternatives, a guess, the nearest surface, a control not followed, a length a one-shot cannot keep, a cut instead of a loop, a counted action whose events cannot fill the length, words that matched nothing, and the mp3/m4a loop gap. Every line is in [detail/make-make.md](../detail/make-make.md).

Options in brief: `-o`, `--n`/`--seed`, `--sound ID`, `--theme`, `--pitch`, `--dur`, `--voice`, `--material`, `--events N`, the eight axes, `--lufs`, `--mono`, `--no-loop`, `--listen`, `--json`, `--out F`. Full option meanings are in [detail/make-make.md](../detail/make-make.md).

**What happens.** `earshot.brief` reads the words into a brief; `brief.rank` scores every design; the best is rendered, finished and audited. A take that fails is rendered again on seed + 101, + 202, + 303; if all four fail the first is written and its line names the warnings.

**`--listen`.** `earshot/data/sounds_atlas.npz` holds a CLAP embedding of every design's default render and of its own descriptions. With `--listen`, the request's CLAP text embedding is scored against it and blended into the ranking: a named job keeps its word-based winner, a request that only describes a sound is decided by how the designs sound, and the hard filters still hold. The result gains `heard as: '<the description that fit best>' (z +x.x, verdict)`. It loads CLAP once (20-40 s). Rebuild the atlas after designs are added or changed (`python -m earshot.sounds.atlas build --work DIR`).

**Level and formats.** A single sound is set to a true peak of -1 dBFS, but no louder than a momentary-max loudness by kind: -14 LUFS, pads and textures -18, ambience beds -22, music loops -16. A one-shot under 1 s whose one spike would hold its body far down is raised by up to 14 dB, until its loudest 5 ms sit 3.5 dB under the peak. Files are 48 kHz stereo unless `--mono`; every file starts when its sound does (within 2 ms) and ends faded, never cut. wav and flac are written directly (24-bit); ogg, mp3, m4a and webm go through ffmpeg. Ogg Vorbis does not play in Safari before 18.4, so for the web write `webm,mp3`. A loop written as mp3 or m4a has a gap at its seam.

**Speed and timing.** A one-shot takes about a second plus Python start-up; a learned ambience bed renders in 1.0-1.7 s of CPU per second of sound. In Python: `from earshot.make import make; make('a door shutting', 'door.wav', size=0.3)`. Every take says where things happen, in seconds from the start: `peak_s`, `onset_s` and, for a row of events, `events_s`. The hit goes on the frame at t: start the file at t minus `peak_s`.

## Learned sounds

309 designs of everyday, interface, game and film sounds, 25 ambience beds, 33 drum and percussion designs and the notes of four instruments are learned from public-domain recordings. They are not invented and they are not the recordings: each recording is kept as numbers, and every render draws fresh noise on those numbers.

**A design is one thing; its recordings are its variations.** `step/pebbles` holds nine recordings of footsteps on gravel, `switch/lamp` three of lamp switches. Seeds walk the recordings in a fixed order: best listening score first, one in five members left out.

**The controls are transforms of the model:** `size` 0.7-1.4x; `bright` a tilt of up to 2 dB per octave around 1 kHz, plus the darker or brighter members; `hard` the strikes +-6 dB; `ring` the ringing bands decaying 0.5-2x; `energy` level +-6 dB; `dur` the time between onsets warped within 0.6-1.8x; `pitch` tonal designs only, at most 7 semitones; `space`/`width` the shared room and the stereo image.

**Which requests reach them.** A learned design answers only a request that names its thing, the interface job it plays, or its family's own word. A feeling alone never reaches a recording. Where a learned and an invented design answer the same request, the learned one wins a tie; learned designs the store marks as not a default choice rank lower.

**Performances.** A footstep, one knuckle on a door or one key is heard as a fragment; what a listener recognises is the action. A learned thing a person does several times in a row is played as that action when the request asks for it: a recording of the whole action where the store has one, else its single recordings in a pattern — `walk`, `knock`, `type`, `scatter`, `shake`, `pair`. Never the same recording twice in a row, never on a grid, every event its own take, one room for all.

A counted action is one file for any one-shot design (`make.row`): a count of knocks, steps, claps, taps, clicks, beeps or bleeps, or a countdown "3 2 1", plays that many events in one file, each a new seed of the design, in the `knock`, `walk`, `row` (2.5-3.5 a second) or `count` (one a second, on the clock) pattern. A count of anything else is that many separate files.

## A whole set

```
earshot make --set ui|game|arcade|film [-o FOLDER] [--theme NAME] [--format webm,mp3] [--sprite sprite] [--mono]
             [--lufs L] [--seed S]
earshot make --spec sounds.json [-o FOLDER] [--theme NAME] [--format ...] [--sprite ...]
```

Every sound of the `ui` set is a normal sound, a thing a hand does with an object, built from learned recordings; no note, no instrument, no synthesised tone. A pair is two actions of one thing, so a listener tells them apart without seeing the name.

| set | theme | sounds |
|---|---|---|
| `ui` | none | 17 roles |
| `game` | tine | 22 |
| `arcade` | retro | 16 chip sounds |
| `film` | none | 17 |

**Levels in a set.** Every one-shot is made as a single `make` makes it and then only turned down: by its loudest 50 ms none lies more than 2.5 dB over the quietest, and a ready-made set's `quiet` names sit 0.5 dB under the quietest. Loops, beds, pads and music are levelled by momentary-max loudness, loudest allowed `lufs` (default -16), each sound under it by its kind; the full kind table is in [detail/make-sets.md](../detail/make-sets.md).

**The spec** (a JSON file for `--spec`, or a dict for `make_set`): `set` starts from a ready-made set, with `sounds` adding to it or replacing a sound of the same name; `theme` is a preset name or a theme dict; each entry of `sounds[]` has `name` (required, unique) and `want` (words) and/or `sound` (an id), plus `pitch`, `dur`, `voice`, `material`, `seed`, `n`, `axes`, `lufs`, `events`, `loop` (false: an ambience once). With a theme, the tonal `ui` set plays `tap/tone` for both tap and type: give `type` its own `"sound"` when the two must differ. Re-running a spec rewrites its files and `manifest.json`; it does not delete the files of names removed from the spec. An unknown field is an error that lists the fields. The seventeen `ui` roles and a worked spec output are in [detail/make-sets.md](../detail/make-sets.md).

## sounds

```
earshot sounds [--search WORDS] [--domain ui|game|motion|ambience|music] [--kind KIND] [--family FAMILY] [--json]
```

One line per design: id, usual length, the first of its descriptions. The catalogue holds 922 sounds in 384 families. `--search` ranks exactly as `make` would (top 20).

## pack

```
earshot pack FILES... | FOLDER -o sprite.EXT [--gap 0.25] [--mono]
```

`pack` lays sounds end to end in one file with `gap` seconds of silence between them and writes the map next to it as `<name>.json`; loops get four times the gap.

## When earshot has no such sound: build it

For a thing no design is, `make` answers with the nearest design and says so, and adds `build it from parts: earshot recipe --example` and `or let earshot draft, hear and tune it: earshot build "a fire alarm"`. A recipe is a sound built from the catalogue's own parts, written as a small JSON form.

```
earshot recipe --example    # the form in a few lines and three recipes to start from
earshot recipe --list       # the cookbook: the recipes that ship with earshot
earshot recipe dragon_roar  # one of them, as JSON, to change
earshot make --recipe roar.json -o roar.wav
```

The method: say what physically makes the sound (source, what it hits or moves through, size, distance); find two to four real parts with `earshot sounds --search <word>`; write the layers; render; read the result line; change one thing and render again.

A recipe has `name`, `says`, `layers` (1 to 12), `dur`, `space` (`dry` default, `booth`, `room`, `studio`, `hall`, `plate`, `cathedral`), `kind` (`event` default, or `ambience`), and the cookbook fields `things`, `built`, `sketch`. A layer is a catalogue design, a plain source or a cookbook recipe (one level deep). Every layer field, and the `follow` / `scatter` / `level` / `bend` / `pass` / `spin` examples, are in [detail/make-recipes.md](../detail/make-recipes.md).

A recipe is rendered as written: the request's controls do not apply (except where the form has its own), `--dur` cuts with a fade. The result has the fields of every `make` result and `source: "recipe"`, `sound: "recipe/<name>"` and `parts`. One sound as the body of another ("rain on a tin can") is not in the form.

`earshot/data/recipes` holds 99 recipes for things people ask for and no design is. 59 of them answer a request that names their thing; the answer says so and names the nearest designs, which `--sound <id>` still gives.

The catalogue comes first: when the design the words found is the thing itself, the design answers and the recipe does not — `"a rocket launch"` is the recording `rocket/launch`, `"footsteps in mud"` the walk `step/mud`.

A recipe answers on its own only when the listening model hears it as its thing (z 3.0 or more) and clearly better than the catalogue's nearest design (by 1.0 or more), and the audit finds it clean. The other 40 are sketches.

What the request asks of a cookbook thing is followed where the form can do it: a length cuts the file with a fade; far away puts the whole in a hall, every layer under 3000 Hz, 6 dB down; up close takes the room away; soft is 6 dB down; loud is not followed; repeats play every layer that many times.

## The request language

`earshot.brief.read` turns words into a brief without any model, from the tables in `earshot/sounds/lexicon.py`. Worked requests and calls are in [detail/make-request-language.md](../detail/make-request-language.md).

- **Thing, job, sound:** the longest phrase first, the first named is the head.
- **Feelings are axes:** soft, bright, warm, harsh are read as axis values, not as things.
- **Material and voice win:** `wood` plays the marimba, `glass` the glockenspiel.
- **Numbers are lengths and counts:** a figure is damped to its length, down to 70 ms between notes.
- **One event or an action:** one knock is one file; a walk, a knock, typing are the action.
- **Unknown things** fall to the nearest design plus a guess line; a surface follows on/in/against/into; German works.

On five development sets the first pick is right for 91.8–96.8%; on 220 held-out requests, 69.1% — the development numbers are optimistic by construction.

## The eight axes

Each axis runs from -1 to 1, with 0 = the sound as designed; a design reads only some of them, and the rest are reported as not used.

| axis | -1 .. +1 | what it does |
|---|---|---|
| `bright` | darker .. brighter | harder mallet, more top in noise |
| `hard` | softer .. harder attack | mallet stiffness, attack time |
| `ring` | shorter, drier .. longer ring | damping, note lengths |
| `size` | smaller, lighter .. bigger, heavier | lower and longer, larger body |
| `space` | no room .. more room | room tail: -1 dry, +1 longer and louder |
| `width` | narrower .. wider | stereo spread, decorrelation |
| `energy` | gentler .. more intense | level and timbre together, more events |
| `motion` | steadier .. more movement | figure speed (0.7–1.4x), LFOs, chorus |

## Themes

A theme is what makes a set of sounds one product: one voice, one key, one room and offsets on the axes, applied to every design that honours them. Recorded sounds have no voice: a theme sets their room and axes only. A theme dict has `voice`, `key`, `scale`, `space`, `axes`, `material` and `says`.

| preset | voice | key |
|---|---|---|
| `soft` | marimba | C major |
| `glass` | glockenspiel | D major |
| `wood` | marimba | G pentatonic |
| `felt` | felt_piano | F major |
| `tine` | kalimba | A pentatonic |
| `metal` | vibraphone | E major |
| `electric` | electric_piano | Eb major |
| `digital` | glass_pluck | B major |
| `retro` | square_lead | C major |

`soft` (real marimba) is the default voice of the figures. A request's key or scale, and a material or voice, win over the theme's.

## The catalogue, family by family

Ids are `family/name`. The full id lists are in [detail/make-catalogue.md](../detail/make-catalogue.md).

learned 309, interface 29, interface figures 25, game figures 15, brand figures 5, material ticks 3, ambience 43 in 22 families, drums 40 in 21 families, film and motion 69, action 47 in 23 families, objects 36 in 26 families, notes 51, synthesizer 14, chip 24, music loops 3, bank 209 in 38 families.

Bank sounds rank under the designs written for the catalogue (prior 0.8, the `pro_` families 0.7); `pop/3` stays reachable through `earshot sfx`. Chip designs answer only requests that ask for chip sound.

**Film and motion, drums, music.** The film-and-motion designs follow measurements of professional motion videos ([motion-sfx-study.md](motion-sfx-study.md)): such films are led by music and add few effects, short, dry, near mono, low or very bright. 55 of the 69 designs are built from real material, and the seed is a performance. Drums: 138 recorded strokes in the public domain, played softest first by velocity; the seed walks through a drum's strokes and `energy` picks softer or harder ones. Music: earshot is a sound-effects tool and does not make music; of twelve written styles, three loops were kept, the other nine are gone, and nothing more is planned.

## Voices

`earshot.synth.voices.table()`: every voice a figure or a note can be played by. The four real instruments are `marimba`, `harp`, `pizzicato` and `felt_piano`; the rest are struck and string models or synthesizer patches. Every voice is in [detail/make-voices.md](../detail/make-voices.md).

## The engines

Learned sounds (`resyn.py`): analysis and resynthesis at the resolution of hearing. Learned beds (`quilt.py`): fresh takes of a texture's models, stitched where the band levels match. Real instruments (`played.py`, `data/notes/`): single notes learned through the learned-sound engine. The other engines are in [detail/make-learned.md](../detail/make-learned.md).

## Recipe: a web page

`earshot make --set ui -o public/sounds --format webm,mp3 --sprite sprite`. Sound only for what the user did on purpose and its outcome. None for what happens by itself or all the time: page load, scroll, animation, pointer crossing links.

## Recipe: a game

Ask for 6–12 takes and pick one at random per play. For a learned design the first takes are its different recordings, then new takes of them; for an invented one, two seeds differ in timing, strike points and events. Single takes are levelled to their own peak, so pick-at-random sets are better made as a set (`"n": 8` in a spec). Rewards are figures, blows are blows.

## Recipe: a film

A logo with notes is asked for in words that name music; "a logo hit" or "a logo reveal" without them gets a short low hit or a swell of air into one (`logo/bag`, `sting/reveal`). Motion films are led by music; give two to five moments a sound and leave the rest to the music. A scene of real footage takes one bed for the place and the real sound of each thing done in it; in a spec the bed comes out 9 to 16 LU under the things.

## Add a design

A design is a function plus what an agent needs to choose it. Put it in a module of `earshot/sounds/` and add the module's name to `registry.MODULES`:

```python
from earshot.sounds.registry import design
from earshot.synth import space, voices

@design('bell/tiny', kind='chime', says=('a tiny bright bell rung once', 'a small high ding'),
        uses=('notify', 'bell'), domains=('ui',), dur=0.6, pitch='E6', axes=('bright', 'energy', 'space'))
def bell_tiny(c, r):
    y = voices.play('hand_bell', c.hz(), vel=0.5 * c.db('energy', 6.0), dur=c.seconds(), r=r, vary=c.vary,
                    bright=c.bright)
    return space.room(y, c.room('studio'), amount=c.space, r=r)
```

`c` holds the controls (`c.hz()`, `c.seconds()`, `c.bright` ... in [-1, 1], `c.lerp(axis, lo, hi)`, `c.db(axis, span)`, `c.vary`, `c.voice`, `c.room()`), `r` is a numpy Generator (every random number comes from it: the same seed gives the same samples). `says` describes the sound as a listener would (never its job), `uses` lists the jobs it plays, `axes` names exactly the axes the function reads, and `allows` lists audit findings that are the design (`rising_glide`, `stacked`, `pre_swell`, `tail`, `truncated`). Return mono `(n,)` or stereo `(n, 2)` at 48 kHz at any level; `render` adds the low cut, the edge fades, the tail trim, the level and the audit. Every design should answer to `energy` and two more axes in a way a listener would agree with, and two seeds should give different, equally good takes.

Learned designs are not written by hand: each is an entry of `earshot/data/resyn/index.json` with its member models, built from CC0 recordings that pass checks for a full band, a natural decay, a clear onset and a single event; the build tool is not in the repository. After adding or changing designs, rebuild the atlas and run `tests/test_sounds_catalogue.py`.

## Detail Files

- `../detail/make-make.md` — options, result lines, pipeline, `--listen`, level, formats, speed, Python, timing.
- `../detail/make-learned.md` — resyn model and stores, controls, performances, credits, engines.
- `../detail/make-sets.md` — the seventeen `ui` roles, ready-made sets, a worked spec, `sounds` listings, `pack` / sprites.
- `../detail/make-recipes.md` — every layer field, `follow` / `scatter` / `level` / `bend` / `pass` / `spin`, ten worked recipes, cookbook rules.
- `../detail/make-request-language.md` — worked request table, worked calls, understanding scores.
- `../detail/make-axes-themes.md` — the full eight-axes table, the full themes table, the theme-dict fields, the minor-scale rule.
- `../detail/make-catalogue.md` — every group's id lists, film-and-motion designs and material, film controls, music loops, drums.
- `../detail/make-voices.md` — every voice with engine, material, range, default and what it sounds like.
- `../detail/make-examples.md` — sprite code, landing-page spec, variations and loops, a scene of real footage.
- `../detail/make.md` — a shorter summary of making sounds.

Open a detail file with `muse.read` when its subject comes up.
