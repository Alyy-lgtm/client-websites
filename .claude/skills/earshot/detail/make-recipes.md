# Recipes: build what earshot has no design for

Detail for [docs/MAKE.md](../docs/MAKE.md#when-earshot-has-no-such-sound-build-it). The full recipe form, every layer field, the ten worked recipes, the cookbook rules, and why one sound cannot be used as the body of another.

The catalogue cannot hold everything. For a thing no design is, `make` answers with the nearest design and says so
(`earshot makes no fire alarm; timer/done is only the nearest sound it has`), and adds `build it from parts: earshot
recipe --example` and `or let earshot draft, hear and tune it: earshot build "a fire alarm"`. A recipe is a sound
built from the catalogue's own parts, written as a small JSON form. Whoever asks designs it, or `earshot build`
drafts it from parts named in words and tunes it by listening ([BUILD.md](../docs/BUILD.md)); earshot renders it and checks
it like every other sound. Rendering a recipe loads no model.

```
earshot recipe --example                        # the form in a few lines and three recipes to start from
earshot recipe --list                           # the cookbook: the recipes that ship with earshot
earshot recipe dragon_roar                      # one of them, as JSON, to change
earshot recipe --check roar.json                # check a recipe without rendering it
earshot make --recipe roar.json -o roar.wav     # render it; --recipe - reads it from standard input
earshot make "a dragon roaring" --recipe roar.json -o roar.wav --listen     # and say how well it matches the words
```

```python
from earshot.make import make
make(recipe={'name': 'dragon_roar', 'says': 'a dragon roaring', 'space': 'hall', 'layers': [
    {'sound': 'lion/roar', 'pitch': -5},
    {'sound': 'horse/neigh', 'pitch': -12, 'at': 0.1, 'gain': -9, 'lowpass': 3500},
    {'sound': 'fire/whoosh', 'pitch': -5, 'at': 0.5, 'gain': -10},
    {'source': 'noise', 'color': 'brown', 'dur': 3.5, 'lowpass': [70, 150], 'gain': -18, 'swell': 0.6,
     'decay': 1.5}]}, out='roar.wav')
```

The method: say what physically makes the sound (the source, what it hits or moves through, its size, how far away
it is); find two to four real parts with `earshot sounds --search <word>`; write the layers; render; read the result
line and, with the listening extra, how well the sound matches the words; change one thing and render again. Real
recordings first: the designs learned from recordings are the best material. Noise is for air and rumble only, the
sine for weight under a hit; a tone that sounds like a synthesiser belongs only in a thing that is one.

### The form

The whole:

| field | what it is |
|---|---|
| `name` | the sound's name: lower-case letters, digits and `_`; it names the file when `-o` is not given |
| `says` | what the sound is, in words; `--listen` matches the sound against it |
| `layers` | 1 to 12 layers |
| `dur` | seconds: the file is cut there with a fade (a length the layers do not reach is said in a note) |
| `space` | `dry` (default), `booth`, `room`, `studio`, `hall`, `plate`, `cathedral` |
| `kind` | `event` (default), or `ambience`: levelled like a bed and faded in and out |
| `things`, `built`, `sketch` | cookbook fields: the requests the recipe answers, one sentence on what it is built from, and `true` for a recipe that is only a start (below) |

A layer is a catalogue design (`"sound": "door/slam"`), a plain source (`"source": "noise"` or `"sine"`) or a
cookbook recipe (`"recipe": "thunder_far"`, one level deep: a storm can hold a built thunder):

| field | what it does |
|---|---|
| `seed` | another take of the design; of a learned design, its next recording |
| `size`, `bright`, `hard`, `energy`, `ring`, `motion`, `width` | the design's own axes, -1 to 1, where it has them; one it lacks is said in a note |
| `dur` | the length asked of the design itself: an ambience any length, a whoosh, a recording within 0.6 to 1.8 times its own; of a source, its length (required) |
| `pitch` | semitones, -24 to 12, as a tape does it: lower is also slower and bigger |
| `glide` | semitones, -24 to 12: where the pitch has moved to by the end of the take, from `pitch` (or 0) at its start, straight in semitones, as a tape that slows down or speeds up: `{"sound": "vacuum/cleaner", "cut": [0.8, 2.6], "glide": -14, "decay": 1.2}` is a motor winding down |
| `reverse` | played backwards: a decay becomes a swell that ends on its strike |
| `cut` | `[from, to]` in seconds: the part of the take that is used |
| `halt` | seconds, 0.05 to 10: the take runs down to a stop, as a motor does when its power is cut |
| `lowpass`, `highpass` | Hz, 20 to 20000; two numbers `[from, to]` move the cutoff over the layer |
| `pan` | -1 (left) to 1 (right); two numbers `[from, to]` move the layer across |
| `stretch` | a factor, 0.5 to 2: the take longer or shorter at the same pitch (a creak drawn long, a growl held); its first 30 ms after the attack stay as they are, so a hit is not smeared. Further than that real takes (creaks, a moo, a snore) ring like a comb, so the form stops there |
| `gain` | dB, -40 to 12, against the other layers: every layer is first brought to the same peak |
| `at` | seconds: where the layer starts |
| `fade_in`, `fade_out` | seconds: fades at its ends; when not said, an ambience gets 0.1 and 0.3 s and a source 0.01 and 0.02 s |
| `swell`, `decay` | seconds: a slow rise from 30 dB down at its start, a slow fall to nothing at its end |
| `events` | `{"count", "gap", "faster", "softer", "loose"}`: the layer 2 to 64 times, each a new take, `gap` seconds apart; each gap `faster` times the one before (under 1: faster and faster); each event `softer` dB against the one before; `loose` 0 to 1 moves each up to half its gap early or late |
| `scatter` | `{"rate", "rate_to", "dur", "pitch", "gain", "pan", "grain"}`: the layer many times at random moments, `rate` events a second (0.5 to 400) moving to `rate_to` by the end, over `dur` seconds; each event up to `pitch` semitones (0 to 12) higher or lower, up to `gain` dB (0 to 40) softer, up to `pan` (0 to 1) to either side; with `grain` (0.005 to 2 s) each event is a random piece of that length of the take. Every event another take where the design has several recordings. Rain from drops, applause from claps, hail, gravel, a crowd, a swarm |
| `level` | `[[time, dB], ...]`: the layer's loudness over time, from its start, straight in dB between the points (-60 to 12) |
| `bend` | `[[time, semitones], ...]`: the layer's pitch over the heard time as a tape does it (-24 to 12): a moo bent into a whale's song |
| `pass` | `{"at", "speed"}`: the layer passes the listener, closest at `at` seconds, at `speed` m/s (1 to 100): its pitch falls through that moment (the Doppler effect), it grows loud and bright as it nears and dull and soft as it goes, and it crosses from one side to the other |
| `spin` | `{"rate", "depth", "shape"}`: its loudness pulses `rate` times a second (0.5 to 60, or `[from, to]`) by `depth` (0 to 1, default 0.8), `"smooth"` or `"chop"`: rotor blades, wings, a fan, a motor's chug, purring |
| `follow` | `{"layer", "amount", "smooth"}`: the layer's loudness follows another layer's, named by its index from 0 (`"follow": 0` is the short form). The other layer's level is measured over `smooth` seconds (0.005 to 2, default 0.05) as a share of its loudest moment; `amount` 1 (the default) makes this layer exactly that loud, 0.5 half of the way, and an amount under 0 makes it give way where the other is loud (-1: silent at the other's loudest moment) |
| `color` | of noise: `white`, `pink` (default) or `brown` |
| `hz`, `to` | of a sine: 20 to 150 Hz, gliding to `to` |

Every mistake is answered in one sentence that names the field and what it takes: `layers[0].sound 'lion/raor' is
not in the catalogue; the nearest ids: ...`, `layers[1].pitch is a number of semitones from -24 to 12, not 40`,
`unknown field 'loud' in layers[0]: a layer takes sound, source, seed, ...`.

The result has the fields of every `make` result (`summary`, `files`, `takes` with `checks`, `dur_s`, `lufs_max`,
`peak_s`, `onset_s`) and `source: "recipe"`, `sound: "recipe/<name>"` and `parts` (what it is built from). `--n 3`
writes three takes: the seeds give other takes of every layer and new noise; one seed always gives the same
samples. A recipe is rendered as written: the request's controls (`--pitch`, the axes, `--theme`) do not apply to
it, `--dur` cuts it. In a set, a recipe is one of its sounds: `{"name": "roar", "recipe": {...}}` (or the name of a
cookbook recipe), with `seed`, `lufs` and `dur`; it is levelled with the set.

`follow` ties one layer to another. Twigs that snap as the gusts come, in the wind's own rise and fall:

```json
{"name": "twigs_in_the_gusts", "says": "wind gusting through trees, dry twigs snapping as the gusts come",
 "kind": "ambience", "dur": 8.0, "layers": [
  {"sound": "wind/trees", "dur": 8.5, "swell": 0.5},
  {"sound": "twigs/snap", "gain": -14, "at": 0.3, "events": {"count": 24, "gap": 0.33, "loose": 0.9},
   "follow": {"layer": 0, "amount": 0.9, "smooth": 0.4}}]}
```

The same field with an amount under 0 makes a bed give way to a hit (rain that ducks under a thunder clap:
`"follow": {"layer": 1, "amount": -0.7, "smooth": 0.25}` on the rain), and with a short `smooth` a rattle comes and
goes with a motor.

Recordings are the material and the recipe gives them a structure. `scatter` makes many of one: a drop on metal,
scattered 90 times a second over eight seconds, each a little higher or lower, softer and to a side, is rain on a tin
roof; one clap is applause; with `grain` a crackle becomes a fine sizzle. Eight takes of the design are rendered once
and placed as copies, so 200 events a second over ten seconds render in about two seconds. `level`, `bend`, `pass`
and `spin` work on the layer as a whole once its events are laid, with times from the layer's start: a moo bent
an octave down and back is a whale's song, a running motor that `pass`es at 22 m/s is a car going by (its pitch falls
as it passes, it grows loud and bright and crosses from one side to the other), wind chopped 11 times a second is a
rotor. `stretch` draws a take longer at its own pitch, its attack kept:

```json
{"name": "tin_roof_rain", "says": "rain on a tin roof", "kind": "ambience", "dur": 8, "layers": [
  {"sound": "tick/metal", "scatter": {"rate": 90, "dur": 8.5, "pitch": 5, "gain": 14, "pan": 0.9}},
  {"sound": "water/drop", "scatter": {"rate": 40, "dur": 8.5, "pitch": 4, "pan": 0.9}, "gain": -5}]}
```

```json
{"name": "car_passing", "says": "a car passing by", "dur": 6, "layers": [
  {"sound": "tractor/idle", "pitch": 4, "cut": [0, 6.5], "pass": {"at": 3.0, "speed": 22}}]}
```

A layer may also be a cookbook recipe (`{"recipe": "thunder_far", "at": 2}` in a storm), one level deep.

One sound as the body of another ("rain on a tin can": the hits of one thing ringing through another) is not in the
form. It was built and measured: plain rain driven through the partials and colour of a struck design (a knock on a
table, a dropped tin can) comes no nearer the real recordings of rain on wood and on a tin roof for the listening
model than the plain rain does, and a metal body moves it no nearer rain on tin. What is heard of rain on a thing is
the colour of the whole, and a knock's colour is not that colour. Where the catalogue has the real surface
(`rain/wood`, `rain/tin_roof`, `rain/window`, `rain/umbrella`, `step/floorboard`, `step/tile`), use that design.

### Ten worked recipes

Each is in the cookbook (`earshot recipe <name>` prints it whole). The last column is the line `earshot make
--recipe <name> -o <name>.wav` printed for it; `clean` means the audit found no click, no cut tail, no silence
inside and no clipping, not that the sound was judged by ear.

| the thing | the thought | the layers | the result |
|---|---|---|---|
| a dragon's roar, `dragon_roar` (a sketch) | a huge animal's voice with fire in it, in a cave | `lion/roar` -5 semitones as the voice, `horse/neigh` -12 inside it, `fire/whoosh` -5 as the breath, brown noise under 70 to 150 Hz, space hall | 3.69 s, peak at 0.19 s, -14 LUFS, clean |
| a car crash, `car_crash` | the skid, one impact of metal and weight, the debris after | `tyres/screech` cut to 1.6 s, then at 1.5 s `car_door/slam` -7, `metal/drop` -5, `glass/break`, `can/drop` -3 | 3.11 s, peak at 1.58 s, -14 LUFS, clean |
| a monster's growl, `monster_growl` | a big animal's voice far down, a wet throat in it | `lion/roar` -9 under 3000 Hz, `snore/person` -10 cut to 2.8 s, `pig/oink` -15, space room | 3.37 s, peak at 0.24 s, -14 LUFS, clean |
| a spaceship door, `spaceship_door` | air released, a motor that runs and stops, a panel, a stop | `spray_can/spray` over 800 Hz, `drill/electric` -9 with `halt` 0.7, `door/slide`, `lock/latch` -5, space studio | 1.67 s, peak at 0.46 s, -14 LUFS, clean |
| a robot powering down, `robot_power_down` | a switch, motors that lose speed, the body settling | `switch/industrial`, `drill/electric` -5 with `halt` 1.6, `vacuum/cleaner` -7 with `halt` 1.8, `spray_can/spray`, `dumbbell/place` -3 | 2.91 s, peak at 0.25 s, -14 LUFS, clean |
| a sword on a shield, `sword_on_shield` | the clang, the wood, the boss and the weight at one moment, the swing before | `sword/swing`, then at 0.2 s `clash/sword`, `knock/hollow` -7, `saucepan/hit` -7 under 3000 Hz, `punch/body` | 0.90 s, peak at 0.27 s, -14 LUFS, clean |
| a campfire in the wind, `campfire_wind` | two real beds and what happens in them | `fire/camp`, `wind/trees` with a swell, pink noise under 500 to 1400 Hz as a gust, `twigs/snap` five times with `loose` 0.9, kind ambience | 7.65 s, peak at 0.54 s, -22 LUFS, clean |
| a bowling strike, `bowling_strike` | a ball rolling nearer, one hit, pins that scatter | brown noise under 180 to 420 Hz with a swell, `land/wood` -5, `dice/throw` -10, `knock/hollow` -3 six times, each softer and later, space studio | 3.07 s, peak at 1.25 s, -16 LUFS, clean |
| a woodpecker, `woodpecker` | a hard beak on a hollow trunk, very fast, twice, in a forest | `knock/hollow` +4 twelve times 0.045 s apart, again ten times at 1.4 s, `forest/morning` at -20 | 3.01 s, peak at 0.05 s, -14 LUFS, clean |
| a giant's footsteps, `giant_footsteps` | weight, slowness, the ground answering | `step/concrete` -12, `heavy_drop/floor` -7, `rumble/quake` -3 cut to 0.9 s, each four times, 1.1 s apart, space hall | 4.68 s, peak at 3.34 s, -14 LUFS, clean |

### The cookbook

`earshot/data/recipes` holds 99 recipes for things people ask for and no design is. 59 of them answer a request
that names their thing (`"a car crash"`, `"a werewolf howl"`, `"a welding torch"`, `"a woodpecker"`, `"a cannon
firing"`, `"marbles pouring"`, `"rocks tumbling down"`, `"a tornado"`, and for what no recording can hold, `"a fireball spell"`, `"an energy shield going up"`, `"a plasma
shot"`, `"a robot arm moving"`, `"a zombie horde"`); the answer says `built from parts by the cookbook recipe
car_crash` and names the nearest designs, which `--sound <id>` still gives. `earshot recipe --list` prints each
recipe with its parts. Fewer layers often sound more real: a champagne bottle is a cork and a pour, nothing more.

The catalogue comes first. When the design the words found is the thing itself (its id or its description holds
every word of the thing), the design answers and the recipe does not: `"a rocket launch"` is the recording
`rocket/launch`, `"footsteps in mud"` the walk `step/mud`. A recording only listed for a thing it is not stays its
nearest, and the cookbook's recipe answers if it is not a sketch. When a recording of a thing joins the catalogue,
its recipe leaves the cookbook (a chainsaw, a hiccup, a fax machine and a dishwasher are recordings now).

A recipe answers on its own only when earshot's listening model hears it as its thing (a match of z 3.0 or more)
and clearly better than the catalogue's nearest design (by 1.0 or more), and the audit finds it clean. The other 40
carry `"sketch": true` (a dragon roar, a wolf pack, a helicopter landing, a heartbeat getting faster, a time travel
whoosh, a giant stone door, a cryo pod opening and more). The dragon is one: built on a
lion's roar a fourth lower, it matches "a dragon roar" no better than the lion's roar alone (`lion/roar`, which
answers). A sketch is never given as the answer: the
catalogue answers as before, and one more line names the sketch as a start (`a start from parts: earshot make
--recipe heartbeat_faster`).

What the request asks of a cookbook thing is followed where the form can do it, and each is said in the answer:

| asked | done | the line |
|---|---|---|
| a length (`"a werewolf howl, 3 seconds"`) | the file is cut there with a fade; a length the layers do not reach is said | (a note when it is not kept) |
| far away, in the distance | the whole in a hall, every layer under 3000 Hz, 6 dB under the usual level | `as asked: far away (in a hall, duller and 6 dB softer)` |
| up close | no room around it | `as asked: up close (no room around it)` |
| soft, quiet | 6 dB under the usual level | `as asked: softer (6 dB under the usual level)` |
| loud, louder | not followed: a cookbook sound is made at the loudest level of its kind | `not followed: louder; ...` |
| three times, twice, `--events 3` | every layer that many times, one whole after the other | `as asked: 2 times, 3.41 s apart` (a car crash twice) |
| three times, of a recipe that is a row already | not followed | `not followed: 3 times; this recipe is a row of events already, played once` |

`earshot make "a werewolf howl far away"` printed:

```
werewolf_howl.wav: recipe/werewolf_howl (7.71 s, peak at 1.49 s, -20 LUFS, clean) [recipe]
built from: lion/roar (-4 semitones, under 3000 Hz); wolf/howl (-4 semitones, under 3000 Hz); wolf/howl (-8 semitones, under 2500 Hz)
built from parts by the cookbook recipe werewolf_howl: no design of the catalogue is this sound; `earshot recipe werewolf_howl` prints the recipe to change; the nearest designs: wind/window, wind/mountain, wind/open (sound=<id>)
as asked: far away (in a hall, duller and 6 dB softer)
```
