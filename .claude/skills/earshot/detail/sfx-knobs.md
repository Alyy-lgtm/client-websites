# Knobs — detail

`bank.render(id, seed=None, dur=None, apex=None, pitch=None, peak_db=-1.0, sr=48000, weight=None)`. Knobs edit the recipe's own parameters (`earshot/forge/knobs.py`); nothing is resampled or time-stretched. `meta['edits']` reports what each knob did and how close it landed. Loudness inside a family was matched in the forge (`render_final()` keeps that palette gain).

## dur

The whoosh family (whoosh_fast, whoosh_big, pro_whoosh_big, swish, swipe) scales rise, hold and fall together, so the pass keeps its shape. Recipes with a length key (risers, downlifters, sub drops, shimmers, zips, glitches, typing runs, pro_logo_sting, the UI sounds' end gate) scale that key, render, measure and correct along a secant through the renders so far (at most 2 corrections, keeping the closest). The rest (impact, toggle, typing_key, logo_sting, pluck) keep their sound as it is.

Then every dur lands exactly: a longer file is faded out to the length (raised cosine over a quarter of it, 10–150 ms; with apex as well the fade starts at least 5 ms after the apex, shortening to as little as 2 ms), a shorter one padded with silence. A riser's length is exact by construction (`length` 1.0 → a 1.000 s file that stops on its loudest 5 ms).

## apex (whoosh family only)

The pass engine's peak is analytic, `tp = rise * (|start_db| / 30) ** (1 / rise_k)`; rise is solved for the target, measured, corrected up to twice, then the closest render's peak is placed on the target by trimming the quiet approach (a head at least 20 dB under the peak, with a 3 ms fade-in) or padding silence before it, in whole 1 ms steps of the peak measure. A shift off that grid can re-read a fluttering pass's near-equal maxima, 0.2 dB and 15 ms apart on whoosh_big/swell.

With dur as well, the candidates are ranked on apex error plus the error of the tail after it, and the apex is measured again on the file after its fit to dur, so `edits['apex']` describes the delivered file.

Measured: the closed form lands within about 12 ms on the fast family, but a broad fluttering pass's 5 ms peak moves non-monotonically with rise (whoosh_big and pro_whoosh_big swell: up to 50 ms for a 10 % change), so the search alone cannot promise 5 ms; with the placement every tested target lands within 2.5 ms, also a whoosh peaking 0.03–0.1 s before its end (59 whoosh-family targets, tails 0.1–0.12 s; `edits['apex']`: `search_err_ms`, `fit`, `measured`, `err_ms`, `ok`). Combine with dur for a move: `--dur 0.8 --apex 0.32` = a 0.8 s file whose loudest moment is 0.32 s in.

## pitch

Input: `'C5'`, `'Eb6'`, `'F#4'` or `'Fs4'`, `440`, `'440hz'`. The note goes into the recipe's pitch parameter and the parameters of the same body move by the same ratio.

| category | parameter (co-scaled) | range |
|---|---|---|
| pluck | f0 | 130–2100 Hz |
| notify / pro_notify | f0 (the head fundamental) | 220–3200 / 600–3200 Hz |
| click, pro_click, toggle | pitch (the tink centre), landed on the heard partial (below) | the parameter's 1.2–9.5 kHz / 1.6–8 kHz, moved to the heard partial |
| hover_tick, pro_hover_tick | ping_f (tick_f), only members whose ping is on | 3–15 kHz |
| tap, pro_tap, pro_pop_in | body_f (knock_f, glass_f) | 70–220 Hz |
| pop / pro_pop | f0 (f_hi, f_lo, f_blip / + n_f0, n_f1) | 400–3500 / 280–1400 Hz |
| sub_drop, pro_sub_drop | f1, the landing pitch (f0 keeps the glide ratio) | 28–62 Hz |
| pro_zip | f1 (f0, fpk) | 80 Hz–12 kHz |
| riser, pro_riser, downlifter | tf0, only members whose tonal layer is on | 60–4000 / 150–2500 Hz |
| logo_sting / pro_logo_sting | root / g_root (root) | 300–2200 / 50–1800 Hz |
| impact, pro_impact | body_f1 (body_f0, sub_f) | 34–75 Hz |
| pro_whoosh_big | sub_f, only sub-led members | 25–120 Hz |
| shimmer, pro_shimmer | key: the pitch class only (the register stays) | — |
| ui_pop / mallet / knock (0.4) | f0 / f0 / f1 | 250–1200 / 150–3200 / 250–2600 Hz |
| drip / cut_hit (0.4) | f0 / sub_f1 (sub_f0), not measured | 250–1600 / 36–130 Hz |

Noise sounds are refused with the reason (whoosh_fast, whoosh_big, swish, swipe, glitch, pro_glitch, typing_key, pro_typing_key, pro_typing_run), as are targets outside the range and members whose tonal layer is off. The render is measured: `edits['pitch']['measured_hz']` / `cents_off` / `ok` (within 50 cents; pluck E5, notify G5, pro_sub_drop G1: 0 cents; a tap's body is a damped thump, within about 60 cents). A take whose note missed carries a `pitch_off` warning in its checks, so a kit re-rolls or reports it; risers and impacts are not measured (`ok` null).

### Clicks and toggles: the heard partial

Their `pitch` parameter is the centre of the tink partials and noise band, not the partial you hear (click/soft: 2454 Hz, heard 2903 Hz, +291 cents). Their note is the heard partial, measured when the bank was built (`meta.pitch_hz`, shown by `sfx list`; null for click/thock and toggle/micro, which have no clear partial and refuse a pitch), and a target is landed by measurement: the parameter moves by target / heard, the render is measured and corrected at most twice. pro_click members land within a few cents; some click and toggle members do not reach every note, and then say so (`ok` false, `pitch_off`).
