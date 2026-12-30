# Whoosh, riser and downlifter — full synthesis recipes

Full synthesis detail for sections 1-3 of `docs/motion-sfx-techniques.md`. Open this file when writing a whoosh, riser or downlifter forge recipe; the main document keeps only the summary numbers.

## 1. Whoosh / swish / swipe

**Anatomy** (src 1-5)

| layer | job | notes |
|---|---|---|
| air body | the motion itself | filtered noise band that moves; pink is smoother than white (src 1) |
| texture | material and distance | cloth, paper, brush (src 4); cymbal swells exaggerate the peak (src 2) |
| tonal / style | identity, "digital" or "designed" feel | optional, and it gets repetitive if overused (src 4) |
| low weight | size | sine or hum for big moves (src 2, 3) |
| landing | the stop | a separate impact, click or pop, only when the object visibly stops (src 4) |

All layers share one peak moment (src 2, 3). Doppler: the pitch rises on
approach and falls after the pass (src 1).

**Durations, matched to the move.** Quick UI swipes or fast cuts, 0.25-0.5 s
(src 1). A small card crossing ~10 % of the screen takes about 180 ms (src 4).
A title reveal is about 0.48 s (src 4). A general whoosh is ~0.8 s (src 1). A
product fly-by is 1.15 s with its peak at 620 ms, i.e. 54 % (src 4). A heavy
close pass is about 1.2 s (src 4), and big reveals run 1 s or more (src 1).
Make separate short, medium and long variants rather than time-stretching one
file, because stretching smears transients (src 4).

**Envelope.** The sound starts quietly, builds quickly to its loudest point,
then trails off (src 3). Mark three points: prepare (motion starts), cross
(fastest frame or cut), release (src 4). Put the peak at 50-70 % of the length.
The rise follows an accelerating curve (power 2-3, or exponential in dB); the
fall is an exponential decay at about twice the rate of the rise [sv]. Loudness
of a moving object goes roughly as speed³ (dipole radiation ~U⁶), which gives a
crisp, short top (earshot `whoosh.py` notes). Shorter, steeper rises read as
sudden; keep anticipation short when the visual should feel sudden (src 4).

**Synthesis** [sv unless marked]

- Source: pink noise (src 1). Use 2-3 band-pass bands at fixed ratios, e.g.
  1 : 1.6 : 2.5, moving together. One band is a noise wash.
- Air whoosh: band-pass Q 1-3. The centre sweeps from 300-600 Hz up to 1.5-5
  kHz at the peak, then falls back to 400-800 Hz. The sweep follows the speed
  curve: centre ∝ speed^0.5-1.
- Heavy whoosh: centre 150 Hz - 2 kHz, longer, plus a sine at 40-80 Hz swelling
  with the peak, about 12 dB under the body. For a cymbal-like peak, reverse a
  short noise-burst reverb tail into the peak (src 2).
- Swish (cane, whip, blade, thin fast object): 80-250 ms, brighter (2-10 kHz),
  steeper rise. Add a narrow aeolian whistle at f = 0.2·U/d (Strouhal; e.g.
  30 m/s past a 1 cm rod ≈ 600 Hz), as band-passed noise at Q 15-40.
- UI swipe (digital): 100-250 ms. High-passed noise (HP 300-800 Hz) plus an
  optional tiny tonal chirp (a sine gliding up an octave across the swipe,
  ~10 dB under the noise). No low end.
- Doppler: the frequency ratio across a pass is (c+v)/(c−v). At 20 m/s that is
  ≈ 2 semitones in total; at 50 m/s, ≈ 5 semitones (c = 343 m/s, src 39).
  Apply it to the tonal layer and the filter centre. Designed whooshes often
  exaggerate it to 3-12 semitones on the tonal layer.
- Pan: equal-power L→R following tanh((t−t_peak)/w), with narrow-wide-narrow
  width across the pass (src 4). Keep the mono sum intact.
- Tail: a short reverb for size (src 1), or a pitched delay for a sci-fi feel
  (src 1). If an impact follows, leave ~80 ms of silence before it (src 4).

**Processing.** Carve each layer's band, compress lightly to tie the layers
together (src 2), give the tail a short room or plate, and add a little
distortion only for aggressive whooshes (src 1).

**In the mix.** The loudest point lands on the cut or the fastest frame
(src 1, 4). It starts 0.2-0.6 s before (earshot). It sits under the picture; it
does not shout (src 1). Reserve the longest, widest whoosh for the biggest move
(src 4).

**Cheap-sounding mistakes.** Static noise with a volume fade and no filter or
pitch movement. Harsh unfiltered white noise. Too slow (it drags) or too fast
(it reads as a click). A tail running into the next event. A stereo sweep on every sideways move. A whoosh on a scene change where
nothing actually moves (src 4). (The rest of the whoosh failure modes are in
§14.)

## 2. Riser (uplifter, build)

**Anatomy.** A noise riser (the filter opens), a tonal riser (the pitch rises),
an optional texture or granular layer, a rhythmic element (accelerating LFO,
tremolo or roll), and a growing reverb (src 6, 9). Use 3-4 elements at most
(src 7). **Let one motion lead**: filter for noise sources, pitch for tonal
ones; the others support it (src 7).

**Synthesis**

- Noise: low-pass or band-pass at 24 dB/oct, cutoff 150 Hz → 10 kHz over the
  length, resonance 15-20 % (src 6; Q ≈ 1.5-3 [sv]). The noise layer peaks
  slightly earlier than the tonal layer (src 6).
- Tonal: saw or triangle, 5-7 unison voices detuned 10-15 cents (src 6). Pitch
  rises +12 to +24 semitones, narrowing to 12 near the peak (src 6). Stack
  layers at 0 / +12 / −12 st that fade in at different times (src 6). Detune
  can widen as it rises (src 8).
- Accelerating modulation: LFO rate 1/2 note → 1/16 note (at 120 BPM, 1 Hz →
  8 Hz), depth 10 % → 70 % (src 6). LFO speed and intensity rise together
  (src 9).
- A frequency shifter from 0 to +200 Hz (src 6) gives an inharmonic, sci-fi
  lift.
- **Curves are exponential, not linear**: most of the change lands in the last
  beat or two (src 7). For example p(x) = p0 + (p1 − p0)·x³, with x = t/T, or
  exponential in log-frequency [sv].
- Level: −20 dB → 0 dB across the riser (src 6), on the same accelerating curve.
- Endless rise (Shepard-Risset): octave-spaced sine (or saw) partials under a
  raised-cosine loudness envelope over log-frequency, all gliding up together
  (src 35). Each layer must cover a full octave, or the reset is audible
  (src 6). Fade the top and bottom layers (src 7).
- "Convergence" reveal riser (THX Deep Note): 30 voices start at random pitches
  between 200 and 400 Hz and glide to a chord spanning three octaves (src 34).
  That is a riser that resolves into the logo chord.
- Width grows into the peak (src 7). Reverb grows too: size 30 % → 70 %; 2-3 s
  decay at 20-30 % wet for short risers, up to 6 s at 40 % for long ones
  (src 6).
- Reverse swell: reverse a reverb tail so it rises into the hit (src 40).
  `fx.reverse_swell` does this.

**Length.** In a launch film, 1-4 s (earshot). In music, 4 bars for short
transitions and 8-16 bars before a drop (src 6).

**Ending.** The peak lands exactly on the downbeat or the reveal frame; a
climax that arrives late steps on the new section (src 7). Then cut it
abruptly, duck it 3-6 dB just before the drop (src 6), or leave silence for
0.1-0.5 s (earshot) or one beat (src 7), then the impact. A riser ends in a hit
or a short silence (src 9).

**Cheap-sounding mistakes.** Energy piling up below 100 Hz (high-pass it,
~150 Hz). A climax that lands after the downbeat. No release, so it feels
relentless. Too much white noise or saturation (src 6).

## 3. Downlifter (downsweep, fall)

The mirror of a riser, placed on beat one of the new section or right after an
impact. It is a push-and-release after the build (src 7). Length 0.5-4 s [sv].

**Synthesis**

- Noise: the filter starts fully open and closes, low-pass from 8-12 kHz down
  to 200-400 Hz (src 49, forum answer via search summary; values [sv]).
  Band-pass with extra bandwidth and resonance also works (src 8).
- Tonal: pitch falls 12-24 st [sv]. For the pitch-down impact, a sine-square
  wave with an envelope on pitch *and* on the low-pass cutoff keeps the
  harmonics audible as the fundamental drops below hearing (src 8).
- **Decelerating curves**: fast at first, slowing at the end, i.e. exponential
  decay with a time constant ≈ length/3 [sv].
- Level decays while the reverb gets wetter: the dry part dies first [sv]. An
  LFO whose rate is shaped by a reversed envelope, plus phase modulation and
  flanger, gives the classic synth downlifter (src 50).
- Tape-stop variant: playback rate glides to 0 over 0.3-1 s (`fx.tape_stop`)
  [sv]. How steep the fall is sets whether it feels like a lazy sag or a hard
  yank (src 51, search summary).

**Mistake.** A downlifter that masks the drop it follows: keep it 6-10 dB
under the impact [sv].
