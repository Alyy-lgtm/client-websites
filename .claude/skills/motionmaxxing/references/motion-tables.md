# motion-tables.md: the MEAS numbers behind motion.md

Full measured tables. The main document carries the medians and the rules; this file carries the distributions, so a session can check a number without re-reading them every turn.

Evidence: **MEAS** = frame-sampled statistics over 50 moments and 4,288 distinct moves (hook 12, turn 8, proof 24, cta 6; staggered siblings counted once; three tile-mosaic moments excluded). Moment IDs (M913...) are single-film observations. Where they disagree the MEAS number is the default.

## Duration by property (frames @30)

| Property | n | p10 / p25 / **median** / p75 / p90 | Travel (p25 / median / p75) |
|---|---|---|---|
| translate x | 1121 | 3 / 6 / **12** / 24 / 38 | 19 / 61 / 194 px (1.5 / 4.8 / 15% W) |
| translate y | 1023 | 3 / 6 / **12** / 22 / 33 | 15 / 61 / 179 px (2 / 8.5 / 25% H) |
| scale | 626 | 3 / 5 / **10** / 22 / 36 | 0.11 / 0.25 / 0.55 (delta) |
| rotation | 271 | 3 / 6 / **11** / 21 / 34 | 11 / 25 / 124 deg |
| opacity | 360 | 2 / 4 / **6** / 12 / 20 | 0.73 / 0.96 / 1.0 |
| blur | 391 | 3 / 4 / **7** / 10 / 14 | 2.5 / 5 / 10 px |
| size (w/h) | 175 | 2 / 4 / **8** / 16 / 23 | 15 / 56 / 228 px |

All moves pooled: median **10 f (0.33 s)**. Histogram of k: 2 f 8%, 3 f 5%, 4-5 f 13%, 6-8 f 18%, 9-12 f 15%, 13-18 f 14%, 19-30 f 15%, 31-60 f 10%, 61+ f 2%. So 13% are 2-3 f snaps and 12% run longer than 1 s.

## Entry vs exit

| Property | Entry median k (p25/75) | Exit median k (p25/75) |
|---|---|---|
| translate x | 12 (6/23) | 14 (7/27) |
| translate y | 12 (6/22) | 13 (7/24) |
| scale | 11 (6/22) | 10 (5/24) |
| rotation | 10 (5/25) | 10 (5/20) |
| opacity | 6 (4/12) | 7 (4/12) |
| blur | 8 (5/11) | 7 (4/9) |

## By role

| Role | Translate/scale entry | Translate/scale exit | Opacity entry/exit | Blur entry/exit | Share "snap" curves | Share ease-in | Overshoot share |
|---|---|---|---|---|---|---|---|
| hook | 12-14 f | 10-12 f | 6 / 6 | 7 / 9 | 17% | 23% | 12.3% |
| turn | 12-15 f | 14-16 f | 5 / 6 | 8 / 9 | 10% | 33% | 11.3% |
| proof | 12-14 f | 12-16 f | 7 / 7 | 9 / 6 | 11% | 27% | 5.7% |
| cta | **6 f** | 9-13 f | 4 / 6 | 6 / 6 | **39%** | 30% | 4.3% |

"Snap curves" here is a broad class (snapSettle, crashIn, whip and similar fast-snap shapes). The nearest-ease share for CTA snapSettle alone is 23% (motion-eases.md) — a different, narrower measure. Do not mix the two numbers.

## Role rules

**R1.2** When the beat is a CTA/sign-off, halve the entry times (6 f), make 23% of moves snapSettle and 25% softLand, and keep overshoot out; the 6 f median is for supporting moves (stack, pills, copy), while a hero mark or button runs 18-30 f on snapSettle (close.md C1, C8) — because the close is the most staccato part of a film (CTA median move 6 f vs 10-11 f elsewhere; MEAS).
**R1.3** When the beat is a turn, give it the longest exits (14-16 f) and lean on acceleration (33% ease-in), with up to 11% of moves carrying a late overshoot — because turns are built on things being pulled away and replaced (MEAS).

## Landing vs leaving

| Direction (x/y/scale/rot/blur toward or away from neutral) | Ease-out | Linear | In-out | Ease-in |
|---|---|---|---|---|
| Landing (ends closer to 0 / 1) | **58%** | 14% | 10% | 16% |
| Leaving (ends farther) | 35% | 17% | 11% | **37%** |
| Scale leaving | 33% | 15% | 9% | **42%** (49% of labelled scale exits) |
| Blur leaving | 3% | 19% | 15% | **63%** |
| Translate exits (labelled) | 26-29% | 14% | - | 47-48% |

Where ease-in sits: exits 45%, depart 29%, mid-move 24%, entries 16%, settles 14%, moves still going on the last frame 68%. Typical travel shapes are in motion.md section 1.2.

## Opacity and hard cuts

- Opacity: 23% of opacity tweens are 2-3 f (near-cuts), 44% 4-9 f, 33% >= 10 f. Shapes: linear 32%, softInOut 27%, glide 19%, gentleIn 10%.
- Where an element simply appears or disappears: entry 57% hard 1-frame cut / 43% fade, exit 63% cut / 37% fade.
- 90% of moments use an opacity tween; 42% also use an opacity jump >= 0.5 in one frame; 96% use hard visibility switches (median 20 distinct cut-frames per moment: hook 27, turn 16, proof 22, cta 6).
- Slow colour/opacity ramps are a minority (>= 10 f is 33% of opacity moves): ground tint 0.5-0.7 s, grey -> black word 0.33-0.67 s, title alpha 0.8 s, last-phrase fade 10 f linear (M926, M941, M944, M920).

## Stagger gaps

| Interval between sibling onsets | 1 f | 2 f | 3 f | 4 f | 5 f | 6 f | 7-9 f | 10-14 f | 15-24 f |
|---|---|---|---|---|---|---|---|---|---|
| Share of all gaps | **56%** | 13% | 8% | 6% | 7% | 2% | 3% | 1% | 4% |

Per-group median interval 3 f (p25-75: 1-5 f; p10-90: 1-8.6 f). By class: translate 2.2-2.5 f, scale 3, opacity 3, blur 4.8. By role: hook 3.0, turn 1.5, proof 2.2, **cta 8.0 (widest)**. Median group size 4 (p90 15).

## Overshoot

- 8.8% of moves (k >= 4) overshoot by > 3%: translate x 9%, y 12%, scale 9%, rotation 15%, opacity/blur ~1%. 37 of 50 moments contain at least one. Median overshoot = 19% of that move's own travel (p75 38%, p90 66%).
- Shape: **88% of overshoots > 5% peak after 35% of the duration (median t = 0.65-0.70)**: a slow lean past the mark and back over 15-24 f, not a fast spring. 5% have an anticipation dip first. Early-peak crashes (peak before 35%) are ~1% of moves.
- Where: entries 147, exits 91, depart 31, settle 26.
- Absolute sizes seen in single films are small: button 1.055 (M914), bullet +4.7% (M963), badge +4% (M973), pill 0.51 -> 0.58 W (+14% width) held 3 f then back (M957), card width 0.63 -> 1.06 -> 0.82 W once (M939), phone/rim none (M922).

## Still frames

- Median share of perceptually still frames 1.1%; median longest still run 1 f; p90 3 f. Overall 8.5% of frames in the sample are still (604 of 7,091), mostly short stepped-motion stills. Still runs >= 6 f in 20% of moments, >= 12 f in 10%, >= 24 f in 2% (one end-card hold, 110 f, M946). At the "noticeable" threshold (0.5 px/f) 28% of moments park for >= 6 f; CTAs park longest (median run 12 f, 50% of CTAs >= 12 f; hook 0.6% parked frames, turn 6.8%, proof 3.0%, cta 9.0%).
- Legit long holds are all payoffs: readable list 0.8 s (M939), shape pile 0.8-1.0 s (M938), static lockup 0.67 s (M968), headline 0.67 s with solid caret (M969), living mark 3.66 s with tip sway +-1% W (M946, a measured outlier; the 1.4 s end-hold gate is in motion.md R1.12), single number 0.47 s (M945).
