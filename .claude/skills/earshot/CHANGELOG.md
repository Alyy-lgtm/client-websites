# Changelog

## Current version: 1.0.0 — 2026-11-20

Earshot makes sounds as well as listening to them. An agent asks for a
sound in words and earshot renders a new take of a design from its
catalogue, with no model and no network. When the catalogue lacks the
thing, the answer says so, and `earshot build` makes it from recorded parts
named in words, heard and tuned by earshot's listening model. Realistic
sounds are learned from recordings in the public domain and kept as
numbers, not audio. The code is MIT; everything
earshot renders belongs to whoever rendered it, free for any use,
commercial too, without credit.

## Making a sound

`earshot make "WORDS" -o FILE` (`earshot/make.py`, MCP `make`, `api.make`)
reads the request, ranks the catalogue, renders the best design with the
request's controls, and checks the take for clicks, cut tails, clipping,
DC, comb ring, rising glides and stacked attacks. A failed take is rendered
again on up to three more seeds. It writes wav, flac, ogg, mp3, m4a or
webm; a one-shot takes a few seconds from the command line on one thread.

The answer is a few plain lines: the design, its length, where its loudest
moment is (`peak at`), its loudness, `clean` or what the check found, and
the words that chose it; three alternatives (`also`); and what the sound
does not cover, does not follow or did not understand. Every take also
carries `peak_s`, `onset_s` and, for a row of events, `events_s`.

Every request gets a sound. When the catalogue lacks the thing, the answer
says "earshot makes no X; Y is only the nearest sound it has", offers three
starting points from other families and names the `earshot build` call that
builds it.

The options of `make`: `--n`, `--seed`, `--sound ID`, `--theme`, `--pitch`,
`--dur`, `--voice`, `--material`, `--events`, the eight axes, `--lufs`,
`--mono`, `--no-loop`, `--listen` and `--recipe`. Out-of-range values are
refused with one plain sentence. `earshot sounds` (MCP `sounds`) lists and
searches the catalogue.

The reader (`earshot/brief.py`, `earshot/sounds/lexicon.py`) needs no
model. It reads the thing, the job and the sound; feelings as offsets on
eight axes (bright, hard, ring, size, space, width, energy, motion);
negation and comparison; voices and materials; lengths, gaps, counts,
pitches and keys; loop or one-shot; the moment a sound plays ("when the
pricing card settles"); and words for the product or the place, which
choose nothing. What follows "on" or "in" is the sound's surface or place
("rain on wood"); a surface the sound has no design on gets the nearest
one and says so ("rain on a tarp": `rain/tent is the nearest surface`).

A request in German is read through a table of about 400 sound words
("Regen auf Holz"), with inflected adjectives and participles ("ein leiser
Klick", "schwere Schritte", "eine knarrende Tür") and requests whose every
word is English too ("ein lauter Donner"); a request in another language
gets "write it in English".

A request for a thing earshot lacks says so in more wordings: an unknown
thing doing a known thing ("a zeppelin arriving at the station", "a flock
of geese flying over"), a thing named in -ey, -way or -ory ("a monkey", "a
subway", "a factory"), a word only another design lists as a job ("a trap
springing shut") and a name made of an unknown word and a known one ("a
conveyor belt"); a known thing doing something unknown ("plates
clattering", "a siren getting closer") is answered without that doubt.

A recording answers the words of its own thing only: not the place in its
name ("a car on gravel" is no hail on a car), its family's word said as what
something else does ("air blowing", "darting forward"), a thing the sound
is only compared with ("BRAAM, like a giant ship horn") or the window a
product's job is done to ("putting a window away"). Things recorded since
("a foghorn", "a refrigerator hum", "mice squeaking") are no longer called
missing. A request that asks for
a change as the sound plays ("getting louder"), for a sound heard through
something ("behind a closed door"), for a sound that moves from left to
right, or for a length the design does not keep, says so in the answer.

A plain film request in a few words ("a title hit", "a logo reveal", "a
riser", "an impact", "a glint") gets the film set's sound of real things
first; a request that names a design word for word keeps that design. The
nearest of a thing the cookbook only sketches is a part its sketch is built
on, and the sketch's other parts are the first starting points; when no
word of a request found anything the starting points are a knock, a drill
and a whoosh; a synthesized sound or an instrument's note is never a
starting point for a thing of the world.

## Building what the catalogue lacks

`earshot build "WORDS" -o FILE` (`earshot/build.py`, MCP `build`,
`docs/BUILD.md`) drafts one to three recipes from the words (a structure by
the kind of sound, the recorded designs nearest the words as parts),
renders and hears them with the listening model, tunes their numbers in a
seeded search and writes the sound and its recipe. The answer gives the fit
to the words beside the design `make` would hand over, what it is heard as
and what is still off, each with the recipe field to change; `--recipe`
hears an edited recipe again. Without the listen extra it drafts, renders,
audits and measures.

Parts in words: an agent names what the sound is made of
(`--part "hundreds of hoofbeats on dirt, for 6 s, getting louder"`, MCP
`parts`). A small grammar turns how many, when, how long, motion, pitch,
distance and force into the layer's fields, the rest of the phrase is
grounded in a recorded design, and the answer says which design each part
became, the next nearest, what the catalogue has no recording of and every
word it did not understand. A part's thing is also looked up in the
designs' own words: "hoofbeats" finds the horse's hooves, "a low rumble" a
rumble and not whatever is low, "a train whistle" a design with both words;
a synthesized design only when no recording names the thing, and then the
line says it is synthesized. The automatic draft scatters many of one thing
("a stampede of horses", "applause"), lets the head of the words lead ("a
fire alarm" is an alarm), and always tries the plain design `make` would
hand over, saying so when that wins. A second ear (the AudioSet tagger),
which the tuner never sees, must not contradict a "sounds like it"; a
remark that compares with another design is made only when that design is
of the same thing and following it does not lower the fit.

Recipes (`earshot/recipe.py`; `earshot make --recipe FILE`;
`earshot recipe --example`, `--list`, `NAME` and `--check`; MCP `make` with
`recipe`; a spec entry's `recipe`) build a sound from recordings as a small
JSON form of up to 12 layers: designs, noise or a low sine, with pitch,
glide, reverse, cut, halt, filters, gain, fades, swell, decay, repeated
events and one layer's loudness following another's; `scatter` (one take
many times at random moments, up to 400 a second: rain from drops, applause
from claps), `level` and `bend` (loudness and pitch drawn over time), `pan`
to a side or across, `pass` (a thing going by, its pitch falling as it
passes), `spin` (rotor, wings, purring), `stretch` (longer at the same
pitch, 0.5 to 2) and a cookbook recipe as a layer. A recipe is rendered and
checked like every sound.

A cookbook of 99 recipes (`earshot/data/recipes`): 59 answer a request for
their thing on their own (a car crash, a cannon, a woodpecker, marbles
pouring, rocks tumbling, a tornado, and what no recording holds: a fireball
spell, an energy shield going up, a plasma shot, a robot arm and more); 40
are sketches that an answer names as a starting point. A recording of the
thing itself answers before a recipe. A length, far away, up close, soft
and a count asked of a cookbook sound are followed, or the answer says they
are not.

## The catalogue

922 designs in 384 families (`earshot/sounds/`; the `@design` contract in
`registry.py`).

- **309 learned designs** (`earshot/sounds/learned.py`,
  `earshot/synth/resyn.py`, `earshot/data/resyn/`) of everyday, interface,
  game and film sounds, animals, people without words, street, house and
  kitchen sounds, learned from 692 recordings in the public domain
  (BigSoundBank, Kenney, VCSL, VSCO-2 CE, Karoryfer and CC0 uploads on
  Freesound; each credited in a `CREDITS.md`). Each recording is kept as
  numbers (56 bands, 2 ms envelopes, 0.25 ms around onsets, tonal carriers,
  the stereo image; 17.93 MB in all, no audio), and every render is a new
  take of it. Seeds walk through a design's recordings, the fullest clean
  one first; `meta['member']` names the recording by number. A learned
  design answers only a request that names its thing, and wins over an
  invented design of the same thing. Eighteen learned things got better
  recordings in 1.0.0 (close, mostly lossless, the whole small action
  instead of a bare strike): a wall switch, a book shut and opened, a glass
  and a plate breaking, a bite, a punch, a camera shutter, steps on tile,
  concrete and snow, two glasses clinking, a knife swish, a golf swing, a
  pen cap, fingertips on a table, a spoon on a plate and a whip. Learned
  sounds are cleaner before their strike: what the rebuild smeared into the
  few milliseconds before a hit is held as low as the recording has it
  there (110 recordings); `learned.LEAD` turns it off. The same repair for
  the faint hiss after a sound (`learned.TAIL`) is built and off: it did not
  hold on every take.
- **60 things and 9 beds** that requests asked for and the catalogue lacked
  are learned from public-domain recordings: a chainsaw, a lawn mower, a
  tractor, a truck reversing, a ship's horn, a monkey, a parrot, knuckles,
  a hiccup, ping pong, pinball, darts, a ratchet, an angle grinder, a coffee
  machine, a kettle boiling and whistling and more; hail, a dishwasher, a
  washing machine, a fridge, a shower, a jungle at night, a factory and a
  gale as beds.
- **Performances** (`earshot/synth/perform.py`, `--events`): a thing a
  person does several times in a row (a walk, a knock, typing, coins, keys,
  clinking glasses) is played as the action when the words ask for it, from
  a recording of the whole action or from single recordings in a pattern a
  person plays. A length or a gap asked with it sets the file's length or
  the time between events.
- **25 learned ambience beds** (`earshot/synth/quilt.py`,
  `earshot/data/textures/`, `earshot/sounds/nature.py`), stitched from
  pieces of 24 recordings so that they play for any length without a loop
  point: a campfire, three shores, crickets, a brook, a cafe, a street,
  rain on wood, on a tin roof and on an umbrella and more. 18 more ambience
  scenes are made from rules.
- **Interface** (`earshot/sounds/interface.py`, 29 designs): things a hand
  does, built from learned recordings — a mechanical key going down and
  coming up, a page, a drawer, a cork, knocks, a camera shutter, a cut of
  scissors. A plain request for an interface job gets the design the `ui`
  set plays, and a thing of the world named in words ("a door closing")
  gets its own recording.
- **Film and motion** (`earshot/sounds/motion.py`,
  `earshot/synth/design.py`, 69 designs): 55 built from learned recordings
  the way motion films use them (short dry hits, a 50 ms thump, a bright
  tick, whooshes and risers of air, a tape stop, a braam of real brass),
  following measurements of 39 professional motion videos; 14 small ones
  are invented. A motion request gets no instrument note unless its words
  ask for music.
- **Drums** (`earshot/sounds/drums.py`, `earshot/data/drums/`, 40 designs):
  the acoustic kit and hand percussion played from 130 recorded strokes in
  the public domain; the drum-machine voices, a brush snare, a finger snap
  and a stick count are invented.
- **Tonal figures** for interfaces, games and brands (45, and 3 material
  ticks), played on real instruments learned note by note
  (`earshot/synth/played.py`, `earshot/data/notes/`: marimba, harp,
  pizzicato strings and an upright piano, 97 notes). They answer an
  interface request only when its words ask for music or a theme is named.
- Also: 51 notes of other voices, 14 synthesizer sounds, 24 chip sounds
  (only when asked for), 83 sounds of actions and objects invented from
  physics, three short music loops, and the 209 named members of the sound
  bank.

## Sets, themes and packs

`earshot make --set ui|game|arcade|film` and `--spec FILE`
(MCP `make_set`) make a family of sounds in one call with a
`manifest.json`, in several formats at once (`--format webm,mp3`) and with
a sprite (`--sprite`). One-shots are as loud as they are made alone and
within 2.5 dB of each other; loops and beds are levelled by kind; a loop is
written as flac in place of mp3 or m4a, whose padding leaves a gap at the
seam.

Four ready-made sets (`earshot/sounds/sets.py`: `ui` 17, `game` 22,
`arcade` 16, `film` 17) and nine theme presets (`theme.py`) that give a
family one voice, key, room and axis offsets. The `film` set plays small
real actions cut to the measurements of motion videos, each naming its
recordings by file: a door falling shut when something appears, a
mechanical key's tick, a page sliding, a stick and a broom through the air,
a heavy bag dropped under a title and a logo, a car door for an impact, a
breath of air rising, a sword drawn. `earshot pack` lays many sounds in one
file with a map in the format howler.js reads.

## Listening, fitting, sfx and kits

The sound atlas (`earshot/sounds/atlas.py`,
`earshot/data/sounds_atlas.npz`, numbers only) is a CLAP embedding of every
design. `make --listen` blends how the designs sound into the ranking and
says what the result is heard as; `build` hears with it and with the
AudioSet tagger.

The older surfaces still work: `describe`, `match`, `rank`, `find`,
`compare` / `ab`, `realness`, `timeline`, `sheet`, `critique`, `profile`,
`measure`, `forge`, the optional `llm` critique (own key, explicit
consent), `mcp` and `doctor`, as a CLI, a Python API and an MCP server, on
CPU. `earshot fit` fits a small synthesis model (ringing modes, tracked
partials, a time-varying noise gesture, or a layered hybrid) to a recording
by analysis by synthesis and writes it as a readable forge recipe module
whose `render()` makes the sound; see `docs/FIT.md` for its method,
numbers and limits. `earshot sfx list / render / check` and
`earshot kit init / render / check / audition` work on the sound bank and
film kits (`calm`, `crisp`, `minimal`, and the music-led `launch` preset);
the audit flags clicks, cut tails, clipping, DC, comb ring, rising glides,
stacked attacks and silence. Realness measures what a sound sounds like
and leaves the decision to the current user: a synthesized verdict is
information, not a defect by itself, and the Gemini critique judges each
sound by whether it fits the film and is well made
(`earshot llm --synth-intended` when synthesized sound is the point).

## Install, extras and docs

The base install is numpy, scipy, soundfile, soxr and numba. torch,
transformers and librosa are in the `listen` extra, librosa also in
`measure`, matplotlib and pillow in `images`, and `all` brings every extra.
pyloudnorm and scikit-learn are no longer dependencies. A command, MCP tool
or Python function that needs a missing extra stops with one sentence that
names the package and the `pip install` command (`earshot.extras`, also
from `earshot.api`); importing earshot and making sounds never load torch
or librosa. `earshot doctor` reports which extras are installed and does
not count a missing extra as a problem; `earshot --version` and the first
line of `earshot doctor` give the version. A base install starts
without a word about the listen extra, and the first listening call says in
one line what it downloads, how large and where.

Install with one uv command:
`uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"`,
then `uv tool upgrade earshot`. Under uv, torch comes from PyTorch's
CPU-only wheel index, so a Linux install skips the CUDA libraries earshot
never uses; pip ignores that table and installs as before. Such an install
keeps its models in `~/.cache/earshot/hf`. The clone install stays for
working on earshot itself.

Model loading respects the user's offline setting and never downloads after
a failed load: `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` mean the
same as `EARSHOT_OFFLINE=1`; models load from a complete local snapshot
folder only, with pinned revisions (CLAP `16c8cc3`, AST `f826b80`,
overridable with `EARSHOT_CLAP_REVISION` / `EARSHOT_AST_REVISION`). The
first download is about 1.1 GB. `earshot doctor --fetch` downloads the
pinned model files that are not in the cache. `EARSHOT_THREADS` (or
`--threads`) caps the BLAS threads the CLI and MCP server start.

The Claude Code plugin (`.claude-plugin/plugin.json`,
`.claude-plugin/marketplace.json`, `commands/`) makes the repository a
plugin and its own marketplace (`/plugin marketplace add Leonxlnx/earshot`,
`/plugin install earshot@earshot`) with the two skills, the MCP server of
the installed `earshot`, and the commands `/earshot:make` and
`/earshot:make-set`.

`docs/MAKE.md` is the reference for making, `docs/BUILD.md` for building;
`docs/VALIDATION.md` and `docs/LIMITS.md` cover the made and built sounds.
The earshot skill opens with a complete part on making and building sounds.
Tests cover the catalogue contract, the learned sounds and their engines,
the beds, drums, music loops, the reader, `make`, sets, recipes, `build`
and `pack`; the long renders and the tests that load CLAP run with
`--slow`. CI runs the fast tests without the models on Linux.

## Known limits

- No listening test of the 0.4 sounds has been published: they were chosen
  and checked by measurement (profiles, audits, CLAP). Benchmark and gaps:
  `changelog-detail/replication-benchmark-0.4.md`.
- The bed check has no CLAP guard: on the fresh held-out set it dropped a
  knock's bed although the plain fit had 0.087 less CLAP, and a plain fit
  of a bedded clip keeps the bed in its sound (four of the six new take
  failures there). Onset error grew against 0.3 on the fresh held-out set
  (14 of 28 clips off by more than an octave). Take clicks remain (a loud
  grain in an air-only key's attack, one modal-layer click in a hybrid
  take) and a comb ring in short modal tails (7-8 dev clips). Multi-pulse
  counts on long gesture wins miss by more than 2 on 7 of the 28 dev clips
  with 3 or more pulses. Both held-out sets are now opened, so a next
  round needs a new one.
- Four stereo sines fit entries keep their 0.3 fits with the old, too quiet
  side (`fit/click/floss_lid`, `fit/key.space/thock_space`,
  `fit/snap/switch_flip`, `fit/whoosh.short/bamboo_swish`); a refit would
  change those presets' takes (calm, crisp and minimal stay byte-identical
  to 0.3.0).

## Detail Files

- `changelog-detail/release-1.0.0.md` — the 1.0.0 change record: every
  change, removal and fix in full, with issue numbers and contributors
  (added behaviour is in this document, not repeated there).
  Open with `muse.read` when the reason for a 1.0.0 change or fix is
  unclear.
- `changelog-detail/version-history-0.1-0.4.md` — releases 0.1.0, 0.2.0,
  0.2.1, 0.3.0, 0.4.0 and 0.4.1 in full: forge v2 and fit, the bank and
  kits, the launch preset, model loading, and the 0.4.1 fixes. Open with
  `muse.read` when the history behind a bank, kit, fit or model-loading
  rule matters.
- `changelog-detail/replication-benchmark-0.4.md` — the 0.4.0 replication
  benchmark table (dev, held-out and fresh held-out splits, 0.3 against
  0.4) and the full list of known gaps from 0.4.0. Open with `muse.read`
  when quoting benchmark numbers or checking whether a gap is already
  known.
