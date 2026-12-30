# Agent use, validation, history, repo map, licence

## MCP server

The server needs the `mcp` extra; its making tools need nothing more, and the listening tools need the `listen` extra (they answer with the install command until it is there).

```bash
claude mcp add earshot --scope user -e EARSHOT_THREADS=3 -- earshot mcp     # uv or pip install
claude mcp add earshot --scope user -e EARSHOT_THREADS=3 -- /path/to/earshot/.venv/bin/python -m earshot mcp   # clone
```

Or in any client's `.mcp.json`:

```json
{"mcpServers": {"earshot": {"command": "/path/to/earshot/.venv/bin/python", "args": ["-m", "earshot", "mcp"],
  "env": {"EARSHOT_THREADS": "3"}}}}
```

The 20 tools: `make` (a request, or a design by id, or a recipe), `make_set` and `sounds` (no models); `build` (with `parts`; its ears need the `listen` extra); `measure`, `describe`, `match`, `rank`, `find`, `compare`, `ab`, `realness`, `timeline`, `sheet`, `critique`, `doctor` and `llm_critique`; and the bank, `sfx_list`, `sfx_render` and `kit_render`. Models load on the first listening call and stay loaded; once they are, `make` also ranks by how the designs sound and `build` does not load them again. On a slow machine start Claude Code with `MCP_TIMEOUT=60000`. The optional `llm_critique` tool reads `GEMINI_API_KEY` from the environment; never write a key into a file.

## Claude Code plugin

The repository is also a Claude Code plugin and its own marketplace. Install the tool first with the `mcp` extra (above): the plugin starts the `earshot` on your PATH and installs nothing itself. Then, in Claude Code:

```
/plugin marketplace add Leonxlnx/earshot
/plugin install earshot@earshot
```

It brings the two skills, the MCP server (`earshot mcp` with `EARSHOT_THREADS=3`; skip `claude mcp add` then) and two commands: `/earshot:make WORDS` makes one sound into the project, `/earshot:make-set ui|game|arcade|film [theme]` a whole set.

## Python

```python
from earshot.make import make, make_set
make('a door shutting', 'door.wav')                                    # the same result as the CLI, as a dict
make_set('ui', out='public/sounds', fmt='webm,mp3', sprite='sprite')
from earshot.build import build
build('a stampede of horses', out='stampede.wav', parts=['hundreds of hoofbeats, for 6 s, getting louder'])
from earshot import sounds as catalogue
y, meta = catalogue.render('step/heels', seed=1)    # stereo float64 at 48 kHz; meta['member']: which recording

import earshot
earshot.describe('whoosh.wav')
earshot.find('typing.ogg', 'a single isolated key press')
from earshot import api   # everything in one namespace: api.make, api.rank, api.critique, api.realness_many, ...
```

## Agent skills

Two skills ship in `skills/`. `npx skills add Leonxlnx/earshot` installs them; or copy them into `~/.claude/skills/` (or a project's `.claude/skills/`).

- **`skills/earshot`**: how an agent makes sounds with earshot (when a page, a game or a film needs a sound, how to ask, how to read the answer, how to build what is missing) and how it listens: which command answers which question and when not to trust it.
- **`skills/real-sound`**: a process for realistic soundtracks for code-made films from real licensed recordings: sourcing with licence checks, a music edit, a JSON sound design, a mixer, measured checks, mastering, credits and mux. earshot chooses, trims and verifies the sounds.

## How good is it

Every number below comes with its method in [docs/VALIDATION.md](../docs/VALIDATION.md).

- **Made sounds.** No listening model decides whether a made sound is good: earshot's own models did not predict how a person rated its sounds. The sounds were judged by ear by the maintainer on listening pages that were not blind. Takes of learned recordings were judged as good as the recordings themselves; chip sound, the soft tonal figures, rain on a window and the forest bed passed. Sounds invented from formulas for real things (footsteps, punches, explosions, doors), most music beds, the drums invented from physics and bell or glass timbres for interface sounds failed, which is why realistic sounds are learned from recordings now. The sounds built last (the interface set, the film and motion hits, the newer learned things and beds, the recipes and builds) have been measured but not yet judged by anyone.
- **Builds**, judged by the listening model, not by a person: rebuilt from other recordings, things the catalogue has came out near their real design for textures of many similar events and for pulsing (a purr, a swarm, a boiling pot, a campfire); `earshot build applause` prints "a sketch: not clearly it yet" (z +4.69 against +4.50 for the catalogue's applause, 1.0 more is asked); rain and hail on a new surface and a vehicle passing built from another motor did not. For 30 things the catalogue lacks, 29 builds fit the words better than what `make` hands over ([docs/BUILD.md](../docs/BUILD.md#how-well-it-does)).
- **Understanding requests.** On five development sets the first pick is right for 91.8 to 96.8 % of the requests and one of the top three for 95.9 to 99.1 %. On 220 held-out requests written by someone who never saw the catalogue, scored once on an earlier reader, 69.1 % and 76.4 %. Requests that name the thing or the job do far better than descriptions of a mood.
- **Matching descriptions** (125 held-out real recordings): a "strong" verdict is the right kind of sound 98 % of the time and the exact variant 61 % of the time.
- **Real against code-synthesized**: held-out ROC-AUC 0.92 with whole sound families held out; firm verdicts call 6.7 % of real clips synthesized and 5.5 % of synthesized clips real.
- **Listening through a soundtrack**: 93 % of the sound effects in a 60 s film mix are found as events (89 % of the quiet ones under music). A 60 to 90 s film takes about 1.5 minutes on a laptop CPU.
- **Launch scorecard**: each reference film critiqued against the other six falls in range on 86 % of the metrics (the no-overfit baseline is about 71 %).

## History

- **1.0** adds making sounds: `make`, `make --set`, `sounds`, `build`, recipes, `pack`, the catalogue learned from public-domain recordings, and the Claude Code plugin.
- **0.4** added the sound of music-led launch films to the bank (51 sounds, the `launch` kit preset) and re-made `fit` against professional sound effects. [The 0.4 launch film](https://github.com/Leonxlnx/earshot/releases/tag/v0.4.0) uses bank takes placed with the launch kit.
- **0.3** added the bank of sound effects stored as code (`sfx`, `kit`).
- **0.2** added forge v2 and `earshot fit`.
- **0.1** was the listening tools, the first forge, the MCP server and the two agent skills.

Every change: [CHANGELOG.md](../CHANGELOG.md).

## Repo map

```
earshot/            the package: CLI, Python API, MCP server, CPU model wrappers
  make.py           earshot make / sounds: a request in words -> a design rendered and written; make_set for sets
  brief.py          reading a request: things, jobs, sounds, surfaces, feelings as axes, voice, numbers, key
  recipe.py         recipes: a sound built from the catalogue's parts
  build.py          earshot build: parts in words -> a recipe, rendered, heard and tuned
  pack.py           earshot pack: many sounds in one file with a howler-style map
  sounds/           the catalogue: registry, themes, sets, the lexicon, the design modules
  synth/            the engines: learned sounds, stitched beds, real instruments, performances, struck and string
                    models, synthesizer, drums, chip, textures, music; the shared rooms, finishing, file formats
  data/resyn/       the learned sounds: one model per recording (numbers), index.json, CREDITS.md
  data/textures/    the learned ambience textures; data/drums/ the drum strokes; data/notes/ the instrument notes
  data/recipes/     the cookbook
  forge/            make sounds in code by listening: DSP building blocks, critic, search; fit/, bank/, kits/
  gallery.py        the static listening page
skills/earshot/     agent skill: how to make sounds and listen with earshot
skills/real-sound/  agent skill: real-recordings soundtracks
docs/               MAKE, BUILD, VALIDATION, LIMITS, FORGE_V2, FIT, SFX, the motion-sound study, design notes
.claude-plugin/     the Claude Code plugin and its marketplace; commands/: /earshot:make, /earshot:make-set
eval/               evaluation scripts and results per area (see eval/README.md)
tests/              pytest: fast by default, no models; --slow loads the models and renders the long designs
```

No audio or video is stored in this repository. The learned sounds are numbers analysed from public-domain recordings, not the recordings. The evaluation data (licensed recordings and third-party films) is not redistributed; only derived numbers are committed.

## Licence

MIT for the code (see [LICENSE](../LICENSE)). Everything earshot renders (`make`, `sfx`, `kit`, `forge`) belongs to whoever rendered it: free for any use, commercial too, without credit. The learned sounds, beds, drums and instrument notes come from recordings in the public domain (BigSoundBank, Kenney, VCSL, VSCO-2 CE, Karoryfer and CC0 uploads on Freesound, all CC0 or an explicit public-domain dedication), each recording credited in [earshot/data/resyn/CREDITS.md](../earshot/data/resyn/CREDITS.md), [earshot/data/textures/CREDITS.md](../earshot/data/textures/CREDITS.md), [earshot/data/drums/CREDITS.md](../earshot/data/drums/CREDITS.md) and [earshot/data/notes/CREDITS.md](../earshot/data/notes/CREDITS.md); CC0 asks for no credit, and the files keep it anyway. The bank's fitted sounds come from CC0 recordings ([docs/CREDITS_FIT.md](../docs/CREDITS_FIT.md)); a fit you make of your own recording carries that recording's licence. The models are downloaded from their authors under their own licences: CLAP (`laion/larger_clap_general`) Apache-2.0, AST (`MIT/ast-finetuned-audioset-10-10-0.4593`) BSD-3-Clause. `skills/real-sound/scripts/master.py` is vendored from the Cinetic skill by the same author.
