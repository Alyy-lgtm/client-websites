# Listen and film-sound detail

## Listen

Listening needs the `listen` extra. Every command prints a plain-language summary first; `--json` gives the full result and `--out f.json` saves it.

| command | what an agent gets |
|---|---|
| `describe FILE` | what it sounds like: calibrated tags (z) with the closest alternative readings, AudioSet labels, measurements |
| `match FILE QUERY [--alts ...]` | how well a description fits: a z among the vocabulary and a verdict (strong, plausible, weak, no match) |
| `rank QUERY PATHS...` | many candidate files sorted by a description |
| `find FILE QUERY` | the best moments inside a long recording, as trims (start and end in seconds) |
| `compare FILE --refs DIR` / `ab A B` | the nearest reference recordings and typicality; two sounds compared, the differences in words |
| `realness FILE...` | real recording or professionally produced, against code-synthesized, with evidence |
| `timeline FILE [--video V] [--cues C]` | events with time, level and tag, sections, loudness, beat grid, sync of sound to picture cuts and cues |
| `sheet FILE -o out.png` | an annotated picture (frames, sections, events, spectrogram, loudness, sync) for agents that read images |
| `critique FILE [--video V]` | a launch-film scorecard against a profile of 7 professional launch films, with timestamped fixes |
| `profile REFS... -o p.json` | your own reference profile from films you admire |
| `measure FILE` | measurements only, no models: LUFS, true peak, LRA, envelope, spectrum, tempo and key |
| `doctor [--load]` | the install, the models, the data files and the CPU settings |
| `llm FILE --yes-upload` | an optional critique by an audio language model (Gemini), only with your own key and your consent |

Each CLI call is a new process and loads the models first (about 20 to 40 s); `make`, `sounds`, `recipe`, `pack`, `measure`, `sfx` and `kit` load none. For more than a few listening calls use the MCP server, where the models stay loaded, or one Python script with `from earshot import api`. Errors are one line on stderr (`earshot <command>: error: ...`, exit 1).

```
$ earshot match key.ogg "a deep thocky mechanical keyboard press" --alts "a clicky blue switch keyboard" "a mouse click"
  -> strong (z +3.7; would rank #2 among 322 vocabulary descriptions) ...

$ earshot find keys.ogg "a single mechanical key press" --top 4
  0:03.94-0:04.19 (0.24 s stroke, z +4.1 strong); 0:10.60-0:10.86 ...
```

What an agent sees when it listens to a film with `earshot sheet`:

![earshot sheet of the launch film](../docs/media/launch_sheet.png)

## The bank and kits

`earshot sfx`, `earshot kit`; no models, no network. 252 sound effects for code-made films render by id: 183 made by the forge in 34 categories, 51 made for films cut to music (`ui_pop`, `knock`, `cut_hit`, `mallet`, `drip`, `shutter`, `reverse_swell`), three tuned kalimba voices and 15 fitted from CC0 recordings ([docs/CREDITS_FIT.md](../docs/CREDITS_FIT.md)). Their 209 named members are also in the `make` catalogue. Knobs set a length, the time of a whoosh's loudest moment and a pitch; every render is checked. A kit names one sound per role and renders cached takes with their measured onset, peak and end; the `launch` preset sets each role's level over the music and its place against the cut, from measurements of professional films.

```bash
earshot sfx render whoosh_fast/crisp -o w.wav --dur 0.8 --apex 0.32  # a new take aimed at a move
earshot kit init --preset launch -o audio/kit.json                   # calm | crisp | minimal | launch
earshot kit render audio/kit.json --out audio/kit                    # takes + kit.lock.json
```

Every knob, the check, the kit and lock formats and the presets: [docs/SFX.md](../docs/SFX.md). How the cinetic skill uses them: [docs/INTEGRATION.md](../docs/INTEGRATION.md#cinetic-uses-earshot).

## forge: search by listening

An agent writes a sound as code, a recipe of physical synthesis with no recorded audio inside. The forge renders candidates from the recipe's parameters, a critic built from earshot scores each one against named confusions and real reference recordings, model-free measurements (tonal balance, envelope, artifacts) penalise what the models miss, and an evolutionary search keeps the best. The agent reads the critic's words, looks at the spectrograms next to the references, rewrites the recipe and runs it again. `earshot gallery` turns the results into one static listening page. Every number and what is still weak: [docs/FORGE_V2.md](../docs/FORGE_V2.md).

```bash
earshot forge --list
earshot forge keypress --refs path/to/real/keypresses/ --budget 144 --variants 4 --dir made/keypress
earshot gallery out/forge_v2 -o out/gallery/gallery.html     # <category>/final/*.wav, one card per category
```

The reference recordings are licensed and not in this repository: bring your own with `--refs DIR`. Without them the critic runs in designed mode.

In a blind test of five forge sounds next to real recordings, one listener picked the made one 8 times out of 15, which is chance. The search optimises earshot's own models, which can be pleased without the sound getting better: judge a forged sound by the model-free measurements, spectrograms next to the references and a human blind test.

## fit: audio to code

`earshot fit` fits a small synthesis model with readable parameters (ringing modes, tracked partials, a noise gesture, or layers of them) to a recording and writes it as a forge recipe module that renders new takes, variations and morphs. A fit is a derivative of its recording, so it keeps the source's licence. The measurements, the replication benchmark against professional sound effects and the limits: [docs/FIT.md](../docs/FIT.md).

```bash
earshot fit click.wav -o made/click_fit.py --report
earshot fit --morph a.wav b.wav --amount 0.5 -o made/ab_morph.py
```
