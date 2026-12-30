# The 0.4 members — detail

`forge04.json` holds 51 sounds made from earshot 0.4's recipes for the soft, short, mid-register style of music-led launch films. They were tuned toward measurements of a private set of licensed reference clips (not in the repo: no audio, no clip name and no per-clip model ships; aggregate measurements of them — medians, IQRs — CLAP cosines to them, and parameters tuned toward them do). The members were tuned toward the clips' measured style and checked to stay originals (CLAP ≤ 0.96 to every clip, 0.84 at most), not copied from them. There is no listening test for the 0.4 members.

Each entry is a palette member of its recipe module (`FAMILY` / `FAMILIES` / `FAMILY_MID` / `RUNS` by name) on its seed, so `python -m earshot.forge.bank build --forge04` re-makes the file from the code (`bank.FORGE04` lists the members, their seeds and kinds).

## Extra entry keys

Besides the render block, meta and fingerprint, every entry carries:

| key | what |
|---|---|
| `profile` | the catalog's model-free measures of its render (`recipes/_tonal.measure`): dur_s, attack_ms, t20_ms / t40_ms, centroid_hz, lo150 / hi4k (energy shares under 150 Hz / over 4 kHz), tonal (share within a quarter octave of the strongest bin), glide_st, corr (L / R correlation) |
| `audit` | its takes audited in its first kind's role, seeds n .. n+5: `clean` of 6 and the warning codes seen (50 members 6 / 6, glitch/mid 5 / 6: one take rings, which a kit re-rolls) |
| `original` | `{made: 'recipe', max_ref_clap}`: the largest CLAP cosine of its render to any reference clip (116 clean clips and 28 more, three excerpt conventions: fixed 1.0 s and 2.5 s windows and the trimmed span, repeat-padded), 0.53–0.84 over the 51 |

The build refuses a member whose own take is not clean, with fewer than 5 of 6 clean takes, or whose originality is unmeasured, stale or over 0.96 (`bank.FORGE04_REF_MAX`). The recorded cosines (`bank.FORGE04_REF_CLAP`) hold for the renders they were measured on: `bank.FORGE04_REF_ON` names each one's render block (recipe, fn, params, seed), and a member whose block changed, or whose render no longer matches the shipped fingerprint, needs a fresh measurement (`--ref-clap fresh.json`, `{id: cosine}`) instead of keeping the old number.

Siblings differ: the largest CLAP cosine between two members of a new category is 0.93 (cut_hit sub and kick; the two mid dings 0.95), under the ~0.97 two renders of one sound reach.

## Members

| category | members (profile: length, centroid, attack, L/R correlation) |
|---|---|
| `ui_pop` | soft (0.14 s, 550 Hz, 22 ms, 0.98), step (0.16 s, 710 Hz, 43 ms), boop (0.14 s, 770 Hz, a rounder falling boop), blip (0.04 s, 1030 Hz, 0.07: fully wide), fall (0.16 s, 890 Hz, an eased fall with a faint second pop), wide (0.14 s, 890 Hz, 0.51) |
| `knock` | wood (0.11 s, 670 Hz: a 400 Hz block and its rattle), plastic (2.4 kHz, bounces 18 ms later), snap (3 kHz), desk (a knuckle on a desk, 81 % under 150 Hz), double (a knock-knock 55 ms apart) |
| `cut_hit` | sub (0.26 s, 210 Hz: 225 → 46 Hz with a kick), kick (0.22 s, 275 Hz), punch (0.28 s, 180 Hz, 83 % under 150 Hz), rumble (1.4 s, a wide granular tail), air (0.49 s, a wide air band, 0.18) |
| `mallet` | glock (0.35 s, 1.3 kHz, doubled an octave under, 0.85), celesta (G5, 0.31 s, 0.48: wide), marimba (G4, 0.33 s), pluck (0.29 s, 460 Hz); runs flourish (3 notes in an arc), up4 (4 notes 110 ms apart, panned note by note) |
| `drip` | drop (306 Hz rising 8 st), bubble (255 Hz rising 10 st, a daughter bubble), plink (690 Hz), bloop (420 Hz, ~5 st over 0.1–0.15 s: the drip allowance), tiny (1.15 kHz, 0.1 s) |
| `shutter` | dslr (0.19 s, 1.07 kHz), snap (a dry 2 kHz snap-zoom), mirror (a slower mirror box), film (0.25 s, 625 Hz box after 95 ms of travel), quick (release and curtain 21 ms apart, 1.6 kHz) |
| `reverse_swell` | cymbal (3.3 kHz, 0.16: wide, a plateau then a stop), ring (rings out), dark (420 Hz, near mono, a low body), short (0.33 s to the peak, 3.7 kHz), breath (1.3 kHz noise, half wide) |
| whoosh_big | thump, thump_deep, thump_airy: a low whoosh that lands with a thump ~80 ms in and rings ~0.35 s |
| riser | dark (0.8 s, 450 Hz), build (1.1 s, sub-heavy), snatch (0.63 s): noise, sub and a speeding stutter, no synth sweep |
| swish / whoosh_fast | swish bright (2.4 kHz), swish flick (4.3 kHz, stops dead, wide); whoosh_fast whip (a wide ring that falls ~45 st) |
| glitch | burst, mid, chirp: the first burst is the loudest (a glitch that hits first) |
| notify | mid_tine, mid_wood: rounded mid dings (~690 Hz, 32 ms onsets, t20 90–130 ms) |

## 0.4 knobs

`pitch` on ui_pop (f0 250–1200 Hz), mallet (f0 150–3200 Hz, runs too), knock (f1 250–2600 Hz), drip (f0 250–1600 Hz, not measured: the heard pitch is where it has risen to) and cut_hit (the sub's landing pitch, 36–130 Hz, not measured); `dur` on reverse_swell (its swell length) and the whoosh family members (shape, apex); risers and glitches through their length keys; the rest are trims. The tonal knobs (`knobs.apply(..., decay=, onset=, bright=, width=)`) reach ui_pop, knock, mallet, drip, shutter and notify.
