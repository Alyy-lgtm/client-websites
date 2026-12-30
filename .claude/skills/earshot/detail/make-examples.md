# Recipes: a web page, a game, a film

Detail for [docs/MAKE.md](../docs/MAKE.md#recipe-a-web-page). The worked web-page, game and film recipes: the sprite code, the landing-page spec, variations and loops, and a scene of real footage.

```bash
earshot make --set ui -o public/sounds --format webm,mp3 --sprite sprite
```

Ogg Vorbis does not play in Safari before 18.4; webm (Opus) with an mp3 (or m4a) beside it plays everywhere, and the
map lists `sprite.webm` first. One request loads every sound. With the Web Audio API and the map:

```js
const ctx = new AudioContext();
const map = await (await fetch('/sounds/sprite.json')).json();
const buf = await ctx.decodeAudioData(await (await fetch('/sounds/' + map.src[0])).arrayBuffer());
function play(name) {
  const [start, len, loop] = map.sprite[name];
  const src = ctx.createBufferSource();
  src.buffer = buf; src.connect(ctx.destination);
  if (loop) Object.assign(src, {loop: true, loopStart: start / 1000, loopEnd: (start + len) / 1000});
  src.start(0, start / 1000, loop ? undefined : len / 1000);
  return src;
}
document.querySelector('#save').addEventListener('click', () => { ctx.resume(); play('success'); });
```

The snippet loads the first file of `src`; to fall back, try `map.src[1]` when decoding fails. With howler.js the
map is the options as they are: `new Howl({src: map.src.map(f => '/sounds/' + f), sprite:
map.sprite}).play('success')`, and howler picks the first format the browser plays. Browsers start audio only after
a user gesture, hence `ctx.resume()` in the click. Keep frequent sounds (taps, hovers) rare in practice; the set
levels them low already. A loop's own file is webm and flac; inside the sprite it is safe in the webm, not in the
mp3 (the seam).

**Which moments get a sound.** A page plays a sound for what the user did on purpose and for what came of it: a
switch thrown, a form sent, a payment gone through, an error, a message arriving. It plays none for what happens by
itself or all the time: the page loading (no browser plays audio before the first click), scrolling, an animation,
the pointer crossing its links. This is common practice, not a measurement. The seventeen roles are a palette, not
a list to use up: a landing page with a pricing toggle, a sign-up form, a modal and a toast is served by three to
six sounds. A spec without `set` makes only the ones it lists:

```json
{"sounds": [{"name": "open", "want": "a modal opening"},
            {"name": "toast", "want": "a toast notification"},
            {"name": "error", "want": "an error sound for a wrong email address"},
            {"name": "card", "want": "a soft low thump when the pricing card settles"},
            {"name": "paid", "want": "a payment success sound"}]}
```

```
$ earshot make --spec landing.json -o sounds
5 sounds in sounds (wav), manifest.json
open.wav: open/drawer (0.68 s, peak at 0.39 s, -14 LUFS, clean) [opening]
toast.wav: notify/knock (0.40 s, peak at 0.01 s, -18 LUFS, clean) [toast notification]
error.wav: error/knock (0.58 s, peak at 0.19 s, -18 LUFS, clean) [error]
  not understood: address
card.wav: thump/soft (0.09 s, peak at 0.03 s, -24 LUFS, clean) [thump, card, settles, soft]
  not understood: pricing
paid.wav: success/shutter (0.36 s, peak at 0.10 s, -15 LUFS, clean) [payment success]
```



```
$ earshot make "three variations of a footstep on gravel" -o step.ogg
step_1.ogg: step/pebbles (0.51 s, peak at 0.10 s, -15 LUFS, clean) [gravel, footstep]
step_2.ogg: step/pebbles (0.40 s, peak at 0.07 s, -16 LUFS, clean)
step_3.ogg: step/pebbles (0.60 s, peak at 0.02 s, -16 LUFS, clean)
played: one event; the action: events=<n> or say it ("footsteps", "knocking", "three knocks")
also: step/gravel, step/floorboard, step/heels

$ earshot make "a campfire" -o fire.ogg --dur 24
fire.ogg: fire/camp (24.00 s, peak at 19.96 s, -22 LUFS, seamless loop, clean) [campfire]
also: fire/large, fire/small, fire/whoosh
```

- **Variations.** A game plays a footstep hundreds of times: ask for 6-12 takes (`--n`, or "six variations") and
  pick one at random per play. For a learned design the first takes are its different recordings, then new takes
  of them; for an invented one, two seeds differ in timing, strike points and events. The three takes above are
  three single steps cut from one recording, of different length and level: single takes are levelled to
  their own peak, so pick-at-random sets are better made as a set (`"n": 8` in a spec), where every take gets the
  kind's level.
- **Loops for levels.** Ambience is a seamless loop by default. A learned bed is stitched from its recording without
  a loop point; a longer loop repeats less. Ship loops as ogg, webm, wav or flac, not mp3 or m4a.
- **One family.** `--set game` (modern, kalimba theme) or `--set arcade` (chip); add or replace sounds with a spec,
  for example the learned `person/fall`, `punch/body` or `explosion/near` in place of the invented action sounds.
  Levels inside a set follow the kind table in [make-sets.md](make-sets.md): a coin sits under an explosion, a step under a coin.
- **Chip sound** only when the request asks for it ("8-bit", "retro", "chiptune", "arcade") or the theme is retro.
- **Rewards are figures, blows are blows.** A coin, a power-up and the end of a level come as figures on an
  instrument without being asked: "a coin pickup" is `coin/bright` (0.69 s of glockenspiel), "a level complete
  fanfare" `win/fanfare` (2.90 s on a marimba). One enemy defeated is a blow (`hit/crit`, 0.59 s) and a boss
  defeated the fanfare; the player's own death is the falling tune (`lose/descend`, 2.14 s). Every action the
  player repeats (steps, jumps, hits, coins) wants several takes; a menu one small sound for moving and one for
  choosing.



```
$ earshot make "a logo reveal" -o logo2.wav
logo2.wav: logo/bag (0.47 s, peak at 0.30 s, -14 LUFS, clean) [logo reveal]
also: logo/door, sting/reveal, boom/short

$ earshot make "logo reveal" --voice felt_piano --pitch D4 -o logo.wav
logo.wav: logo/bloom (3.97 s, peak at 0.29 s, D4, felt_piano, -14 LUFS, clean) [logo reveal]
also: logo/duo, logo/motif, logo/bag

$ earshot make "a forest at night" -o night.wav --no-loop --dur 10
night.wav: jungle/night (9.96 s, peak at 7.11 s, -22 LUFS, clean) [night, forest]
also: night/crickets, forest/morning, rain/wood
```

The night is a learned bed (a recording of a jungle at night), rendered once with a fade in and out.
For the film's moves and hits see [Film and motion](../docs/MAKE.md#the-catalogue-family-by-family). A logo with notes is asked for in words that
name music (a voice, "a sonic logo", "a motif"); "a logo hit" or "a logo reveal" without them gets a short low hit
or a swell of air into one (`logo/bag`, `sting/reveal`).

- **Few effects**: motion films are led by music; give two to five moments a sound (a stop and the hit after it,
  something appearing, a click, the title, the logo) and leave the rest to the music. The skill's "Scoring a motion
  video" says which words give which sound.

- **Beds once, not looped**: `--no-loop` gives a scene with a fade in and out at the length the shot needs.
- **In the film's key**: `--pitch` or "in D" for logos, stingers and notes, so they sit with the music.
- **The bank roles with sync points**: `earshot make --set film` renders a starter kit as files. For effects placed
  on cue frames use the bank's kits (`earshot kit init --preset launch`, `kit render`): every take carries its
  measured onset, peak and end, and `kit.place`, `kit.gain_db`, `kit.bed_level` and `kit.space_run` place and level
  it against the music ([SFX.md](../docs/SFX.md)). A made file starts when its sound does (within 2 ms); where its loudest
  moment lies is measured below.
- **Check it landed**: `earshot timeline mix.wav --video film.mp4 --cues cues.json` and `earshot sheet` (the
  listening half, README).

**Where a made file's loudest moment lies.** Every result line says it (`peak at`), and `--json` gives `peak_s`,
`onset_s` and, for a row, `events_s`. earshot does not put files on a timeline: the editor, ffmpeg or the page's
code does. To put a hit on the frame at t, start the file at t minus `peak_s`. A whoosh's loudest moment goes on the
fastest frame of the move; a riser ends on its loudest moment, so it starts its own length before the reveal.

**A scene of real footage** (a film scene, a cooking clip) takes one bed for the place and the real sound of each
thing the picture shows being done, asked for as that thing. Made as one spec, the bed comes out 9 to 16 LU under
the things done in it, a first balance to mix from (`"lufs"` in an entry sets one sound's own level):

```
$ earshot make --spec scene.json -o scene
5 sounds in scene (wav), manifest.json
rain.wav: rain/street (7.93 s, peak at 4.12 s, -30 LUFS, clean) [terrace, rain]
  7.93 s, shorter than the 8 s asked: the longest this sound is made
door.wav: door/shut (2.54 s, peak at 1.27 s, -20 LUFS, clean) [door, shut]
keys.wav: keys/bunch (4.21 s, peak at 1.57 s, -15 LUFS, clean) [keys jingling]
  played: 18 events (a recording of the whole action)
phone.wav: phone/vibrate (1.64 s, peak at 0.38 s, -15 LUFS, clean) [phone, table, vibrating]
thunder.wav: thunder/distant (7.70 s, peak at 3.22 s, -21 LUFS, clean) [thunder, distant]
```

The door is the right recording: a word that says which one or in which room ("front", "kitchen") leaves the thing
known, while one that names another thing ("a vault door") is answered as a guess that says so.

The entries asked for "steady rain on a terrace, 8 seconds, no loop", "the heavy wooden front door falls shut",
"keys jingling", "a phone vibrating on a table" and "distant thunder". A thing the catalogue has no recording of
comes back as a guess that says so: "a fire alarm" answered `also (the pick is a guess: earshot makes no fire
alarm; timer/done is only the nearest sound it has)`. Leave such a moment silent or record it; a stand-in
is heard as one. A designed sound (a whoosh between cuts, a pop for a caption) belongs on the few cuts or captions
the edit wants felt, not on each.
