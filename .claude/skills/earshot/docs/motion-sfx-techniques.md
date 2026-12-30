# Motion-design SFX: how the pros build them, as synthesis recipes

For anyone writing an earshot forge recipe (`earshot/forge/recipes/*.py`) who wants
sound effects that hold up in a motion-design launch video.

How to read the numbers:

- **(src N)**: the number or claim comes from reference N in
  `docs/motion-sfx-techniques-references.md`.
- **[sv]**: a *starting value* — synthesis practice, not something a cited
  source states. Tune by listening and measuring.
- **(earshot)**: measured by earshot itself.
- **[practice]**: practitioner guidance, not measured.

The web sources are mostly practitioner tutorials and vendor guides: they agree on structure but give few hard numbers, and the numbers vary. Where only a search summary was available, the reference says so.

## 0. What makes a motion-design sound

The forge's v1 recipes are physical models fitted to raw recordings. Launch-video
SFX are a different product. They are **designed**:

1. **Several layers, each with one job.** 2-4 layers peaking together (transient/body/sub/tail for hits; air/texture/tonal/landing for whooshes). A flat hit needs another layer, not another plugin (src 10); one layer is the amateur signature (src 1, 42).
2. **Each layer owns a band.** Two body layers sharing ~200 Hz turn to mud
   (src 10). 3-4 elements at most (src 7).
3. **Movement.** "Movement is the whole effect" (src 1): filter, pitch, level and pan move together on curves accelerating into the peak (src 7).
4. **Processed and glued.** Light saturation, transient shaping, bus
   compression, one shared space, then a limiter (src 9, 10, 41).
5. **Edited clean.** Starts on the first transient sample, no leading silence, no noise floor unless the point; tail trimmed, never chopped; pro-kit pops 0.19-0.41 s, almost nothing below 150 Hz or above 4 kHz (earshot).
6. **Exaggerated, not literal.** Pitch down = bigger/heavier, up =
   smaller/lighter (src 42); bigger whooshes lower and slower (src 3); bright
   recordings pitched down 2-3 octaves for sub-heavy material (src 9).
7. **A palette.** One patch, pitch/envelope only (src 16); earcon families
   share timbre, register and rhythm (src 17); tonal parts tuned to the music's
   key (src 10).
8. **Synced to the frame and used sparingly.** A frame or two off breaks the
   illusion (src 42); most motion needs no sound; big accents are rare (src 4,
   18; earshot).

A physical model is a good **source layer**; a motion-design recipe needs a **design stage** on top (layers, per-layer EQ/saturation, glue, space, edit), with designed library SFX as references, not raw foley.

### The universal design chain (per sound)

| step | what | start values |
|---|---|---|
| 1 | Band each layer | sub < 120 Hz, body 80-800 Hz, transient > 1-2 kHz, air > 2 kHz [sv] |
| 2 | Saturate body/transient, never the clean sub | tanh/tape, drive 3-9 dB [sv]; EQ and compress after it (src 9) |
| 3 | Shape transients | keep the crack, shorten its tail (src 10) |
| 4 | Glue the sum | bus comp 2:1-4:1, attack 10-30 ms, release 60-150 ms, 2-4 dB gain reduction [sv] (src 10) |
| 5 | Space | reverb on body/tail only, sub dry (src 10); pre-delay 10-30 ms [sv]; darken return (LP 3-6 kHz) [sv] |
| 6 | Stereo | transient and sub centred; width from reverb/decorrelated layers; 2-50 ms delays fuse, not echo (src 36); check the mono fold-down (src 4) |
| 7 | Finish | HP at 20-25 Hz (src 10); look-ahead limiter at -1 dBFS true peak; loudness-match the family (src 16) |

`earshot/forge/fx.py` provides the chain (`saturate`, `transient`, `reverb`, `limit`, `width`/`decorrelate`/`pan`, `doppler`, `sweep_filter`, `tape_stop`, `crush`, `stutter`, `glitch`, `granular`, `reverse_swell`); `polish.py` detects the cheap-sounding artifacts.

### Variation (round robin)

Repeated sounds need variants, chosen at random (src 22); typing never repeats the same sample twice (earshot). Per-render jitter: pitch ±0.3-1 st, level ±1-2 dB, timing/decay ±10 %, fresh noise seeds [sv]; timbre fixed per family.

## 1. Whoosh / swish / swipe

Layers: air body (filtered noise band that moves; pink is smoother than white), texture (cloth, paper, brush), tonal/style (optional), low weight (sine/hum), landing (only when the object visibly stops).
Durations, matched to the move: quick UI swipes 0.25-0.5 s; a general whoosh ~0.8 s; a product fly-by 1.15 s, peak at 620 ms (54 %); a heavy close pass ~1.2 s; big reveals 1 s or more (src 1, 4). Separate short/medium/long variants, not time-stretched copies (src 4). Peak at 50-70 % of the length; the
rise is accelerating, the fall an exponential decay at about twice the rise
rate [sv]. Synthesis [sv]: pink noise through 2-3 band-pass bands (ratios
e.g. 1 : 1.6 : 2.5), centre sweeping 300-600 Hz up to 1.5-5 kHz at the peak
(Q 1-3). Doppler across a pass is (c+v)/(c−v): ≈ 2 semitones at 20 m/s, ≈ 5
at 50 m/s, often exaggerated to 3-12 on the tonal layer. Peak lands on the cut or fastest frame, starting 0.2-0.6 s before (earshot). Full
recipes: `docs/motion-sfx-techniques-whoosh-riser.md`.

## 2. Riser (uplifter, build)

A noise riser (filter opens), a tonal riser (pitch rises), an optional texture
or granular layer, a rhythmic element (accelerating LFO, tremolo or roll), and
a growing reverb (src 6, 9). 3-4 elements at most; **let one motion lead** (src 7). Noise: LP/BP at 24 dB/oct, cutoff 150 Hz → 10 kHz, resonance 15-20 % (Q ≈ 1.5-3 [sv]). Tonal: saw/triangle, 5-7 unison voices detuned 10-15 cents, pitch +12 to +24 st, layers at 0 / +12 / −12 st fading in at different times. LFO
rate 1/2 note → 1/16 note, depth 10 % → 70 %. **Curves are exponential, not
linear**: most of the change lands in the last beat or two (p(x) = p0 +
(p1 − p0)·x³ [sv]). Level −20 dB → 0 dB, same curve. Shepard-Risset and THX Deep Note convergence risers: see the detail file. Length in a launch film: 1-4 s (earshot). The peak lands exactly on the downbeat or reveal frame (src 7). Full recipes: `docs/motion-sfx-techniques-whoosh-riser.md`.

## 3. Downlifter (downsweep, fall)

The mirror of a riser, on beat one of the new section or right after an impact
(src 7). Length 0.5-4 s [sv]. Noise: the filter starts fully open and closes,
low-pass from 8-12 kHz down to 200-400 Hz [sv]. Tonal: pitch falls 12-24 st
[sv]. **Decelerating curves**: fast at first, slowing at the end (τ ≈ length/3
[sv]). Level decays while the reverb gets wetter. Tape-stop variant: playback
rate glides to 0 over 0.3-1 s (`fx.tape_stop`) [sv]. Keep it 6-10 dB under the
impact it follows [sv]. Full recipes:
`docs/motion-sfx-techniques-whoosh-riser.md`.

## 4. Impact / hit (and braam)

Layers: transient (the "crack", mostly above 1 kHz), body (kick, tom, taiko, metal, gong), sub (sine 30-60 Hz, pitch drop over 200-400 ms), tail (long dark reverb on the body; sub dry), sheen/atmos (src 9, 10). Synthesis [sv]: transient
= 2-10 ms noise burst, envelope ^2-4, HP/BP above 1-2 kHz, plus a 1-3 ms
click, 0 to −6 dB against the body peak. Drum body = sine or triangle falling
100-180 Hz → 45-70 Hz (pitch τ 30-80 ms), membrane overtones ×1.59, 2.14, 2.30 (earshot `impact.py`). Sub = sine starting 12-24 st
above its end note, falling over 200-400 ms, final note tuned to the key; trailer/logo hits ring ≥800 ms, game/UI hits a few
hundred ms (src 10). Tail: 2-6 s reverb, darkened (LP 3-5 kHz), pre-delay 10-30 ms. **Braam**: a long, loud, low brass note at
C1-C2 (≈ 33-65 Hz), layers an octave apart, through a reverb (src 9). On the frame, and rare (earshot).
Full recipes: `docs/motion-sfx-techniques-impact-sub.md`.

## 5. Sub drop (and 808 boom)

A sine gliding down into the sub-bass, usually pure sine, with subtle distortion or harmonics added so it survives phones. The glide lasts a fraction of a second to a few seconds; it sits under an impact or downbeat, the surrounding elements high-passed to make room (src 12). Pitch: start 1-2 octaves above the end note, end at 30-45 Hz tuned
to the key, gliding exponentially over 0.4-3 s [sv]. Amplitude: 2-5 ms attack
ramp from a zero crossing, hold ~30 % of the length, then exponential decay;
end on a fade, never a cut [sv]. Phones reproduce little below ~300 Hz, but the ear infers the missing fundamental (src 37): add a parallel
saturated copy (tanh, drive 6-12 dB) low-passed at 200-400 Hz, or synthesise
the 2nd and 3rd harmonics at −12 to −20 dB. 808: base sine ~40-60 Hz, pitch 1-2 st high falling within 10-30 ms, ~5 ms attack, ~700 ms decay, no sustain, 400-500 ms release (src 14). Mono, always (earshot). Full recipes:
`docs/motion-sfx-techniques-impact-sub.md`.

## 6. UI click / tap / toggle / hover

Durations: taps and clicks 30-150 ms; most interface cues under 300 ms;
notifications up to ~500 ms (src 16). A reference table puts clicks at 10-80 ms (src 46c).
Semantics: neutral = one tone, no pitch movement; positive = rising pitch, a major third or perfect fifth up; negative = lower, falling, slightly detuned or dissonant; flat and dull = "denied" (src 16, 22). Hover: near silence or nothing [sv]. Frequent cues are higher, brighter and quieter (src 16, 18). Synthesis: mechanical
click = white noise → BP 5 kHz Q 12, envelope squared (Farnell, src 15/19);
FM tick = carrier 1-10 kHz, modulator 100-1000 Hz, index 10-1000, HP 1 kHz
(src 23); tonal blip = sine/triangle at 600 Hz-2 kHz, attack 0.5-2 ms, decay 20-60 ms; physical button (earshot `click.py`) = one dominant very damped shell mode at 2-7 kHz, release 25-35 ms later at −25 to −30 dB. Full recipes:
`docs/motion-sfx-techniques-ui.md`.

## 7. Pop / bubble

A gas pocket rings at the Minnaert frequency, f ≈ 3.26 / r (Hz, r in metres): 0.5-3.5 kHz for millimetre bubbles; damping Q ≈ 5-40. Pitch rises as the pocket shrinks and its neck opens: +10-120 % within 3-80 ms (earshot `pop.py`, src 45). The motion-design "pop-in" (an element appearing) [sv]: a sine sweeping 300-500 Hz up to 800-1500 Hz in 15-40 ms, attack 0.5-1 ms (not 0 — a perfect step onset reads as a digital tick), decay 40-120 ms;
a 1-2 ms band-passed noise tick (2-4 kHz) on the onset, 6-12 dB down; an
optional second, smaller, higher ring 5-15 ms later. Several items popping in step their base pitch up a scale in key. Full recipes:
`docs/motion-sfx-techniques-ui.md`.

## 8. Notification / ding / success chime

Success: two quick rising notes, a major third or fifth up; a notification is a
short 2-3 note motif, up to ~500 ms (src 16). Error: lower, falling, slightly
detuned; success and error must be distinguishable without looking (src 16).
Earcon guidelines (src 17): pitch 125-150 Hz to 5 kHz; notes ≥ 0.0825 s (1-2-note earcons 0.03 s); up to 6 notes/s; 0.1 s gaps; 10-20 dB above background. Synthesis: FM bell/chime =
non-integer carrier-to-modulator ratio (try 1.41, src 25), index envelope decaying fast,
amplitude a long exponential (src 24, 25). Start values [sv]: carrier = the note; ratio 1.4 (bell), 3.5 (glassy), 1/2 with ~0.2 % detune (e-piano); index 3-8 → ~0.5, τ = 30-80 ms; amplitude
τ = 150-600 ms. Glass/marimba "ding" [sv]: free-bar modes 1 : 2.756 : 5.404 : 8.933, decay ~f^-0.9, plus a soft 2-5 ms mallet. Modal bell partials are tabulated in the Farnell file (src 15/06). Full recipes:
`docs/motion-sfx-techniques-ui.md`.

## 9. Shimmer / sparkle

Decoration only: where something magical happens (an AI generation reveal, a "new" badge), short and low in level (src 47). Ping cloud [sv]: 15-60 short pings/s as sine or FM-bell grains, pitches from a
pentatonic or major scale in the music's key between 2 and 8 kHz, each ping
0.5-1 ms attack and 30-200 ms exponential decay, random pan, level ±6 dB;
density swells with the motion and thins at the end. Wash: noise HP'd 6-8 kHz through a slowly modulated comb/flanger, ~18 dB under the pings.
Shimmer reverb: the wet signal is pitch-shifted an octave up and fed back into
the reverb input; the send level sets the strength,
with a low-pass in the loop (src 27). Full recipes:
`docs/motion-sfx-techniques-shimmer-glitch-sting.md`.

## 10. Glitch / stutter / digital

Bitcrush (src 28): 8-12 bits mild grit, 4-6 bits heavy (sweet spot 6-10); sample-rate reduction to ~8 kHz for warmth, ~2 kHz for harsh aliasing; crush after an EQ isolating 500 Hz-2 kHz; a heavily crushed copy 20-30 % under the clean signal. Buffer repeats (src 28): slices
of 5-50 ms (start 10-30 ms), repeated 4-8 times; step the repeat rate from 1/16
toward 1/64 for an accelerating fill (src 29). Granular (src 28): grains 1-100 ms; start at 20-30 ms. Time-stretch artifacts: 400-800 % stretches, using the first 100-200 ms
(src 28). Sharp transients with clear pitch survive chopping; pads/noise smear into atmospheres (src 29). Computed sources: R2D2-style chirps; data chirps [sv]: square/pulse bursts at 1-4 kHz, 5-30 ms, a new pitch per burst; electrical buzz [sv]: mains harmonics, gated. For motion design [sv]: glitch hits are short
(100-400 ms) and lock to the visual glitch — one buffer slice per glitched
video frame (33 ms at 30 fps, 42 ms at 24 fps). `fx.glitch` / `fx.stutter` /
`fx.crush` / `fx.granular` implement the operations. Full recipes:
`docs/motion-sfx-techniques-shimmer-glitch-sting.md`.

## 11. Typing

A keystroke's press peak spans ~10 ms: a "touch" peak and a "hit" peak at its two ends; the release peak comes ~100 ms later and is much weaker, and laptop keyboards may lack it (src 31). earshot's measured mechanical keys (`keypress.py`): keycap/plate modes near 1.25-1.6 kHz (cluster to ~2.3x); a 58-77 Hz "thock" 20-35 ms after the hit; a spring ping. One key sound per typed character, never the same sample twice in a row (earshot). Human typing at 40-80 wpm is ≈ 3-7 chars/s; on-screen prompts often run faster (10-20 chars/s) [sv]. Jitter intervals by ±15-25 % [sv]. Synthesis [sv]:
a fixed modal set per key plus per-press variation (force ±2 dB, timing ±10-20 ms, modes ±1-2 %). Space and Enter: lower cap modes (×0.6-0.8), a stabiliser rattle.
Laptop/scissor keys: softer, shorter, no thock, brighter (2-6 kHz). Full recipes:
`docs/motion-sfx-techniques-ui.md`.

## 12. Logo sting / reveal

Build (riser or reverse swell, 0.5-2 s) → stop-down (0.1-0.5 s near silence) → hit (impact with sub) on the logo frame → tonal tail or "bloom" (2-4 s) resolving the music (earshot). Netflix "ta-dum" (ring knock + hammer + guitar "blossom", 20-30 versions, src 32); Google "Super G" (two flammed piano notes, octave apart, <1.5 s, src 18); THX Deep Note (voices converging to a wide chord, src 34); sonic logos usually 2-5 s, 3 s most common (src 33). Synthesis [sv]: hit = the impact recipe with
the sub shortened to 0.8-1.5 s. Tonal bloom = a chord (root, fifth, octave, optionally a major third/ninth) in the music's key, FM/modal bells plus a pad, entering 0-30 ms after the hit, 50-200 ms attack, low-pass opening ~1 kHz to 6-8 kHz; shimmer reverb on the bloom only. Timing: the hit
lands on the logo's landing frame; finish within ~0.5 s of the last frame.
Full recipes: `docs/motion-sfx-techniques-shimmer-glitch-sting.md`.

## 13. Levels and mixing in launch videos

Measured on 7 pro launch films (earshot) unless marked:

- Music leads; SFX are accents: 1.2-1.7 salient hits/s in total (music included), **no** measurable hit on every cut; designed accents go to the reveal, the logo, the key UI action and section changes.
- Master ≈ −14 LUFS integrated, true peak ≤ −1 dBTP.
- Stop-downs: 4 of 7 films drop ≥ 10 dB for 0.15-1.5 s and come back on a hit.
- UI foley ~10-15 dB below the music peaks, at 2-6 kHz, panned to its place on screen [practice]; impacts are the loudest SFX; whooshes sit under the picture (src 1).
- One element owns the sub at a time; high-pass everything else; check the mono fold-down — phones are mono.
- Sync: viewers detect sound 45 ms *early* or 125 ms *late* (ITU-R BT.1359); EBU R37 allows +40 / −60 ms (src 38). A frame is 33 ms at 30 fps: align the perceived onset or peak to the exact frame, leading by up to 1 frame if in doubt, never lagging by 2 or more [sv]. Align samples on their attack, not their file start (earshot).
- Leave room: silence before a big moment is part of the sound (src 11, 18).

## 14. The cheap-SFX checklist (all categories)

Each item is phrased so a recipe or critic can measure it:

1. **One layer**, or layers whose peaks are not aligned (src 1, 2, 10).
2. **No movement**: a static spectrum and pan on anything that moves (src 1).
3. **Linear curves** on risers and sweeps, where the pros use accelerating or
   exponential ones (src 7).
4. **Mud**: excess energy at 200-400 Hz (src 41), or two layers fighting in one
   band (src 10).
5. **Weak or blurry attack**: an over-compressed bus, or a slow onset where a
   crack belongs (src 10, 41).
6. **Too long**: UI cues > ~150 ms, notifications > ~500 ms (src 16), tails into the next event (src 4).
7. **Bad low end**: below 25 Hz (src 10); a pure-sine sub with no harmonics (src 12, 37); an untuned sub; reverb on the sub.
8. **Harshness**: unfiltered white noise (src 1), 2-5 kHz peaks on UI sounds (src 16), stacked crush and aliasing (src 29).
9. **Artifacts**: clicks at edges or splices, DC, chopped tails, leading
   silence (src 16, `polish.py`).
10. **Inconsistency**: a family at different loudnesses or timbres (src 16); pitches not in the music's key.
11. **Overuse**: the same whoosh or riser on every cut (src 4, 7), sound on
    every micro-motion (src 18), hover sounds.
12. **Wrong size or texture** (src 49b). Big = lower, slower, wider; small = higher, faster, tighter (src 42).
13. **Off sync** by a frame or more (src 42, 38).
14. **Mono-incompatible width** that vanishes on phones (src 4).
15. **Judged in solo only**: audition against music and on small speakers (src 16, 29).

## 15. What this means for earshot forge recipes

1. **Add a design stage to every motion recipe.** Physical model as source layer, plus the category's other layers (§1-12) and the universal chain (§0), built from `fx.py` — parameters: per-layer levels, saturation drive, bus glue, reverb send/pre-delay, edit length.
2. **Expose sync parameters.** Duration and peak time (whoosh, riser, downlifter, sub drop), hit frame (impact, sting), note/key (anything tonal or with a sub) — e.g. "a 0.48 s whoosh peaking at 0.30 s in D minor".
3. **Expose family parameters.** A `family` seed fixing timbre (modal set, FM ratio, filter character) across a set; per-render seeds vary only force, timing and noise.
4. **Reference sets should be designed library SFX** of the target style (motion-design packs, src 44), not raw foley — a model trained on "real vs synthetic" rewards a mic noise floor and room tone, which designed motion SFX does not have.
5. **Measurable targets from this page** (for the critic or the polish checks):
   peak position as a fraction of length (whoosh 0.5-0.7); riser change in the last 25 %; band shares (UI little below 120-150 Hz; pops little below 150 Hz/above 4 kHz; impact sub/body/transient present); clicks < 2 ms to peak; durations per category; earcon pitch 125 Hz-5 kHz; loudness spread; mono-fold loss.

## Detail Files

- `docs/motion-sfx-techniques-whoosh-riser.md` — full whoosh, riser and downlifter recipes (§1-3); open with `muse.read` when writing one of those recipes.
- `docs/motion-sfx-techniques-impact-sub.md` — full impact, braam and sub drop / 808 recipes (§4-5); open with `muse.read` when writing one of those recipes.
- `docs/motion-sfx-techniques-ui.md` — full UI click, pop, notification and typing recipes (§6-8, 11); open with `muse.read` when writing one of those recipes.
- `docs/motion-sfx-techniques-shimmer-glitch-sting.md` — full shimmer, glitch and logo-sting recipes (§9, 10, 12); open with `muse.read` when writing one of those recipes.
- `docs/motion-sfx-techniques-farnell.md` — exact Farnell patch values; open with `muse.read` when a recipe needs one of these specific sounds.
- `docs/motion-sfx-techniques-references.md` — full reference list (src 1-51) with URLs and fetch status; open with `muse.read` when a `(src N)` marker needs its source.
