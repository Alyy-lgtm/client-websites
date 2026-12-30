# The request language

Detail for [docs/MAKE.md](../docs/MAKE.md#the-request-language). How words are read into a brief: the worked request table, the worked calls, and how well requests are understood.

`earshot.brief.read` turns words into a brief without any model, from the tables in `earshot/sounds/lexicon.py`.
How the words were read (`earshot.brief.read`, run on each request; `brief.rank` gave the top design):

| request | read as | top design |
|---|---|---|
| `a soft wooden success chime for a finance app, 400 ms, in D` | concepts success, bell; hard -0.5, energy -0.3; material wood; dur 0.4; key D | success/rise |
| `an error sound but not too loud` | error; energy -0.42 | error/knock |
| `the opposite of a success sound` | error | error/knock |
| `a much bigger, darker whoosh` | whoosh; size +0.84, bright -0.6 | whoosh/deep |
| `a kalimba note in E` | note, voice kalimba; key E | note/kalimba |
| `a two-note success chime in D minor` | success, bell; key D, scale minor | success/rise |
| `three variations of a footstep on gravel` | footstep; n 3 | step/pebbles (learned) |
| `8-bit coin pickup` | coin; material retro (chip designs only) | coin/chip |
| `rain on a tent, no loop` | rain | rain/tent |
| `seamless forest ambience, 30 seconds` | forest, ambience; loop on; dur 30 | forest/morning |
| `toggle dark mode` | toggle; bright -0.6 | toggle/key_down |
| `a wooden drawer closing` | close; material wood | drawer/wood (learned) |
| `a sword being drawn` | swing | sword/draw (learned) |
| `a kick drum` | kick drum | kick/soft |

What is recognised:

- **The thing, the job or the sound.** A thing ("a light switch", "a cork", "a drawer"), a job ("success", "coin
  pickup", "logo reveal", "level complete") or a sound ("chime", "whoosh", "rain"), often several, mapped to
  canonical words, the longest phrase first. The first one named is the head of the request. What follows "with"
  describes a part of it, what follows "for", "when", "during", "each time" ... once the head is named is where it
  plays: both count less ("a tiny bright tick each time a step number changes in the corner" is `tick/soft`; the
  step is no footstep). A word of a moment is read as what the thing does: a card or a panel that settles lands
  softly ("a soft low thump when the pricing card settles": `thump/soft`), while energy or dust that settles
  winds down; "careful" or "cautious" before a thing say how it is done ("one careful step on creaky wooden
  planks": `step/floorboard`) and alone are a warning. A multi-word job of a design ("page turn", "saw lead")
  matches only as the whole phrase; its single words count no more than a tag. A learned design answers only when
  its thing is named ([Learned sounds](../docs/MAKE.md#learned-sounds)).
- **Feelings as axes.** Adjectives become offsets on [the eight axes](../docs/MAKE.md#the-eight-axes) ("soft" lowers hard and
  energy, "darker" lowers bright, "bigger" raises size, "longer" raises ring, "drier" lowers space), and also
  hints that break ties inside a family ("crisp" finds `whoosh_fast/crisp`). Intensifiers scale them ("a little",
  "much", "very").
- **Negation and comparison.** "not harsh", "not too loud" flip the adjective; "not an error" turns a named job into
  one to avoid; "the opposite of X" and "X but the other way" turn X into its opposite; "like a ..." is a
  comparison; what follows "than" is a reference and is skipped.
- **Material and voice.** An instrument named as the thing itself ("a kalimba note", "marimba hit") asks for a
  note of that voice; one named as the player ("a success chime on a kalimba", "a notification on a harp", "a
  success sound with pizzicato strings", "an error sound on a soft piano") sets the voice of a figure, and a
  voice asked for by name is always played. Material words ("wooden", "glass", "metal", "soft", "digital",
  "8-bit") steer the ranking toward designs of that material, and on a tonal design with no voice asked for they
  pick the voice made of it: wood a marimba, glass a glockenspiel, metal a vibraphone, soft a felt piano, digital a
  glass pluck, retro a square lead (`registry.VOICE_OF`; this wins over the theme's voice). A voice or material
  that chose the design is not reported as unused.
- **Numbers.** Lengths ("400 ms", "2 seconds", "half a second") set how long a pad is held, how long a loop or a
  whoosh is, and how long a figure of notes sounds: shorter than it rings, it keeps its spacing and the hand damps
  it so that it ends at that length (a figure that does not fit is played faster, down to 70 ms between notes;
  shorter still, the result says `as short as this sound can be: 0.26 s`); a longer length changes nothing, a
  struck note rings as it rings (`rings out in 1.85 s, shorter than the 3 s asked for`). Any other length a design
  cannot keep (a struck sound has no length) is said in plain words (`0.43 s, not the 2 s asked: ...`). "Under 300 ms" is a
  ceiling: it prefers shorter designs and shortens only a design that is longer, as a length. A pitch ("C6", "440
  Hz", "middle C"), a key ("in D", "in the key of Bb minor"), how many takes ("three variations", "5 versions", "a
  few takes"; at most 12) and how many notes ("a two-note chime", "three rising notes", "twice"). A key moves a
  tonal design's root to the nearest note of that key; a minor key (in the request or the theme) turns a figure's
  major thirds, sixths and sevenths into minor ones.
- **One event or the action.** For a thing a person does several times in a row, a plural, an action word, a count
  or a length ("footsteps", "knocking", "three knocks", "5 seconds of typing") asks for the action, a bare singular
  or "a single" for one event ([Performances](../docs/MAKE.md#learned-sounds)). A counted action of any one-shot ("four knocks on
  the table", "three claps", "a countdown 3 2 1") is one file of that many events; a count of separate things ("five
  coin pickups", "3 variations") is that many files. The action form of a row word ("clapping", "clicking",
  "beeping", "tapping") is a row at the pattern's pace. A length asked with an action ("three knocks, 2 seconds",
  "clapping, 4 seconds") is the file's length, the events spread over it at a pace a hand keeps.
- **Interface and motion jobs.** A request for an interface job ("a success sound", "a notification", "toggle dark
  mode") gets the interface design of that job, a normal sound (`lexicon.INTERFACE_JOBS`); a motion job ("a title
  hit", "a logo reveal", "a transition") gets the film group's hits, thumps, ticks and whooshes. Neither gets a
  design made of notes unless the words ask for music (an instrument, a chime, a jingle, a melody, a motif, a pad)
  or for chip sound, or the request is for a game.
- **Things earshot does not make.** A request always gets a sound. When the thing that makes it, or what the thing
  does, is a word neither the lexicon nor any design's name or job knows ("a dial-up modem", "a vault door"), the
  answer is the nearest design and says so: `also (the pick is a guess: earshot makes no dial up modem; dial/click
  is only the nearest sound it has): ...`. The nearest is chosen by
  the kind of sound the word names (a growl is a low rumble, a hiss a spray of air, a whisper a sigh:
  `lexicon.SOUND_KINDS`), else by the words of the request that are known, never passed off as the thing.
- **On, in, against, into.** What follows these words after the sound is its surface, ground, material or place,
  not a second sound: "rain on wood" is rain and no forest, "a ball bouncing on wood" the ball. The surface picks
  among the sound's own designs ("footsteps on gravel"), a surface none of them has picks the nearest one and says
  so ("rain on a tarp": `no rain on a tarp: rain/tent is the nearest surface`; `lexicon.SURFACE_KIN`).
- **German.** A request in German is read word by word through a table of about 250 sound words
  (`lexicon.GERMAN`): "Regen auf Holz" is read as "rain on wood", "Schritte auf Kies" as "footsteps on gravel".
  A request with a word the table lacks, or in another language, is still answered as a guess that says "write it
  in English".
- **Direction.** "rising", "falling", "going up" ... prefer designs whose gesture moves that way.
- **Loop or not.** "loop", "seamless", "looping", "endless" ask for a loop; "no loop", "one-shot" for the scene
  once.
- **8-bit.** "8-bit", "retro", "chiptune", "arcade" make chip sound a hard filter: only chip designs answer, and
  chip designs answer nothing else.
- **Where it plays.** Domain words ("app", "game", "film", "platformer") weigh designs made for that domain.
- Words nothing knows come back under `not understood` and count only a little:

```
$ earshot make "a squishy success chime, longer" -o sq.wav
sq.wav: success/rise (1.85 s, peak at 0.20 s, G4, marimba, -14 LUFS, clean) [success, chime]
also: success/triad, success/done, success/fifth
not understood: squishy
```

What reached the render, on real calls:

```
$ earshot make "a soft wooden success chime for a finance app, 400 ms, in D" -o wood.wav
wood.wav: success/rise (0.40 s, peak at 0.21 s, D4, marimba, -14 LUFS, clean) [success, chime]
also: success/done, success/fifth, success/triad

$ earshot make "a success chime on a kalimba, softer" -o kal.wav
kal.wav: success/rise (0.79 s, peak at 0.09 s, G4, kalimba, -14 LUFS, clean) [success, chime]
also: success/done, success/fifth, success/triad

$ earshot make "a two-note success chime in D minor" -o minor.wav
minor.wav: success/rise (2.64 s, peak at 0.22 s, D4, marimba, -14 LUFS, clean) [success, chime]
also: success/fifth, success/done, success/triad

$ earshot make "a kalimba note in E" -o kalimba.wav
kalimba.wav: note/kalimba (1.06 s, peak at 0.00 s, E5, -14 LUFS, clean) [kalimba, note]
also: pluck/kalimba, pluck/kalimba_ring, pluck/kalimba_soft
```

"Wooden" played a marimba and the key D moved the root from G4 to D4; "400 ms" is kept the way a player keeps it:
the three notes at their spacing, then the bars damped by the hand so the sound ends at 0.40 s (without a length,
the last note rings out for about 2.6 s). In D minor, `success/rise` (a major third up) rises a minor third.

**How well requests are understood.** On five development sets of requests (A, B, D, E and G) the first
pick is right for 91.8 to 96.8 % and one of the top three for 95.9 to 99.1 %. On 220 held-out requests written by
someone who never saw the catalogue (half long descriptions of a sound that never name it, half casual requests),
scored once on an earlier reader, the first pick was right for 69.1 % and one of the top three for 76.4 %.
Development numbers are optimistic by construction. Requests that name the thing or the job do far better than
descriptions of a mood or paraphrases; about one held-out request in three or four needs a second call, which is
what `also`, the guess note and `--sound ID` are for. Every set and how it was scored:
[VALIDATION.md](../docs/VALIDATION.md#understanding-requests).
