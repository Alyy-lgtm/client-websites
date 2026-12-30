# earshot

earshot makes sound effects for a coding agent, which cannot hear them. The agent asks in words; earshot answers from a catalogue of 922 designs in 384 families, most of the realistic ones recorded things rebuilt in code, and renders a new take of the best one. When the catalogue has no such thing, the answer says so plainly, and `earshot build` makes it from recorded parts: the agent names the parts, earshot finds a recording for each, lays them out as a recipe and listens to the result with its own ears (a listening model) to say how well it fits and what is still off. earshot also listens to any sound file and describes it in words and numbers.

It is made for agents such as Claude Code, which write the code of interfaces, games and films, and for the people who work with them. It runs on your own computer's CPU as a command line, a Python package, an MCP server and a Claude Code plugin, and every sound it makes is yours to use.

```
$ earshot make "three variations of a footstep on gravel" -o step.ogg
step_1.ogg: step/pebbles (0.51 s, peak at 0.10 s, -15 LUFS, clean) [gravel, footstep]
step_2.ogg: step/pebbles (0.40 s, peak at 0.07 s, -16 LUFS, clean)
step_3.ogg: step/pebbles (0.60 s, peak at 0.02 s, -16 LUFS, clean)
played: one event; the action: events=<n> or say it ("footsteps", "knocking", "three knocks")
also: step/gravel, step/floorboard, step/heels
```

```bash
npx skills add Leonxlnx/earshot                                   # the agent skills
pip install "earshot @ git+https://github.com/Leonxlnx/earshot"   # the tool
```

The three files are three different real footsteps, each a new take rendered from public-domain recordings of steps on gravel.

Install from GitHub: the name `earshot` on PyPI belongs to another project. [The earshot site](https://leonxlnx.github.io/earshot-site/) plays all 922 sounds.

What is in the box: **making sounds** (`earshot make`, 922 designs in 384 families, 309 learned from 692 public-domain recordings, no audio file in the repository, ready-made sets in one call); **building what is missing** (`earshot build`, recipes, a cookbook of 99); **listening** (an extra: what a file sounds like, fit to a description, best moments, recorded vs synthesized); **film sound** (a bank of 252 effects stored as code, kits, `forge`, `fit`); and an MCP server with 20 tools, a Claude Code plugin with two commands, and two agent skills.

## Install

Python 3.10 or newer, CPU only. ffmpeg on PATH is needed only to write ogg, mp3, m4a and webm (wav and flac are written without it) and to read video.

The base install makes sounds: `make`, `make_set`, `sounds`, recipes, the sound bank and film kits, and `pack`, on the command line, in Python and as MCP tools. It brings numpy, scipy, soundfile, soxr and numba (about 350 MB installed) and no model; nothing is downloaded when a sound is made. The first sound of a fresh install takes longer: numba compiles the synthesis loops once and keeps them on disk.

```bash
pip install "earshot @ git+https://github.com/Leonxlnx/earshot"
earshot make "a soft success sound" -o success.wav
```

Extras, named in the brackets (`earshot[listen,mcp]`): `mcp` (the MCP SDK), `listen` (torch, transformers, librosa; the two listening models, about 1.1 GB to download, about 2.2 GB on disk, downloaded on first use), `measure` (librosa), `images` (matplotlib, pillow), `llm` (requests; the optional Gemini critique, your own API key) and `all` (every extra). Install torch from the CPU index before the listen extra on Linux. Extras, models and pinned revisions, offline mode, settings and the clone install are in `detail/install.md`.

## Make sounds

`earshot make` reads a request, ranks the catalogue, renders a new take of the best design, checks it without models (clicks, cut tails, clipping, DC) and writes the file. It loads no model and takes a few seconds for a one-shot.

The first line of each file is the result: the design chosen, the length, where the loudest moment is (`peak at`), the loudness, `seamless loop` for a loop, `clean` or what the check found, and the words that decided. `also` gives three alternatives, to be taken with `--sound ID`. A request that names something the catalogue does not have still gets a file, and the answer says so — `earshot makes no fire alarm; timer/done is only the nearest sound it has` — with three starting points and the `earshot build` line that builds it. Lines such as `not followed`, `not in this sound` and `not understood` name what the request asked that this sound does not do. Every line and option: [docs/MAKE.md](docs/MAKE.md).

### How to ask

Name the thing, the job or the sound first; then feelings, material and numbers. Feelings are offsets on eight axes (bright, hard, ring, size, space, width, energy, motion). Negation and comparison work ("the opposite of a success sound" -> `error/knock`). What follows "on" or "in" is where the sound happens; a surface it lacks gets the nearest and says so. A plural, action word, count or length plays the action ("footsteps on gravel" is a walk, "a footstep" is one step); a singular or "a single" is one event. Voice is the instrument for a tonal sound when the words ask for music; material picks it (wooden: a marimba), and "8-bit"/"retro"/"chiptune" allow only chip sound. Numbers set length, gap, pitch, key, takes and events. Ambience loops by default; "no loop" renders it once with fades. Options win over words: `--pitch`, `--dur`, `--voice`, `--events`, `--lufs`, `--bright` ... `--motion` (-1 to 1), `--sound ID`. Full grammar in `detail/make.md`.

### What it can make

`earshot sounds` lists every design (`--search`, `--domain`, `--family` narrow it). Ids are `family/name`: what the sound is, then its character. The groups — learned things (309), interface (29), interface and game figures (45, plus 3 ticks), ambience (43), film and motion (69), drums (40), chip (24), action and objects (83), notes and synthesizer (51 and 14), music loops (3), the bank (209) — with how each is made and examples, are in `detail/make.md`.

A learned design is not a recording played back. earshot keeps each recording as numbers (the level of 56 bands every 2 ms, how tonal each band is, the stereo image) and renders a new take with fresh noise and the request's controls. Seeds 0, 1, 2 walk through a design's recordings, the fullest clean one first. When a learned design and an invented one answer the same request, the learned one wins; of 34 pairs that are the same thing (`knock/door` and `door/knock`), a request naming the thing gets the learned one.

### Sets for an app, a game or a film

A ready-made set makes the sounds a kind of product needs in one call: `ui` (17 interface sounds), `game` (22: menus, rewards, jingles, actions), `arcade` (16 chip sounds) and `film` (17 motion-design sounds). Every one-shot is as loud as it is made alone, turned down only so none lies more than 2.5 dB over the quietest. A JSON spec adds your own sounds or lists only your own (`make --spec sounds.json`, MCP `make_set`).

Every `ui` sound is a thing a hand does, with no instrument: a mechanical key for a tap, a page for next/back, a drawer for open/close, a shutter for success, knocks for notification, warning and error. A theme (`soft`, `glass`, `wood`, `felt`, `tine`, `metal`, `electric`, `digital`, `retro`, or `{"base": "wood", "key": "D"}`) gives a family one voice, key and room; with a theme named, `ui` plays tonal figures in that voice instead. `film` is cut to measurements of professional motion videos and plays small real actions, no instrument. Examples and roles are in `detail/make.md`.

### Files

Formats follow the extension: wav and flac directly; ogg, webm, m4a and mp3 through ffmpeg. For the web write `webm,mp3`: Ogg Vorbis does not play in Safari before 18.4. Output is 48 kHz stereo, or `--mono`. `--sprite sprite` on a set, or `earshot pack FOLDER -o sprite.webm`, lays every sound in one file with a howler.js map. Ambience beds and music loops are seamless; a learned bed is stitched from pieces of its recording and has no loop point at all. A single sound peaks at -1 dBFS true peak and no louder than -14 LUFS momentary (ambience -22, music loops -16); `--lufs` sets it. The same arguments give the same samples; `--seed` and `--n` give other takes.

## Build what is missing

`earshot build` makes a sound the catalogue lacks out of recorded parts, with earshot as the ears. An agent names the parts in plain phrases; earshot finds a recording for each, writes its layer from the words (how many, when, how long, moving, getting louder, lower, far) and says which design each part became and which words it did not understand. Without `--part` it drafts the parts itself. It renders the recipe, hears it with the listening model, tunes its numbers in a seeded search, and writes `x.wav` and `x.recipe.json`. A build takes about a minute; without the listen extra it drafts, renders, audits and measures, and says that it did not hear. No model generates audio: the listening models only judge.

`fit` is the listening model's z for the words beside the design `make` would hand over. "Sounds like it" needs the sound clean, a z of at least 3.0 and 1.0 over that design, and no objection from a second ear (the AudioSet tagger); otherwise it is "a sketch". `still off` names the recipe field to change; `build "..." --recipe x.recipe.json` hears an edited recipe again. Full loop in [docs/BUILD.md](docs/BUILD.md); a worked example is in `detail/build.md`.

A recipe is the small JSON form a build writes, and an agent can write one by hand: layers of the catalogue's recordings, moved in pitch, cut, filtered, repeated, scattered (one clap becomes applause), drawn over time in level and pitch, carried past the listener, pulsing or drawn longer, with noise for air and a low sine for weight (`earshot recipe --example` prints the form; `earshot make --recipe roar.json -o roar.wav` renders it). The cookbook (`earshot recipe --list`) holds 99 recipes: 59 answer a request for their thing on their own, 40 are sketches an answer names only as a starting point. When the catalogue has a recording of the thing itself, the recording answers. Every field: [docs/MAKE.md](docs/MAKE.md#when-earshot-has-no-such-sound-build-it).

## Listen

Listening needs the `listen` extra. Every command prints a plain-language summary first; `--json` gives the full result and `--out f.json` saves it. The commands are `describe`, `match`, `rank`, `find`, `compare` / `ab`, `realness`, `timeline`, `sheet`, `critique`, `profile`, `measure` (no models), `doctor` and `llm` (an optional Gemini critique, only with your own key and consent).

Each CLI call is a new process and loads the models first (about 20 to 40 s); `make`, `sounds`, `recipe`, `pack`, `measure`, `sfx` and `kit` load none. For more than a few listening calls use the MCP server, where the models stay loaded, or one Python script with `from earshot import api`. Full table and examples are in `detail/listen-film.md`.

## Film sound: bank, kits, forge, fit

**The bank and kits** (`earshot sfx`, `earshot kit`; no models, no network). 252 sound effects for code-made films render by id: 183 made by the forge in 34 categories, 51 made for films cut to music, three tuned kalimba voices and 15 fitted from CC0 recordings; their 209 named members are also in the `make` catalogue. Knobs set a length, a whoosh's loudest moment and a pitch; every render is checked. A kit names one sound per role and renders cached takes with measured onset, peak and end; the `launch` preset sets each role's level over the music and its place against the cut, from measurements of professional films.

**forge: search by listening.** An agent writes a sound as code, a recipe of physical synthesis with no recorded audio inside. The forge renders candidates, a critic built from earshot scores each against named confusions and real reference recordings, model-free measurements penalise what the models miss, and an evolutionary search keeps the best. The agent reads the critic's words, looks at the spectrograms next to the references, rewrites the recipe and runs it again. `earshot gallery` turns the results into one static listening page. Reference recordings are licensed and not in this repository: bring your own with `--refs DIR`; without them the critic runs in designed mode. In a blind test of five forge sounds, one listener picked the made one 8 times out of 15, which is chance — judge a forged sound by the model-free measurements, spectrograms and a human blind test. Every number: [docs/FORGE_V2.md](docs/FORGE_V2.md).

**fit: audio to code.** `earshot fit` fits a small synthesis model with readable parameters to a recording and writes it as a forge recipe module for new takes, variations and morphs; a fit keeps its recording's licence.

## Use it from an agent

### MCP server

The server needs the `mcp` extra; making tools need nothing more, listening tools need the `listen` extra (they answer with the install command until it is there). The 20 tools are `make`, `make_set`, `sounds` (no models); `build` (with `parts`); `measure`, `describe`, `match`, `rank`, `find`, `compare`, `ab`, `realness`, `timeline`, `sheet`, `critique`, `doctor`, `llm_critique`; and the bank, `sfx_list`, `sfx_render`, `kit_render`. Models load on the first listening call and stay loaded; once they are, `make` also ranks by how the designs sound. `llm_critique` reads `GEMINI_API_KEY` from the environment; never write a key into a file. Setup is in `detail/agent-validation.md`.

### Claude Code plugin

The repository is also a Claude Code plugin and its own marketplace. Install the tool first with the `mcp` extra: the plugin starts the `earshot` on your PATH and installs nothing itself. Then `/plugin marketplace add Leonxlnx/earshot` and `/plugin install earshot@earshot`. It brings the two skills, the MCP server (`earshot mcp`, `EARSHOT_THREADS=3`; skip `claude mcp add` then) and two commands: `/earshot:make WORDS` makes one sound into the project, `/earshot:make-set ui|game|arcade|film [theme]` a whole set.

### Python

```python
from earshot.make import make
make('a door shutting', 'door.wav')   # the same result as the CLI, as a dict
from earshot import api               # api.make, api.rank, api.critique, ...
```

`catalogue.render('step/heels', seed=1)` returns stereo float64 at 48 kHz; `meta['member']` says which recording. Full examples are in `detail/agent-validation.md`.

### Agent skills

Two skills ship in `skills/`; `npx skills add Leonxlnx/earshot` installs them, or copy them into `~/.claude/skills/` (or a project's `.claude/skills/`). `skills/earshot` covers making sounds and listening (how to ask, read the answer, build what is missing, which command answers which question and when not to trust it). `skills/real-sound` is a process for realistic soundtracks for code-made films from real licensed recordings: sourcing with licence checks, a music edit, a JSON sound design, a mixer, measured checks, mastering, credits and mux.

## How good is it

Every number comes with its method in [docs/VALIDATION.md](docs/VALIDATION.md). No listening model decides whether a made sound is good: earshot's own models did not predict how a person rated its sounds. Takes of learned recordings were judged by ear by the maintainer, not blind, as good as the recordings themselves; chip sound, the soft tonal figures, rain on a window and the forest bed passed. Sounds invented from formulas for real things, most music beds, the drums invented from physics and bell or glass timbres for interface sounds failed, which is why realistic sounds are learned from recordings now.

On five development sets the first pick is right for 91.8 to 96.8 % of requests and one of the top three for 95.9 to 99.1 %; on 220 held-out requests written by someone who never saw the catalogue, 69.1 % and 76.4 %. A "strong" match verdict (125 held-out real recordings) is the right kind of sound 98 % of the time and the exact variant 61 %. Real against code-synthesized: held-out ROC-AUC 0.92; firm verdicts call 6.7 % of real clips synthesized and 5.5 % of synthesized clips real. 93 % of the sound effects in a 60 s film mix are found as events (89 % of the quiet ones under music); a 60 to 90 s film takes about 1.5 minutes on a laptop CPU. Each reference film critiqued against the other six falls in range on 86 % of the launch-scorecard metrics (baseline about 71 %). For 30 things the catalogue lacks, 29 builds fit the words better than what `make` hands over. Full validation notes are in `detail/agent-validation.md`.

## Limits

`make` chooses and shapes designs from a fixed catalogue. It makes no speech, singing or melodies, and plays instruments only as single notes and short figures; realistic sounds exist only for things someone recorded and put in the public domain. A mood description is understood less well than one that names the sound, and a pick without a guess line can still be wrong. `build` is not a way to any sound: it works for textures of many similar events and for pulsing (a swarm, a campfire, a purr; applause stays a sketch), not for rain or hail on a new surface, a vehicle passing built from another motor, voices or pure tones; its fit comes from a listening model, not a person's ear, and the second ear also objects to some real recordings. Through two open models and measurements, loudness, timing and "is this the kind of sound I asked for" on single sounds are trustworthy; tags inside a busy mix, genre and mood are hints; taste, emotion, licences and speech content it cannot judge. Everything it does not make and cannot judge: [docs/LIMITS.md](docs/LIMITS.md).

## History

**1.0** adds making sounds (`make`, `make --set`, `sounds`, `build`, recipes, `pack`, the catalogue, the plugin). **0.4** added the launch-film bank (51 sounds, the `launch` kit preset) and re-made `fit`; [the 0.4 launch film](https://github.com/Leonxlnx/earshot/releases/tag/v0.4.0) uses bank takes placed with the launch kit. **0.3** added the bank (`sfx`, `kit`); **0.2** added forge v2 and `fit`; **0.1** was the listening tools, the first forge, the MCP server and the two skills. Every change: [CHANGELOG.md](CHANGELOG.md).

## Licence

MIT for the code (see [LICENSE](LICENSE)). Everything earshot renders (`make`, `sfx`, `kit`, `forge`) belongs to whoever rendered it: free for any use, commercial too, without credit. The learned sounds, beds, drums and instrument notes come from public-domain recordings (BigSoundBank, Kenney, VCSL, VSCO-2 CE, Karoryfer and CC0 Freesound uploads), each credited in the `CREDITS.md` next to its numbers. The models are downloaded under their authors' licences: CLAP Apache-2.0, AST BSD-3-Clause. No audio or video is stored here; the learned sounds are numbers analysed from public-domain recordings, and the evaluation data is not redistributed. The repo map is in `detail/agent-validation.md`.

## Detail Files

- `detail/install.md` — extras, uv/clone installs, listening models, offline mode, settings. Open with `muse.read` when installing or debugging a model cache.
- `detail/make.md` — request grammar, catalogue table, learned sounds, the `ui` set example, `film` roles, themes, file formats and loudness. Open with `muse.read` when asking for a sound or building a set.
- `detail/build.md` — the stampede build, fit verdict and tuning loop, recipes and the car-crash example. Open with `muse.read` when building a missing sound or editing a recipe.
- `detail/listen-film.md` — listen command table, match/find examples, the sheet illustration, bank, kit, forge and fit commands. Open with `muse.read` when listening or working on film sound.
- `detail/agent-validation.md` — MCP setup, plugin, Python examples, agent skills, validation numbers, history, repo map and licence credits. Open with `muse.read` when wiring earshot into an agent or working on the repository.
