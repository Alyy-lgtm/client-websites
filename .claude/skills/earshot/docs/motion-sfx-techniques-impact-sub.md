# Impact, braam and sub drop — full synthesis recipes

Full synthesis detail for sections 4-5 of `docs/motion-sfx-techniques.md`. Open this file when writing an impact, braam, sub-drop or 808 forge recipe; the main document keeps only the summary numbers.

## 4. Impact / hit (and braam)

**Anatomy** (src 9, 10, 11)

| layer | job | sources and numbers |
|---|---|---|
| transient | the timing, the "crack" the ear locks onto | short bright burst, mostly above 1 kHz: snare, clap, stick or a noise burst; shorten its tail (src 10) |
| body | weight and character | kick, tom, taiko, metal resonance, gong (src 9, 10) |
| sub | punch you feel | sine at 30-60 Hz with a pitch drop over 200-400 ms (src 10) |
| tail | size and space | long dark reverb on the body; sub stays dry (src 10); the tail is typically a long reverb that fades (src 9) |
| sheen / atmos | top and air | processed cymbal, metal, an atmospheric sound (src 9) |

An example stack: distorted kick + high percussive element + processed cymbal +
sub + atmosphere (src 9). Before the impact: pull back to near silence,
because dynamic contrast makes the slam (src 11). Or use a reverse swell into
it (src 40).

**Synthesis** [sv unless marked]

- Transient: a noise burst of 2-10 ms with an envelope raised to the 2nd-4th
  power (Farnell's bell striker: 10 ms of noise, env⁴, src 15/06),
  high-passed or band-passed above 1-2 kHz, plus a 1-3 ms click. 0 to −6 dB
  against the body peak.
- Body (drum-like): a sine or triangle starting at 100-180 Hz and falling to
  45-70 Hz with a pitch time constant of 30-80 ms. Add inharmonic membrane
  overtones at ×1.59, 2.14, 2.30 that die faster than the fundamental (earshot
  `impact.py` notes). Metal body: a cloud of inharmonic modes from 300 Hz to
  4 kHz with decays falling as frequency rises.
- Sub: a sine starting 12-24 st above its end note and falling exponentially
  over 200-400 ms (src 10). Its final note is tuned to the track's key
  (src 10). For trailer and logo hits, let it ring for 800 ms or more; game
  and UI hits get a few hundred ms (src 10).
- Big explosive boom: Farnell's "fireball" and "blast" values are in
  `docs/motion-sfx-techniques-farnell.md`.
- Size trick: render a bright layer (noise, metal) and play it back 2-3 octaves
  down (¼-⅛ speed) for sub-heavy material. This beats pitching down an
  already sub-heavy sound (src 9).
- Tail: a 2-6 s reverb with frequency-dependent decay (lows ring longest),
  darkened (LP 3-5 kHz), pre-delay 10-30 ms. A flanged tail (a comb whose
  delay drifts) gives the descending partial fan heard in trailer hits
  (earshot `impact.py`).

**Processing.** Distortion on body and transient, then EQ and compression
(src 9, 10). Bus compression or a little OTT for trailer and electronic
styles, but over-compression flattens the transient (src 10). High-pass below
about 25 Hz (src 10). Pan the layers (src 9), but keep transient and sub
centred [sv]. Limit the finished sum (src 9).

**Braam.** A long, loud, low brass note at C1-C2 (≈ 33-65 Hz), with layers an
octave apart (C0, C2 under C1). Vary the intonation or playing technique per
layer. Automate distortion on one or more layers, bend the pitch down
gradually, and put the group through a reverb (src 9). For synthesis [sv]:
3-6 detuned saws per octave layer through a low-pass whose cutoff opens from
200 Hz to 1.5-3 kHz over 50-150 ms (brass "blat"), then settles to ~800 Hz.
Waveshaper drive rising over the note, a −1 to −3 st bend over 2-4 s, and a
sine sub under it.

**In the mix.** On the frame. Rare: the riser → stop-down → impact move happens
once or twice per film (earshot). The biggest sounds are saved for the biggest
moments (src 42).

**Mistakes.** Generic stock stingers (src 11). The rest of the impact failure
modes are in §14.

## 5. Sub drop (and 808 boom)

**Anatomy.** A sine gliding down into the sub-bass region. It is usually a pure
sine because it has no harmonics. Designers add subtle distortion or harmonics
so it survives phones and laptops. The glide lasts from a fraction of a second
to a few seconds: a quick punchy drop reinforces an impact; a long descent
signals dread. It usually sits under an impact or downbeat as its low
foundation, with the surrounding elements high-passed to make room (src 12).

**Synthesis** [sv unless marked]

- Pitch: start 1-2 octaves above the end note; end at 30-45 Hz, tuned to the
  key. Glide exponentially in frequency (constant semitones per second, or
  faster at first) over 0.4-3 s.
- Amplitude: a 2-5 ms attack ramp, starting at a zero crossing so it does not
  click. Hold ~30 % of the length, then an exponential decay. End on a fade,
  never a cut.
- Small speakers: phones cannot reproduce much below ~300 Hz, yet the ear
  infers the missing fundamental from its harmonics (src 37). So add a
  parallel saturated copy (tanh, drive 6-12 dB) low-passed at 200-400 Hz under
  the clean sine (a clean sub plus a distorted duplicate, src 48), or
  synthesise the 2nd and 3rd harmonics directly at −12 to −20 dB.
- 808 tutorials put the base sine at ~40-60 Hz, the pitch starting 1-2 st high
  and falling within 10-30 ms for a click-like attack (a bigger, longer pitch
  fall gives a more obvious sweep), and the amplitude at ~5 ms attack, ~700 ms
  decay, no sustain, 400-500 ms release (src 14, search summary).
- 808-style boom: a sine at 32' (around C1-C2), fastest attack, decay fully
  open, sustain down. The pitch envelope decides kick vs boom: shorter decay
  gives a kick, longer gives a boom. Then saturation (harmonics), mono,
  compression and a low shelf cut. Avoid a sub-oscillator, because its extra
  harmonics muddy the sub (src 13).
- Mono, always. One sub at a time in the whole mix (earshot).

**Mistakes.** A pure sine that vanishes on phones (src 12, 37). Clicks at the
start or end. Energy below 25 Hz (src 10). Reverb on the sub. A sub that is
not in key (src 10).
