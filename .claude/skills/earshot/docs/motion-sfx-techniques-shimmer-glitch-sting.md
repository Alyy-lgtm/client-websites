# Shimmer, glitch and logo sting — full synthesis recipes

Full synthesis detail for sections 9, 10 and 12 of `docs/motion-sfx-techniques.md`. Open this file when writing a shimmer, glitch or logo-sting forge recipe; the main document keeps only the summary numbers.

## 9. Shimmer / sparkle

This is decoration: use it only where something magical happens (an AI
generation reveal, a "new" badge), short and low in level. Pro categories: a
wide, glassy wash of highs; small bell-like notes scattered at random
("twinkle"); fine granular sparkle that drifts rather than strikes; a single
bright glitter burst with a fast tail (src 47, vendor categories via search
summary).

**Synthesis** [sv unless marked]

- Ping cloud: 15-60 short pings per second, as sine or FM-bell grains. Pitches
  come from a pentatonic or major scale in the music's key, between 2 and
  8 kHz (C7 2093 Hz to C9 8372 Hz). Each ping: 0.5-1 ms attack, 30-200 ms
  exponential decay, random pan, level ±6 dB at random. Density follows an
  envelope that swells with the motion and thins out at the end. Random pitches
  that are not on a scale clash with the music.
- Wash: noise high-passed at 6-8 kHz through a slowly modulated comb or
  flanger, ~18 dB under the pings.
- Shimmer reverb: the reverb's wet signal is pitch-shifted an octave up and fed
  back into the reverb input, so each pass climbs again. The shifted signal is
  not mixed straight to the output; the send level sets the strength. Add a
  low-pass in the loop, because shifting up adds highs (src 27, forum via
  search summary). Some designs add filtered delay with heavy feedback
  (src 27).
- Farnell's "transporter" (src 15/33) is a sci-fi shimmer; its patch values are
  in `docs/motion-sfx-techniques-farnell.md`.

**Processing.** High-pass at 1-2 kHz, a de-esser at 6-10 kHz, a long airy
reverb, width.

**Mistakes.** Fatiguing 8-12 kHz energy. Off-key pitches. Constant density
with no envelope. Too long or too loud.

## 10. Glitch / stutter / digital

**Techniques with numbers**

- Bitcrush (src 28): 8-12 bits for mild grit, 4-6 bits heavy (sweet spot 6-10),
  1-bit at the extreme. Sample-rate reduction to ~8 kHz for warmth or ~2 kHz
  for harsh aliasing. Crush after an EQ that isolates 500 Hz-2 kHz, so the low
  end stays intact. A heavily crushed copy 20-30 % under the clean signal
  (src 28). Low-pass or a gentle high shelf after crushing (src 29).
- Buffer repeats (src 28): slices of 5-50 ms (start at 10-30 ms), repeated 4-8
  times. Tighten the spacing for ramps or keep it even for stutters;
  tempo-wise 1/32 to 1/64 notes. Step the repeat rate from 1/16 toward 1/64
  for an accelerating fill (src 29).
- Granular (src 28): grains of 1-100 ms. 5-20 ms gives distinct artifacts;
  start at 20-30 ms. Smaller grains sound more digital and stuttery, larger
  ones smoother.
- Time-stretch artifacts: 400-800 % stretches, using the first 100-200 ms of
  the warped audio (src 28). Reverse slices, random pitch jumps, odd-length
  cuts (src 30).
- Sources (src 29): sharp transients with clear pitch survive chopping; pads
  and noise smear into atmospheres.
- Keep a steady sub or bass under the glitch so the low end does not thin out
  (src 29).
- Computed digital sources: R2D2-style chirps are random-stepped tones with
  random glides (Farnell's values: src 15/34, in
  `docs/motion-sfx-techniques-farnell.md`). Data chirps [sv]: square or pulse
  bursts at 1-4 kHz, 5-30 ms long, a new pitch per burst. Electrical buzz
  [sv]: mains harmonics, gated.

**For motion design** [sv]: glitch hits are short (100-400 ms) and lock to the
visual glitch. One buffer slice per glitched video frame (33 ms at 30 fps,
42 ms at 24 fps) makes picture and sound stutter together. `fx.glitch` /
`fx.stutter` / `fx.crush` / `fx.granular` already implement the operations.

**Mistakes.** Overuse. Chops drifting off the grid. Stacked harshness from
crushing plus aliasing. A thin low end. Judging the glitch only in solo
(src 29).

## 12. Logo sting / reveal

**Anatomy.** A build (riser or reverse swell, 0.5-2 s) → a stop-down (0.1-0.5 s
of near silence) → a hit (an impact with a sub) on the logo frame → a tonal
tail or "bloom" (2-4 s) that resolves the music (earshot). Real examples:

- Netflix "ta-dum": Lon Bender's wedding ring knocking on a cabinet, mixed
  with a hammer on an anvil and other sweeteners, then a synth-like "blossom"
  from an effects-laden guitar placed directly after the knock. The brief was
  tension, release and quirkiness; 20-30 versions were tried (src 32).
- Google "Super G": two piano notes an octave apart, flammed, in under 1.5 s
  (src 18).
- THX Deep Note: voices converging from random pitches to a wide chord
  (src 34).
- Sonic logos are usually 2-5 s, with 3 s the most common figure. Lenovo
  specifies a 3 s end-bumper version (src 33, vendor sources via search
  summary).

**Synthesis** [sv]

- Hit: the impact recipe with the sub shortened to 0.8-1.5 s.
- Tonal bloom: a chord (root, fifth, octave, optionally a major third or
  ninth) in the music's key, built from FM or modal bells plus a pad. It
  enters 0-30 ms after the hit with a 50-200 ms attack and a low-pass opening
  from ~1 kHz to 6-8 kHz. Shimmer reverb on the bloom only.
- Optional: a reverse swell (the hit's own reverb, reversed) for 0.3-1 s into
  the hit (`fx.reverse_swell`), or a convergence riser ending on the bloom
  chord.

**Timing.** The hit lands on the logo's landing frame. Finish within ~0.5 s of
the last frame. The strongest hit of the last 4 s rings out 2.0-3.6 s in 5 of
7 pro films (earshot).

**Mistakes.** A long fade-out or dead air at the end (earshot). A riser that is
too long. A tonal tail out of key. Everything at once with no stop-down. A sub
tail that outlasts the picture.
