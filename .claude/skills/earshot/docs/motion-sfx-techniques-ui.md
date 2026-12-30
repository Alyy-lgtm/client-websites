# UI click, pop, notification and typing — full synthesis recipes

Full synthesis detail for sections 6-8 and 11 of `docs/motion-sfx-techniques.md`. Open this file when writing a UI click, pop-in, notification chime or typing forge recipe; the main document keeps only the summary numbers.

## 6. UI click / tap / toggle / hover

**Durations.** Taps and clicks last 30-150 ms; most interface cues are under
300 ms; notifications go up to ~500 ms (src 16). A reference table puts clicks
at 10-80 ms (src 46c, search summary). Game UI guidance: a click under ~100 ms,
a confirm 100-250 ms (src 22, search summary). Trim cues shorter than feels
natural in isolation, because they play often (src 16).

**Semantics** (shared expectations; inverting them feels wrong)

- Neutral (tap, toggle, selection): a single tone with no pitch movement
  (src 16).
- Positive (confirm, success, forward): rising pitch, a major third or perfect
  fifth up (src 16). Upward means yes or forward (src 22, search summary).
- Negative (error, cancel, back): lower, falling, slightly detuned or mildly
  dissonant (src 16). A flat, dull tone means "denied" (src 22, search
  summary).
- Toggle on vs off: on rises or sits higher, off falls or sits lower [sv,
  follows the rules above]. A physical toggle is two contacts 30-150 ms apart
  (src 15/19).
- Hover: near silence or nothing (src 22, search summary). If used: ≤ 30-50 ms,
  12-20 dB under the click, nothing above ~4 kHz [sv].
- Frequent cues are higher, brighter and quieter; rare cues are lower and
  fuller (src 16, 18). Most interactions should make no sound at all. Silence
  is the negative space that lets important sounds stand out (src 18).

**Synthesis recipes**

1. *Mechanical / plastic click* (Farnell, src 15/19): white noise → band-pass
   5 kHz, Q 12. Envelope: a 1 ms ramp up, then a 20 ms ramp down starting at
   2 ms, **squared** before it multiplies the noise. A reusable click
   abstraction takes (attack ms, decay ms, centre Hz) with Q 8. The
   push-button composite and slide switch values are in
   `docs/motion-sfx-techniques-farnell.md`.
2. *FM tick* (SuperCollider example, src 23): carrier 1-10 kHz, modulator
   100-1000 Hz, index 10-1000, attack 1-10 ms, release 1-10 ms, high-pass at
   1 kHz. A fast percussive envelope on both pitch and filter or amp gives
   bells, pops, clicks, boinks and bleeps (src 24b, forum via search summary).
3. *Tonal blip* (the "digital" UI style): a sine or triangle for a smooth,
   clean tone (src 16) at 600 Hz-2 kHz. Attack 0.5-2 ms, exponential decay
   20-60 ms; optionally a 1-3 st pitch drop over 10-20 ms for a "plip". Layer
   a short tactile texture under it (src 16): a 1-3 ms noise click high-passed
   at 3 kHz, 6-10 dB down [sv].
4. *Physical button* (earshot `click.py`): one dominant, very damped shell mode
   at 2-7 kHz (gone in 0.2-2 ms) over weaker modes. Few mid housing modes,
   gone in a few ms; a long-ringing ~1 kHz housing reads as a wood block. The
   release comes 25-35 ms later at −25 to −30 dB, or not at all.

**Processing** (src 16). High-pass ~120 Hz. Tame harsh peaks at 2-5 kHz. At
most a tiny, short room or plate. Limit and normalise so every cue sits at one
*perceived* loudness. Mono by default. Trim to the first transient; leading
silence makes the interface feel laggy.

**Palette.** Build the family from one patch and change only pitch and
envelope, with a shared reverb and character (src 16). Or make a confirm sound
you like and derive the rest by pitching, shortening and filtering it (src 22,
search summary). Earcons: start from timbre, register and rhythm; musical
timbres with several harmonics beat pure tones (src 17). Rounder, softer,
"less digital" sounds alert without stressing (Windows 11's redesign,
src 21).

**In the mix.** One click per on-screen click, on the frame the cursor presses.
Short, bright (2-6 kHz) and ~10-15 dB under the music peaks, panned toward
where it happens on screen (earshot).

**Cheap-sounding mistakes.** Too long. Too much low end, which turns to mud on
phones and laptops. Inconsistent loudness across the family. Auditioning only
on good monitors. Melodic tails or personality on cues heard hundreds of times
(src 46, search summary). Hover sounds on everything.

## 7. Pop / bubble

**Physics.** A gas pocket rings at the Minnaert frequency, f ≈ 3.26 / r (Hz, r
in metres): 0.5-3.5 kHz for millimetre bubbles. Damping gives Q ≈ 5-40. The
pitch rises as the pocket shrinks and its neck opens: +10-120 % within 3-80 ms.
A film rupture tick comes first, with breathy noise that follows the pitch and
a small low "puff" (earshot `pop.py`, src 45).

**Farnell's bubble** (src 15/12): a cosine oscillator whose frequency follows
an exponentially shaped ramp times a base frequency (e.g. 600 Hz). The full
patch values are in `docs/motion-sfx-techniques-farnell.md`.

**The motion-design "pop-in"** (an element appearing: an icon, a bubble, a chat
message) [sv]

- A tonal blip with an upward sweep: a sine from 300-500 Hz up to 800-1500 Hz
  in 15-40 ms. Attack 0.5-1 ms (not 0: a perfect step onset reads as a digital
  tick, earshot `pop.py`). Exponential decay 40-120 ms.
- A 1-2 ms band-passed noise tick (2-4 kHz) on the onset, 6-12 dB down.
- An optional second, smaller, higher ring 5-15 ms later (a daughter bubble,
  earshot `pop.py`) for a wetter, cuter pop.
- For several items popping in, step the base pitch up a scale tuned to the
  music's key (pentatonic or major).
- Edit like the kit: 0.2-0.4 s total, 40 dB down 35-145 ms after the peak,
  little below 150 Hz or above 4 kHz (earshot).

**Mistakes.** Long tails, a full-band tick and hiss, a big low puff, the same
pitch for every element.

## 8. Notification / ding / success chime

**Rules**

- Success: two quick rising notes, a major third or fifth up (src 16). A
  notification is a short 2-3 note motif, up to ~500 ms (src 16).
- Error: lower, falling, slightly detuned (src 16). Success and error must be
  distinguishable without looking (src 16).
- Hierarchy (Material Design): brand sounds first, then hero sounds (rare
  celebrations), then alerts and notifications, then primary and secondary UX
  sounds. Notifications fire more often than hero sounds, so they are shorter
  and built to survive repetition (src 20, search summary).
- Earcon guidelines (src 17): pitch no higher than 5 kHz and no lower than
  125-150 Hz. Notes no shorter than 0.0825 s, though 1-2-note earcons can use
  notes as short as 0.03 s. Up to 6 notes per second. A 0.1 s gap between
  serial earcons. Loudness 10-20 dB above the background. Register differences
  of 2-3 octaves if they must be told apart absolutely.
- Brand sound (Google "Super G"): two piano notes an octave apart, played
  slightly apart (flammed) for playfulness, done in under 1.5 s. Its key (G)
  anchors the whole palette (src 18).
- Calmer, rounder, softer alerts still notify without being overwhelming
  (src 21).

**Synthesis**

1. *FM bell / chime*: a non-integer carrier-to-modulator ratio gives
   inharmonic, metallic partials. Violet suggests trying 1.41 (src 25, search
   summary); Chowning's classic bell is about 1:1.4 [not verified from a
   fetched source]. The index envelope decays fast, so the attack is bright
   and quickly mellows, like a real bell (src 24, 25). The amplitude decays
   as a long exponential (src 24). Start values [sv]: carrier = the note
   (e.g. C6 1047 Hz, E6, G6). Ratio 1.4 (bell), 3.5 (glassy) or 1 / 2 with
   ~0.2 % detune (e-piano or soft chime). Index from 3-8 down to ~0.5 with
   τ = 30-80 ms; amplitude τ = 150-600 ms. A slightly mistuned integer ratio
   gives an electric piano (src 24).
2. *Modal bell* (Farnell's telephone bell, src 15/06): partial ratios,
   strengths and decay multipliers are tabulated in
   `docs/motion-sfx-techniques-farnell.md`. Higher partials die faster; that
   is what makes it read as struck metal.
3. *Glass / marimba "ding"* [sv]: a free bar's modes sit at 1 : 2.756 : 5.404 :
   8.933 (free-free beam), with each partial's decay falling roughly as
   f^-0.9 (earshot `pluck.py` notes the same law for tines). Add a soft 2-5 ms
   mallet (low-passed noise pulse).

**Processing.** High-pass ~120 Hz, a tiny plate or room, a little width, limit
(src 16). Tune the notes to the music's key.

**Mistakes.** Alarm-like beeps (earshot); for contrast, Farnell's alarms are
plain sines at 600-1012 Hz switched roughly 2-4 times a second (src 15/04).
Square waves. Tails over ~0.6 s on a frequent cue. Success and error too
similar. Pitches outside 125 Hz-5 kHz (src 17).

## 11. Typing

**Anatomy of a keystroke.** The press peak spans ~10 ms: a "touch" peak (finger
on key) and a "hit" peak (key on the plate) at its two ends. The release peak
comes ~100 ms later and is much weaker; laptop keyboards may lack it (src 31,
via search summary of Zhuang et al. and Asonov & Agrawal). earshot's measured
mechanical keys (`keypress.py`): a broadband bottom-out click; keycap and plate
modes near 1.25-1.6 kHz plus a cluster up to ~2.3x; a case body at 110-260 Hz;
a 58-77 Hz "thock" that peaks 20-35 ms after the hit; a release 70-125 ms later
(two small ticks, then the top-out); and an 8-10 kHz spring ping.

**Timing.** One key sound per typed character, never the same sample twice in a
row, slightly irregular timing (earshot). Human typing at 40-80 wpm is ≈ 3-7
characters per second (≈ 150-300 ms apart). On-screen "typed" prompts in
launch films often run faster (10-20 chars/s, 50-100 ms apart), so releases
overlap the next press [sv]. Jitter intervals by ±15-25 %; put a slightly
longer gap before spaces and after punctuation [sv].

**Synthesis** [sv]

- A fixed modal set per key (the same key sounds the same twice) plus
  per-press variation: force ±2 dB, timing ±10-20 ms, mode frequencies ±1-2 %.
  `keypress.py` already does this with its `key` parameter.
- The space bar and Enter are larger keys: lower cap modes (×0.6-0.8), a
  stabiliser rattle (2-4 small ticks within 5-15 ms), a louder release.
- Laptop and scissor keys (the usual UI-demo sound): softer, shorter, no
  thock, brighter (2-6 kHz), a quieter release, high-passed at 120-200 Hz.
  Mechanical "thock" is a deliberate style choice, not the default.
- Stereo: a slight pan by key position (left-hand keys left), within ±20 %.

**Mistakes.** A machine gun (identical samples or perfectly even timing). A
big low thock under a light UI demo. Characters and sounds out of sync.
