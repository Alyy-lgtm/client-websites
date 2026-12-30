# make: options, result lines, level, formats

Detail for [docs/MAKE.md](../docs/MAKE.md#make). The full `make` command: every option, every result line and what to do about it, the pipeline, `--listen` and the sound atlas, level, formats, speed, the Python call, and where the loudest moment lies.

```
earshot make "WORDS" [-o FILE] [--n N] [--seed S] [--theme NAME] [--sound ID] [--pitch NOTE] [--dur S]
             [--voice NAME] [--material NAME] [--bright X] [--hard X] [--ring X] [--size X] [--space X]
             [--width X] [--energy X] [--motion X] [--lufs L] [--mono] [--no-loop] [--listen] [--json] [--out F]
```

```
$ earshot make "a soft success sound for a finance app" -o success.ogg
success.ogg: success/shutter (0.36 s, peak at 0.10 s, -15 LUFS, clean) [success]
also: complete/shutter, success/click, complete/chop
```

```
$ earshot make "a mouse click" -o click.wav --n 2
click_1.wav: click/mouse (0.19 s, peak at 0.01 s, -20 LUFS, clean) [mouse click]
click_2.wav: click/mouse (0.36 s, peak at 0.14 s, -19 LUFS, clean)
also (the pick is a guess: another kind of sound fits almost as well): mouse/squeak (a mouse squeaking), pen/click (a ballpoint pen clicked), switch/small (a small switch flipped). Name one with sound=<id>
```

Each file gets one line: the design chosen, its length, where its loudest moment is (`peak at`, seconds from the start of the file), the note and voice it played (tonal designs), its momentary-max loudness, `seamless loop` for a loop, and `clean` or the audit's warnings. The first line ends with the words that decided, as you wrote them (`[success, chime]`, or `[named]` for `--sound`). Then:

| line | meaning | what to do |
|---|---|---|
| `not in this sound: ...` | sounds or jobs the request named that the chosen design does not cover | ask for them in a second call, or pick from `also` |
| `also: ...` | up to three alternatives: the next ranked designs, then the nearest of the same family, kind or domain | take one with `--sound ID` if the pick does not fit |
| `also (the pick is a guess: ...)` | no job or sound word matched (and, when listening, the request does not clearly sound like the pick), or another kind of sound scored almost as high, or the thing or what it does is a word earshot does not know (`earshot makes no dial up modem; dial/click is only the nearest sound it has`); alternatives come from other families first, each with the start of its description | name one with `--sound ID`, describe the sound by what it is made of instead of by its name, or tell the user that this thing is missing |
| `no rain on a tarp: rain/tent is the nearest surface; also: ...` | the sound exists, but not on the surface, ground or place said after "on", "in", "against" or "into"; the pick is the same sound on the nearest surface it has | leave it, or name another surface with `--sound ID` |
| `not followed: "slow"; this sound has no control of its speed ...` | a control the request asked for that this design does not have; the line says what it does instead. A word that named the design ("fast" in "a fast whoosh") is never listed | leave it, or ask for a design that has that control |
| `0.43 s, not the 2 s asked: a single struck sound rings as long as it rings` | a length a one-shot cannot keep | leave it, or ask for a whoosh, a figure or a bed |
| `a cut of 4 s, not a loop: the shortest seamless loop of this sound is 8.00 s` | an ambience asked shorter than its shortest loop: the length asked, cut from the bed with a 30 ms fade in and a fade out (10% of it, at most 0.5 s) | say "a seamless loop of ..." if it must repeat |
| `a seamless loop of 8.00 s, the shortest this sound has; 4 s was asked ...` | the request said "loop" or "seamless": the seam wins over the length | nothing, or drop "loop" for a cut |
| `8.57 s: a music loop is whole bars, and these are the nearest to the 8 s asked` | a music loop keeps its bar grid | nothing |
| `9.87 s, shorter than the 10 s asked: the longest this sound is made` | a looping design came out shorter than the length asked | nothing, or ask for a loop |
| `3 knocks 1.5 s apart: 3.25 s, not the 10 s asked (knocks further apart than 1.5 s are no longer one action)` | a counted action whose events cannot fill the length asked: they are played at the widest (or closest) gap a person keeps, or a countdown at one a second, and the file is as long as that | nothing, or ask for more or fewer events |
| `not understood: ...` | words that matched nothing in the catalogue or the lexicon | rephrase if they mattered |
| `x.mp3: a loop in mp3 has a gap at its seam ...` | a single `make` of a loop to mp3 or m4a | write loops as ogg, webm, wav or flac |
| `  a loop: flac instead of mp3, which leaves a gap at the seam` | in a set with several formats, a loop was written as flac in place of mp3 / m4a | nothing |
| `  same design as NAME: ask for a different one with "sound" (the nearest: ID)` | in a set, two names got the same sound | in your own spec: give the second one `"sound": ID`, or reword its `want` |
| `  another recording of ID than NAME: recording N of M` | in a set, two names play different recordings of one learned design (toggle_on and toggle_off, back and next in `ui`) | nothing: the pair is meant |
| `heard as: '...' (z +x.x, verdict)` | with `--listen` only | |
| `not listened: ...` | `--listen` was asked and the model or the atlas is missing | `earshot doctor` |

A guess, as `make` writes it (the alternatives without a guess stay bare ids):

```
$ earshot make "a frobnicating zorp" -o x.wav
x.wav: thump/soft (0.09 s, peak at 0.02 s, -19 LUFS, clean)
also (the pick is a guess: earshot makes no frobnicating zorp; thump/soft is only the nearest sound it has): knock/wood (a knock on a wooden block), drill/electric (an electric drill whirring), whoosh/soft (a soft short whoosh). Name one with sound=<id>
build it from parts: earshot recipe --example
not understood: frobnicating, zorp
```

| option | what it does |
|---|---|
| `-o FILE` | the file; its extension picks the format (wav, flac, ogg, mp3, m4a, webm). None: `<family>_<name>.wav` here |
| `--n N` | N takes on seeds S .. S+N-1, written `name_1 .. name_N`; "three variations" in the words does the same. For a learned design these are its other recordings first |
| `--seed S` | another take of the same sound (default 0); the same arguments always give the same samples |
| `--sound ID` | a design id from `earshot sounds` instead of the ranking; the words still set feel and numbers |
| `--theme NAME` | a theme preset ([Themes](../docs/MAKE.md#themes)): voice, key, room and axis offsets shared by a product's sounds |
| `--pitch` | a note (`C5`) or Hz. Overrides the words |
| `--dur` | seconds: how long a figure of notes sounds, the hold of a pad, the length of a loop (each has a shortest one) or a whoosh; a learned sound within 0.6-1.8 times its natural length; a counted action ("three knocks", footsteps) is a file of that length with its events spread over it; a single struck sound rings as it rings and says so; an ambience asked shorter than its shortest loop is a cut, not a loop (unless the words say "loop"); a music loop keeps whole bars |
| `--voice` | the instrument or patch of a tonal sound ([Voices](../docs/MAKE.md#voices)); a voice asked for by name is always played |
| `--material` | what a tap, click or knock is made of; on a tonal sound without a voice it picks the voice made of it (wood: marimba, glass: glockenspiel, metal: vibraphone, soft: felt_piano, digital: glass_pluck, retro: square_lead) |
| `--events N` | for a thing a person does several times in a row (footsteps, a knock, typing, coins, keys, clinking glasses): 1 = one event, 2 or more = the action with that many events; without it the words decide ([Performances](../docs/MAKE.md#learned-sounds)) |
| `--bright` ... `--motion` | the axes, -1 .. 1, added to what the words say ([The eight axes](../docs/MAKE.md#the-eight-axes)) |
| `--lufs L` | a momentary-max loudness instead of the default level |
| `--mono` | sum to one channel |
| `--no-loop` | an ambience once, with a fade in and out, instead of a seamless loop |
| `--listen` | also rank by how each design sounds (the sound atlas, below) and say what the result is heard as |
| `--json` | the full result: files, chosen id, `why`, `also`, `not_in_sound`, `unknown`, every take's measurements, audit and, for a learned design, the recording it played (`member`) |
| `--out F` | also write that JSON result to the file F |

**What happens.** `earshot.brief` reads the words into a brief (the thing, job or sound, the feel as axis offsets, a material or voice, numbers, the key); `brief.rank` scores every design; the best is rendered with those controls (`earshot.sounds.registry.render`), finished (low cut at 25 Hz, leading silence dropped, a 0.4 ms fade-in, the silent end trimmed and faded, the level below) and audited by `forge.sfx.check` (clicks, cut tails, clipping, DC, comb ring, a pitch that climbs more than 4 semitones, a hit with stacked attacks or a build before it; findings a design declares as its own, such as a power-up's rising pitch, are notes). A take that fails is rendered again on seed + 101, + 202, + 303; if all four fail the first is written and its line names the warnings. A request that matches nothing is no error: it gets the nearest sound there is, and the guess line says that it is only that.

**`--listen` and the sound atlas.** `earshot/data/sounds_atlas.npz` (numbers only) holds a CLAP embedding of every design's default render and of its own descriptions. With `--listen`, the request's CLAP text embedding is scored against it (a z per design over the whole atlas) and blended into the ranking (`earshot.brief.blend`): a named job keeps its word-based winner, a request that only describes a sound is decided by how the designs sound, and the hard filters (chip sound, loop, a job ruled out) still hold. The written sound is then matched (`earshot match`) against the request and its own descriptions, and the result gains `heard as: '<the description that fit best>' (z +x.x, verdict)`. It loads CLAP once (20-40 s); the MCP server's `make` blends the atlas in without being asked once the model is loaded in that process. `make --set` and `make_set` rank by words only. The atlas must be rebuilt after designs are added or changed: `python -m earshot.sounds.atlas build --work DIR`, repeated until it says it is done (`python -m earshot.sounds.atlas status` checks it). The `heard as` line is what a model hears, not a judgement of quality: judgements by ear did not follow the models' scores ([VALIDATION.md](../docs/VALIDATION.md#listening-by-ear)).

**Level.** A single sound is set to a true peak of -1 dBFS, but no louder than a momentary-max loudness by kind: -14 LUFS, pads and textures -18, ambience beds -22, music loops -16. A dense sound at full peak is far louder than a tap at full peak, so short sounds are brought forward: a one-shot under 1 s whose one spike would hold its body far down is raised by up to 14 dB, until its loudest 5 ms sit 3.5 dB under the peak, and the spike above is folded over smoothly rather than limited, so the strike stays as bright as it was (`master.finish`, `registry.LIFT`). An ambience bed held under its cap by a few peaks (a fire's cracks) is raised the same way by up to 8 dB. `--lufs` sets the momentary-max loudness exactly, with the peaks limited to -1 dBFS. Files are 48 kHz stereo unless `--mono`; every file starts when its sound does (within 2 ms) and ends faded, never cut.

**Formats.** wav and flac are written directly (24-bit; 16-bit wav in a set) and are lossless; ogg (Vorbis, 96k), mp3 (128k), m4a (AAC, 96k) and webm (Opus, 64k) go through ffmpeg, which must be on PATH for them. For the web: Ogg Vorbis does not play in Safari before 18.4, so write `webm,mp3` (or `webm,m4a`) and let the browser take the first it can play. Loops: mp3 and m4a encoders pad the start and end and record it only in a note some players ignore, so a loop written as mp3 or m4a has a gap at its seam there. A single `make` to mp3 or m4a warns; a set with several formats writes its loops as flac in place of mp3 / m4a. Write loops as ogg, webm, wav or flac.

```
$ earshot make "campfire" -o fire.mp3 --dur 16
fire.mp3: fire/camp (16.00 s, peak at 14.33 s, -23 LUFS, seamless loop, clean) [campfire]
also: fire/large, fire/small, fire/whoosh
fire.mp3: a loop in mp3 has a gap at its seam in players that ignore the encoder's padding note; for loops use ogg, webm, wav or flac
```

**Speed** (one thread, no models): a one-shot takes about a second plus Python start-up. A learned ambience bed renders in 1.0-1.7 s of CPU per second of sound, so a 30 s bed takes 30-50 s; the beds from rules are faster.

In Python: `from earshot.make import make; make('a door shutting', 'door.wav', size=0.3)` returns the same result as a dict (`summary`, `sound`, `files`, `why`, `also`, `not_in_sound`, `unknown`, `takes`, and `heard` with `listen=True`). `make()` also takes `sr` and `bits` for the written file.

Every take (`takes` in Python, `--json`, the MCP result) also says where things happen, in seconds from the start of the file: `peak_s` (the loudest moment), `onset_s` (where the sound starts to be heard) and, for a row of events (footsteps, knocks, `--events N`), `events_s` (each event's start); the plain line shows the peak. The hit goes on the frame at t: start the file at t minus `peak_s`. "a whoosh for a transition" answered `whoosh/sweep (0.42 s, peak at 0.30 s, ...)`: for its loudest moment on 12.000 s, start it at 11.70 s. A whoosh's loudest moment goes on the fastest frame of the move; a riser ends on its loudest moment, so it starts its own length before the reveal.
