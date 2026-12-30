# Farnell patch values for motion-design SFX

Exact synthesis values from Andy Farnell, *Designing Sound* (MIT Press), Pure Data
practicals (patch values read from the code listings, src 15 in
`motion-sfx-techniques-references.md`). These are the deep patch listings behind
`docs/motion-sfx-techniques.md`; open this file when writing a recipe that needs
one of these specific sounds, not on every turn.

## Bell striker (impact transient, src 15/06)

10 ms of noise, envelope raised to the 4th power (`env⁴`). High-pass or band-pass
above 1-2 kHz, plus a 1-3 ms click.

## Explosive boom (src 15/31)

- "Fireball": noise band-passed at 70 Hz, then low-passed at 70 Hz twice.
  Attack 100 ms, decay 8 s.
- "Blast": high-passed noise through a resonant low-pass near 7 kHz, swept in
  30 ms, driven ×50 into a hard clip.

## Mechanical / plastic click (src 15/19)

White noise → band-pass 5 kHz, Q 12. Envelope: a 1 ms ramp up, then a 20 ms ramp
down starting at 2 ms, **squared** before it multiplies the noise. A reusable
click abstraction takes (attack ms, decay ms, centre Hz) with Q 8.

- Push-button composite: clicks at 0 ms (1/20 ms, 4 kHz), 30 ms (1/50 ms,
  3 kHz), 140 ms (4 kHz) and 150 ms (7 kHz). All are summed into a 50 ms delay
  line whose output goes through ×0.1 gain and a band-pass at 700 Hz Q 3, fed
  back for a small resonant body.
- Slide switch: pink-noise "clunks" at 0 and 200 ms, plus a short ping of two
  sines at 10.5 and 9.45 kHz with a 50 ms decay.

## Bubble (src 15/12)

A cosine oscillator whose frequency follows an exponentially shaped ramp
(`expcurve~ 100`, ~100 ms; a variant uses 200 ms) times a base frequency
(e.g. 600 Hz; 240-270 Hz in the bubble-stream example). The amplitude envelope
is `adenv~ 10 80` (≈ 10 ms attack, 80 ms decay), started 3 ms after the
trigger. Then ×0.1 and a 40 Hz high-pass. Streams come from a 15 ms clock,
prime-numbered steps and a 50 % probability gate.

## Modal bell — telephone bell partials (src 15/06)

Partial ratios to the fundamental, by group, with relative strengths and decay
multipliers (decay = 2000 ms × multiplier):

| group | ratios | strengths | decay × |
|---|---|---|---|
| primary | 2.002, 3, 9.6 | .008, .02, .004 | 0.9 |
| secondary | 2.49, 2.571, 11 | .02, .04, .02 | 0.25 |
| sub / fundamental | 0.501, 1, 0.7 | .002, .001, (.02) | 1.2 |
| circular modes | 3.05, 6.242, 12.49 | .005, .05, .05 | 0.14 |
| striker group | 13, 16, 24 | .02, .03, .04 | 0.07 |

Striker: noise with a 10 ms decay, `env⁴`. Two slightly detuned gongs (650 and
653 Hz) are struck alternately every 60 ms (the phone's ring); for a single
ding, use one. The casing is two short feedback delays (0.77 / 0.88 ms, gain
0.7) and band-passes at 287, 431 and 1243 Hz, Q 12. Higher partials die faster;
that is what makes it read as struck metal.

## Alarms (src 15/04)

Plain sines at 600-1012 Hz, switched roughly 2-4 times a second. (For contrast:
alarm-like beeps are a mistake in a notification chime.)

## "Transporter" sci-fi shimmer (src 15/33)

Twelve band-passes (Q 1) at 620-1200 Hz with swept centres on a buzzy source.
Noise through band-passes at 775, 1550 and 2325 Hz (Q 13), shaped by a 10 ms
rise and 5 s fall. Three modulated taps on a 120 ms delay line with 0.7
feedback, then reverb.

## R2D2-style chirps (src 15/34)

Random-stepped tones with random glides. Event periods of 100-700 ms, a random
0-0.999 step value, FM with ratio 0-32 and index 0-2.
