# Build detail

## Worked example

```
$ earshot build "a stampede of horses" -o stampede.wav --part "hundreds of hoofbeats, for 6 s, getting louder" --part "a low rumble under everything, soft" --part "a horse neighing, twice, far"
stampede.wav: recipe/a_stampede_of_horses_parts (8.53 s, peak at 6.20 s, -14 LUFS, clean) [built]
built from: horse/trot (scattered 26.2 a second over 6 s, its level drawn: -18, +0 dB); thunder/roll; horse/neigh (2 times, under 3915 Hz)
part 1 'hundreds of hoofbeats, for 6 s, getting louder': horse/trot (scattered 26.2 a second over 6 s, its level drawn: -18, +0 dB); horse/trot names 'hoofbeats' in its own words (atlas and own words +3.4, a short take to repeat); next nearest: heart/beat, whisk/beat, step/floorboard
part 2 'a low rumble under everything, soft': thunder/roll; thunder/roll names 'low rumble' in its own words (atlas and own words +3.2, a long take for a bed); next nearest: roll/drum, explosion/far, cat/purr
part 3 'a horse neighing, twice, far': horse/neigh (2 times, under 3915 Hz); horse/neigh names 'horse neighing' in its own words (atlas and own words +6.6, a short take to repeat); next nearest: cow/moo, elephant/trumpet, bear/growl
heard as: horse/neigh, wolf/howl, wind/window; words: 'a horse neighing' (z +4.1), 'a gust of wind rushing past' (z +3.2), 'a cow mooing' (z +3.1); second ear: Neigh, whinny 0.92, Horse 0.71, Animal 0.57, Clip-clop 0.25
fit: z +3.72 for 'a stampede of horses' (the nearest design horse/neigh: z +2.61): sounds like it; recorded: p_real 0.97
tuned in 20 rounds: layer 0 (horse/trot) scatter.rate 16.5 -> 26.2; layer 0 (horse/trot) scatter.pitch 2 -> 1.33; layer 0 (horse/trot) scatter.gain 6 -> 9.4; layer 1 (thunder/roll) dur 6 -> 5.04 ...; fit z +3.16 -> +3.72
still off: nothing the measures find; a person should listen once
next: edit stampede.recipe.json, then: earshot build "a stampede of horses" --recipe stampede.recipe.json
```

The first try had the rumble at its full level. It came back "a sketch" (z +3.56), and its `still off` line said that the thunder covered the rest and to lower its gain by about 6 dB; the word "soft" in the second part did that.

## Fit verdict

`fit` is the listening model's z for the words beside the design `make` would hand over. "sounds like it" needs the sound clean, a z of at least 3.0 and 1.0 over that design, and no objection from a second ear (the AudioSet tagger), which the tuner never sees; otherwise it is "a sketch". `still off` names the recipe field to change, and `earshot build "..." --recipe x.recipe.json` hears an edited recipe again. A build takes about a minute; without the listen extra it drafts, renders, audits and measures, and says that it did not hear. No model generates audio: the listening models only judge. The loop, the phrase grammar and what it cannot do: [docs/BUILD.md](../docs/BUILD.md).

## Recipes

A recipe is the small JSON form a build writes, and an agent can write one by hand: layers of the catalogue's recordings, moved in pitch, cut, filtered, repeated, scattered (one clap becomes applause), drawn over time in level and pitch, carried past the listener, pulsing or drawn longer, with noise for air and a low sine for weight (`earshot recipe --example` prints the form; `earshot make --recipe roar.json -o roar.wav` renders it). The cookbook (`earshot recipe --list`) holds 99 recipes: 59 answer a request for their thing on their own, and 40 are sketches that an answer names only as a starting point. When the catalogue has a recording of the thing itself, the recording answers.

```
$ earshot make "a car crash" -o crash.wav
crash.wav: recipe/car_crash (3.11 s, peak at 1.58 s, -14 LUFS, clean) [recipe]
built from: tyres/screech; car_door/slam (-7 semitones); metal/drop (-5 semitones); glass/break; can/drop (-3 semitones)
built from parts by the cookbook recipe car_crash: no design of the catalogue is this sound; `earshot recipe car_crash` prints the recipe to change; the nearest designs: impact/car, boom/door, slam/door (sound=<id>)
```

Every field of a recipe: [docs/MAKE.md](../docs/MAKE.md#when-earshot-has-no-such-sound-build-it).
