# Presets — tables and selection

## calm / crisp / minimal

| role | calm (text-led films, the default) | crisp (energetic product films) | minimal (designed, effects only) |
|---|---|---|---|
| tick / tick.crisp | fit/tick/domino / pro_tap/glass | fit/tick/domino / pro_click/tink | pro_hover_tick/soft / pro_hover_tick/ping |
| tock | tap/knuckle | tap/knuckle | pro_tap/soft |
| hit | notify/m0 (one struck C5 bell) | pro_impact/short (one gated hit) | pro_impact/air (one sub-led hit) |
| land / land.light | pro_pop_in/deep / tap/soft | pro_pop_in/deep / fit/land.light/fingertip_book | pro_pop_in/deep / fit/land.light/fingertip_book |
| pop | fit/pop/mouth_plop | pro_pop_in/round | pro_pop_in/round |
| whoosh.short / .long | fit/whoosh.short/bamboo_swish / whoosh_big/swell | whoosh_fast/tight / whoosh_big/swell | whoosh_fast/heavy / pro_whoosh_big/swell |
| drop | off | pro_sub_drop/quick | pro_sub_drop/ref |
| key / .space / .return | typing_key/thock / fit/key.space/thock_space / typing_key/deep | fit/key/medium / fit/key.space/thock_space / typing_key/clicky | pro_typing_key glass / tick / double |
| click / click.confirm | fit/click/floss_lid / pluck/kalimba_soft C6 | fit/click/floss_lid / pro_notify/ding_2045 | pro_click/soft / pro_notify/ding_1822 |
| snap | fit/snap/switch_flip | fit/snap/switch_flip | fit/snap/switch_flip |
| bell | pluck/kalimba, C pentatonic G4–E6 (10 notes) | pluck/kalimba, C pentatonic G4–E6 | pro_notify/ding_1822, F pentatonic A5–G7 (10 notes) |
| text | pluck/kalimba_soft C5 D5 E5 G5 A5 | fit/land.light/finger_phone (untuned) | fit/land.light/finger_phone (untuned) |
| riser / swell / suck | off | off | off |

Set `edits.pitch` on `hit` (calm) and `drop` (crisp, minimal) to the film's root. The bell spans two octaves of one pentatonic so a climbing progress motif finds a rung for each step; a tonal text role holds the five pentatonic degrees of one octave, so a chain of fragments can step through whichever of the chord's tones the takes hold. crisp and minimal resolve text on an untuned soft tap (a new take per fragment), which never clashes with a note.

Each role's `note` says what the sound is and what was measured.

## launch (0.4)

| role | sound | bed_db | offset_ms | min_gap_ms | width | level_db |
|---|---|---|---|---|---|---|
| tick / tick.crisp | pro_hover_tick/ping / pro_click/tink | 3 / 3 | 0 | 66 | 0.1 / 0.3 | 0 / −13 |
| tock | knock/wood | 8 | −40 | 100 | — | −1.5 |
| hit | cut_hit/punch | 7.5 | 0 | — | — | −9 |
| land / land.light | pro_pop_in/round / tap/finger | 8 / 3 | +30 / −60 | 159 / 115 | — | −5.5 / −10 |
| pop | ui_pop/soft | 8.5 | +4 | 114 | — | −8 |
| whoosh.short / .long | whoosh_fast/crisp / whoosh_big/thump (peak) | 9 / 8.5 | +37 / +3 | — | — | −5.5 / −6.5 |
| riser | riser/dark (peak) | 8 | −23 | — | — | −3.5 |
| swell | reverse_swell/dark (peak) | 9.5 | +42 | — | — | −5.5 |
| drop | cut_hit/kick | 7 | 0 | — | — | −8.5 |
| key / .space / .return | typing_key/clicky / fit/key.space/thock_space / typing_key/clicky | 6.5 / 6.5 / 7 | +8 | 87 | — | −1 / −1.5 / −0.5 |
| click / click.confirm | fit/click/floss_lid / notify/mid_tine | 6.5 / 8.5 | −11 / 0 | 85 | — | 0 / −8.5 |
| snap | shutter/dslr | 4 | +9 | 66 | — | −7 |
| bell | mallet/glock, C pentatonic G4–E6 (10 notes) | 7.5 | −20 | 110 | 0.6 | −8.5 |
| text | mallet/pluck, C4 D4 E4 G4 A4 | 4 | 0 | 110 | — | −16 |
| suck | off | | | | | |

## Selection

How the members of calm, crisp and minimal were chosen.

- **Every take passes the audit** (`earshot kit check`, all takes of all three presets); members the audit flags (ringing keys, clicking airy ticks, rising zips) are out.
- **Measured against the role.** Per role, the candidates (forge members and the fitted sounds) were read the same way: `earshot match` of the role's description (a calibrated z, and a forced choice against three synth-blip descriptions: 'a cheap synthesizer laser zap', 'a video game blip', 'an 8-bit chiptune sound'), `earshot realness` (a model's reading of "a real recording": information, not a quality score) and the model-free measures (length, centroid, attack, crest). A fitted sound replaced a forge member where it measured clearly closer: a higher match and forced-choice score at an equal or higher realness. Where the two measured about the same, the forge member stayed (calm's light touch tap/soft: z +1.88, realness 0.96, the fitted fingertip +2.07, 0.95; calm's key typing_key/thock +5.74 against the fitted keys' +4.65 to +5.14).
- **Designed where the idiom is designed**: crisp's tink, gated hit, sub drop and dings; minimal's sub-led set and its high-passed key ticks.
- **Restraint**: no pitch-rising zip or whip, no shepard riser or downlifter, no logo-sting composite, no shimmer, no glitch, no tonal pop with the 8-bit risk; the hit is one sound with one attack and no build.
- **Levels**: a role whose sound changed kept its loudness: `level_db` moved by the measured loudness difference of the two sounds at the same peak (momentary-max LUFS at −1 dBFS), rounded to 0.5 dB.

## Replacements, measured

Match z / forced choice against the synth-blip descriptions / realness; `_compare` of the fit run, the forge members at their own seed.

| role | forge member before | fitted sound now | where |
|---|---|---|---|
| tick ('a soft quiet UI tick') | tap/glass −0.08 / 0.01 / 0.45 | domino +1.02 / 0.67 / 0.83 | calm, crisp |
| click ('a soft UI button click') | tap/finger +1.37 / 0.61 / 0.89; pro_click/mouse +1.03 / 0.35 / 0.06 | floss_lid +1.70 / 0.73 / 0.97 | calm, crisp |
| pop ('a soft natural pop') | pro_pop_in/airy +1.88 / 0.98 / 0.65 | mouth_plop +2.98 / 1.00 / 0.97 | calm |
| land.light ('a soft finger tap on wood') | pro_tap/knock +0.13 / 0.00 / 0.28; pro_tap/finger +0.69 / 0.01 / 0.16 | fingertip_book +2.07 / 0.99 / 0.95 | crisp, minimal |
| whoosh.short ('a short fast whoosh swish through the air') | swipe/velvet +2.01 / 1.00 / 0.97 (tagged 'a heavy thud') | bamboo_swish +5.32 / 1.00 / 0.99 | calm |
| key ('a single mechanical keyboard key press') | typing_key/crisp +4.48 / 1.00 / 0.95 | medium +4.65 / 1.00 / 0.99 (2.2 kHz centroid against 0.6) | crisp |
| key.space ('a spacebar press') | typing_key/deep +2.14 / 0.97 / 0.84; typing_key/thock +2.59 / 0.98 / 0.96 | thock_space +3.22 / 1.00 / 0.99 | calm, crisp |
| snap ('a toggle switch click') | pro_pop_in/knock +0.61 / 0.27 / 0.08; toggle/latch +2.04 / 0.97 / 0.50 | switch_flip +2.24 / 1.00 / 0.97 | calm, crisp, minimal |
| text (a soft touch for a resolving fragment) | pro_tap/soft, pro_tap/finger (realness 0.16–0.25) | finger_phone (tagged 'a soft UI button tap', realness 0.89) | crisp, minimal |
