# Sound for films: the bank, `earshot sfx`, `earshot kit`

earshot 0.4.0 ships a bank of 252 sounds that renders by id, aims a take at the picture, audits it without models, and renders a whole film's kit into takes with measured sync points. Everything is pure DSP (numpy / scipy): no models, no network, no recorded audio; a fitted sound is stored as its modes, partials and band envelopes, not as samples. A film pipeline renders from the bank in seconds; only searching (`earshot forge`) and fitting (`earshot fit`) happen offline.

```bash
earshot sfx list --kind whoosh                                     # the bank's contents
earshot sfx render whoosh_fast/crisp -o w.wav --dur 0.8 --apex 0.32 # a take aimed at a move
earshot sfx render pluck/kalimba -o e5.wav --pitch E5               # a tuned note
earshot sfx check w.wav                                             # the model-free audit of any sound effect
earshot kit init --preset calm -o audio/kit.json                    # a film's kit from a preset (or --preset launch)
earshot kit render audio/kit.json --out audio/kit                   # takes + kit.lock.json (cached)
earshot kit check audio/kit.json --out audio/kit                    # ids, knobs, the audit of every take
earshot kit audition audio/kit.json -o audition.wav                 # every take, role by role, at its level
```

## The bank

`earshot/forge/bank/*.json` (package data). `earshot doctor` reports the version and the counts.

| file | version | entries | what |
|---|---|---|---|
| `forge_v2.json` | `forge_v2r6` | 183 | every delivered forge v2 final (34 categories, 4–6 members each) |
| `forge04.json` | `forge04r1` | 51 | the 0.4 members: 7 new categories, new members of 6 old ones |
| `fit.json` | `fit1` | 15 | fitted from CC0 recordings (`fit/<role>/<name>`) |
| `pluck.json` | `pluck1` | 3 | tuned kalimba voices (`pluck/kalimba`, `_soft`, `_ring`) |

`bank.VERSION` is `forge_v2r6+forge04r1+fit1+pluck1`. Extra bank files load from `EARSHOT_BANK` (paths joined by the OS path separator; a missing or unreadable file is an error that names it). Ids are `<category>/<member>`; a user never needs the recipe module behind a category.

**Faithful.** An entry is the final's schema-2 render block: recipe module, render function, member, the complete parameters at full precision, seed, peak and palette gain. The build re-renders every pick and compares it with its delivered WAV; one pick off by more than one 24-bit step (1e-6) and nothing is written (183 / 183 within 1.2e-7; `bank check`: 252 / 252).

**Meta.** Each entry stores, measured on its render at −1 dBFS: `dur_s`, `onset_s` (first 1 ms-envelope point within 30 dB of the maximum), `peak_s` (loudest 5 ms, 1 ms hop), `end_s` (last 5 ms within 50 dB of the loudest), `attack_ms`, `centroid_hz`, `lufs_m_max`, `channels` and a fingerprint (50 ms RMS frames in dB re the loudest, to where the sound stays 60 dB down). A re-render on another machine is checked against it: length exact, peak within 5 ms, envelope within 0.5 dB. On the build machine every entry re-renders bit-exactly.

Full category table, build commands, seed-bank warning: `../detail/sfx-bank.md`. The 0.4 categories are ui_pop, knock, cut_hit, mallet, drip, shutter and reverse_swell.

## The 0.4 members

`forge04.json` holds 51 sounds from earshot 0.4's recipes for the soft, short, mid-register style of music-led launch films, tuned toward measurements of a private set of licensed reference clips (not in the repo: no audio, no clip name, no per-clip model ships — only aggregate measurements, CLAP cosines and parameters tuned toward them). Each entry is a palette member of its recipe module on its seed, so `python -m earshot.forge.bank build --forge04` re-makes the file from the code.

Besides the render block, meta and fingerprint, every entry carries `profile` (model-free measures: dur, attack, t20/t40, centroid, lo150/hi4k shares, tonal share, glide, L/R correlation), `audit` (takes audited in its first kind's role, seeds n..n+5: 50 members 6 / 6 clean, glitch/mid 5 / 6 — one take rings, which a kit re-rolls) and `original` (largest CLAP cosine to any reference clip, 0.53–0.84 over the 51). The build refuses a member whose own take is not clean, with fewer than 5 of 6 clean takes, or whose originality is unmeasured, stale or over 0.96. Siblings differ: the largest CLAP cosine between two members of a new category is 0.93 (cut_hit sub and kick; the two mid dings 0.95), under the ~0.97 two renders of one sound reach. Recorded cosines hold only for the renders they were measured on.

Per-member profiles, 0.4 knob ranges: `../detail/sfx-04-members.md`. In short: `pitch` on ui_pop, mallet, knock, drip and cut_hit; `dur` on reverse_swell and the whoosh family; risers and glitches through their length keys; the tonal knobs (`decay=, onset=, bright=, width=`) reach ui_pop, knock, mallet, drip, shutter and notify.

## Knobs: dur, apex, pitch, level

`bank.render(id, seed=None, dur=None, apex=None, pitch=None, peak_db=-1.0, sr=48000, weight=None)`; `earshot sfx render ID -o out.wav [--seed N] [--dur S] [--apex S] [--pitch NOTE|HZ] [--peak DB] [--weight W] [--sr R]`. Knobs edit the recipe's own parameters (`earshot/forge/knobs.py`); nothing is resampled or time-stretched. `meta['edits']` reports what each knob did and how close it landed.

- **seed**: `None` renders the delivered final (its own seed). Any other seed is a new take: noise, jitter and micro-timing change, the character stays.
- **dur** (seconds, the file length): the whoosh family scales rise, hold and fall together; recipes with a length key scale that key, render, measure and correct along a secant (at most 2 corrections, keeping the closest); the rest keep their sound as it is. Then every dur lands exactly: a longer file is faded out to the length (raised cosine over a quarter of it, 10–150 ms), a shorter one padded with silence. A riser's length is exact by construction (`length` 1.0 → a 1.000 s file).
- **apex** (seconds to the loudest 5 ms, the whoosh family only): rise is solved for the target, measured, corrected up to twice, then the peak is placed on the target by trimming the quiet approach or padding silence, in whole 1 ms steps. The closed form lands within about 12 ms on the fast family, but a fluttering pass's peak moves non-monotonically, so the search alone cannot promise 5 ms; with the placement every tested target lands within 2.5 ms (59 targets). `--dur 0.8 --apex 0.32` = a 0.8 s file whose loudest moment is 0.32 s in.
- **pitch** (`'C5'`, `'Eb6'`, `'F#4'`/`'Fs4'`, `440`, `'440hz'`): the note goes into the recipe's pitch parameter and the parameters of the same body move by the same ratio. Noise sounds are refused with the reason (whoosh_fast, whoosh_big, swish, swipe, glitch, pro_glitch, typing_key, pro_typing_key, pro_typing_run), as are out-of-range targets and members whose tonal layer is off. The render is measured (`edits['pitch']`: `measured_hz` / `cents_off` / `ok`, within 50 cents; pluck E5, notify G5, pro_sub_drop G1: 0 cents; a tap's damped body, within about 60 cents). A missed note carries a `pitch_off` warning, so a kit re-rolls or reports it; risers and impacts are not measured (`ok` null). Clicks and toggles land on the *heard* partial, not the parameter's centre (click/soft: 2454 Hz parameter, heard 2903 Hz, +291 cents); `meta.pitch_hz` holds it, and members with no clear partial refuse a pitch.
- **level**: `peak_db` sets the sample peak (−1 dBFS by default, 0 at most — over 0 is refused, it would clip); `weight` scales it by 6 dB per doubling (0.5 = 6 dB down), same limit. `sr` is 48000 or 44100 / 88200 / 96000 (the finished take resampled), as in a kit. Loudness inside a family was matched in the forge.

Full pitch table, apex form, heard-partial detail: `../detail/sfx-knobs.md`.

## The audit: `sfx check`

`earshot sfx check FILE [--category C] [--role R]`, `sfx.check(y, category=, role=)`. Measurements only; every bank render runs it (`meta['checks']`). Warnings make `ok` false; notes are information.

Codes: `clicks`, `edge`, `clipping`, `dc`, `ring`, `truncated`, `silent`, `silence`, `tail`, `rising_glide`, `stacked`, `pre_swell`, `pitch_off` — meanings and sources: `../detail/sfx-audit-detectors.md`.

**The drip allowance** (0.4): a water drop's bubble rises as the cavity closes, by design. For the drip category a climb of at most 14 st, starting within the first 60 ms and done within 250 ms (`drip.allows`), is a note; any other rising tone, and any climb in another category, stays the rising-glide warning. drip/bloop (about 5 st over 0.1–0.15 s) is the member that needs it.

Audit of the whole bank (each sound at its own seed): 236 of 252 clean, all 51 of the 0.4 members among them. The 16 flagged are the three rising zips, the two logo-sting leads, the two rising bubbles, typing_key light and laptop (ring), pro_hover_tick air and glass (clicks), hover_tick detent and pro_typing_key soft (truncated), glitch dropout and logo_sting reverse_bloom, pro_shimmer m3 (ring) — the presets use none of them. All 15 fitted sounds are clean at their own seed; on some new seeds the small bell and the lubed key show a comb ring in the tail, as their recordings do (the presets use neither).

## Kits

A kit is a film's sounds by role. Roles are the shared vocabulary of a film's cue kinds: `tick`, `tick.crisp`, `tock`, `hit`, `land`, `land.light`, `pop`, `whoosh.short`, `whoosh.long`, `suck`, `riser`, `drop`, `key`, `key.space`, `key.return`, `click`, `click.confirm`, `snap`, `swell`, `bell`, `text` (a soft sound for a text fragment resolving). Other role names are allowed; a renderer must know them.

Role keys in `audio/kit.json` (schema 1): `sound` (a bank id), `takes` (default 1, at most 32; take k renders on `seed + k - 1`), `seed` (default the sound's own, so take 1 is the delivered final), `edits` (`dur`, `apex`, `pitch`, `peak_db` default −1 at most 0, `weight`), `pitches` (one set of takes per note or Hz; each pitch once — `C#5`, `Db5`, `Cs5` and 554.37 are one pitch), `align` (`onset`, `peak`, or `end`; default per role), `max_s` (a longer take is faded out to it, 0.01 s or more), `level_db` (the role's mix level), `note` (why this sound), and `null` (the role is not sounded). `off` says why a role is off. `kit check` notes an `end`-aligned role whose sound rings on more than 30 ms past its peak.

`earshot kit render audio/kit.json --out audio/kit` writes 24-bit takes (`hit_1.wav`, `tick-crisp_2.wav`, `bell_C5.wav`, `text_Cs5_2.wav`; one canonical label per pitch, so `Db5` is `Cs5` and 523.25 Hz is `C5`) and `kit.lock.json` (versions, sr, name; per role the sound, align, level, max_s and per take file, seed, pitch, onset/peak/end/dur, peak_db, LUFS max, sha1, key and checks).

- **Deterministic.** The same kit renders the same takes. A take that fails the audit is rendered again on `seed + 1000 j` (up to 3 times) and the first clean one kept; the lock then names `seed` and `planned_seed`. On the three presets 4 of 191 takes needed it (three key takes and a pitched ding, all forge; no fitted sound); every preset take is clean.
- **Validated like a render.** `kit check` refuses what `kit render` cannot use: knob values and ranges (a whoosh-only apex, a pitch the sound cannot take, `dur` 0.01–60 s), `peak_db` / `weight` over 0 dBFS, `max_s` under 0.01 s, a non-numeric `level_db`, an unknown sample rate, and two takes that would share a file (compared case-insensitively, as on Windows and macOS).
- **Cached.** A take whose key (bank entry, seed, pitch, edits, max_s, sr, bank and earshot versions) and file hash match the existing lock is kept; changed roles re-render; files the new kit no longer names are removed (only files the old lock listed); `--force` renders everything.
- **Checked.** `earshot kit check` validates the file (ids, keys, knob names; close ids suggested) and audits every take with its role as context (a `hit` warns on stacked attacks and pre-swells). It notes restraint (riser / swell / suck sounded) and sounds the presets never use (rising zips, shepard risers, downlifters, logo-sting composites, shimmers, glitches, tonal pops).
- **Audition.** `earshot kit audition` writes every take role by role at its `level_db` (a role with `bed_db`: at that level over a nominal −24 LUFS bed), with an index `.txt`.

## Mix keys (0.4)

Optional role keys for films cut to music: `bed_db` (the role's level over the music bed, 0.5–30), `offset_ms` (sync point against the picture event, −500..500, negative = sound leads), `min_gap_ms` (smallest spacing of two cues of the role in a run, 0–2000), `width` (the L / R correlation every take is set to, 0–1), and kit-level `mix` (including `stop_down`: pull the music down 6–12 dB for 0.3–0.5 s before a hit, drop, big whoosh or swell, back on the hit). A kit without them plans, keys and locks its takes exactly as before. Helpers, gain formula, silent-bed fallback: `../detail/sfx-mix-keys.md`.

## The presets

`earshot kit init --preset calm|crisp|minimal|launch` (`earshot/forge/kits/*.json`). calm, crisp and minimal sound every role except `riser`, `swell` and `suck` (calm also keeps `drop` off): a reveal resolves on one element, and one clean hit carries the lockup with nothing layered on it; rendered with 0.3.0 and with 0.4.0, their 191 takes are byte-identical. launch (below) is the music-led film.

Calm / crisp / minimal and launch tables: `../detail/sfx-preset-measurements.md`. Set `edits.pitch` on `hit` (calm) and `drop` (crisp, minimal) to the film's root.

## The launch preset (0.4)

`earshot kit init --preset launch`: films cut to music, where effects ride 3–10 dB over the bed and read by timing and spectrum rather than level. Every number in its table is a median measured on the reference clips: `bed_db` from the effects' level over the music in the second before them, `offset_ms` from their signed offset to the nearest cut, `min_gap_ms` from the spacing inside runs, `width` from their L / R correlation. `level_db` is the same balance for a mixer without a bed (bed model on the takes at −1 dBFS, loudest role at 0 dB).

- **Restraint, the music way.** riser and swell are sounded (`kit check` notes it): about one a film, at a section change, where the music would build anyway; suck stays off (a reverse whoosh into a cut stacks a lead-in on the hit; the stop-down does that job). One gesture at a time; runs of UI sounds keep their gap with one accent at the end (`mix.runs.accent_at_end`: click.confirm, land, drop).
- **Ticks.** The reference ticks come from an effects-led mix only, so the ticks' `bed_db` is a choice: as low over the bed as the light touches (3 dB), felt in the run rather than heard over the music.
- **The stop-down** is in `mix`: depth 6–12 dB, 0.3–0.5 s before hit, drop, whoosh.long and swell, back on the hit; `duck_db` 0.
- **Checked.** All 72 takes pass the audit (three re-rolled); the bell's ten notes land within 8 cents.

## Python and MCP

```python
from earshot.forge import bank, kit, sfx, knobs
bank.VERSION; bank.list(category=None, kind=None); bank.get(id); bank.ids()
y, meta = bank.render('pro_sub_drop/ref', seed=3, pitch='G1')   # float32 (n,) or (n, 2), meta (above)
sfx.check(y, role='hit'); sfx.rising_glide(y); sfx.layers(y)
kit.init('calm', 'audio/kit.json'); lock = kit.render('audio/kit.json', 'audio/kit'); kit.check(...); kit.audition(...)
# `earshot.api` mirrors these as api.sfx_list / sfx_render / sfx_check / kit_init / kit_render / kit_check / kit_audition
```

MCP tools (`earshot mcp`): `sfx_list`, `sfx_render` (writes a WAV, returns the measured onset / peak / end and the audit) and `kit_render` (a kit.json into takes + lock). They load no models. The mix helpers are `kit.bed_level`, `kit.gain_db`, `kit.place`, `kit.space_run`, `kit.stereo_width`, `kit.loud_lufs`, `kit.over_bed` (see Mix keys).

## Fit entries (from public-domain recordings)

`earshot fit` turns a recording into a model (FIT.md); a fitted model in a bank file is a sound like any other, `fit/<role>/<name>`, with its source. The bank ships 15, fitted from CC0 recordings on Freesound (credits: CREDITS_FIT.md); full table: `../detail/sfx-fit-adding.md`.

Every entry renders through `earshot.forge.fit.render(model, seed, vary=vary, take=True)`: a new seed is a new take (modes, partials and noise jittered by `vary`, 0.3 for all 15), it rings out instead of stopping where the trimmed recording stopped, and it carries no DC offset (FIT.md, "Takes"). A take is 0.06–0.2 s longer than its recording; `max_s` in a kit trims it.

**How they were chosen.** 46 CC0 recordings were fitted (`earshot fit --clap`). A fit ships when its grade is high (CLAP to the recording ≥ 0.92, mel distance within 2.5 dB of the model's own floor), five takes (seeds 0–4, at the shipped `vary`) pass the take check, and the source is CC0 1.0 with no commercial sound library named. 15 of 46 pass, all at vary 0.3. Adding your own fit, full ship criteria, licence rules: `../detail/sfx-fit-adding.md`.

## Cost

Measured on the development laptop (AMD Ryzen 7 260, 2 threads, CPU near 100 %): bank load 1.3 s, first render 10 s (25–45 s first time after an install, numba compiling), warm renders 40 ms–1.1 s, a targeted whoosh 1.9 s, a whole preset fresh 9–41 s, everything cached 3–5 s. Render a film's sounds in one process and keep the takes. Full table: `../detail/sfx-cost.md`.

## Limits

- The bank is the forge's sound plus 15 fitted recordings, chosen and checked by measurement; it is not a library of recordings. No blind listening result for the v2 sounds is published: the README's blind test covers the v1 recipes (one listener, the author, 15 trials), and `eval/forge/blind_v2.py` builds the kit for a v2 test. Measurements (realness, match, audit) are models and heuristics, not ears: a film's own listening pass still decides.
- Bit-exact re-renders hold on the machine that built the bank; another platform (numpy, scipy, numba versions) can differ by tiny amounts, which is why entries carry fingerprints with tolerances instead of hashes. Knobs leave the searched point: a far dur or pitch changes a sound's character, and only the model-free audit checks the edit.
- The whoosh engine picks its pan direction from the seed; a mixer mirrors a take for travel direction.
- No music and no ambience: the bank is effects and tuned notes.
- The 0.4 members and the launch preset's numbers come from measurements on a private set of licensed reference clips, with no listening test; the members were tuned toward the clips' measured style and checked to stay originals (CLAP ≤ 0.96 to every clip, 0.84 at most), not copied from them.
- The bed model is a median: the reference effects sit 3–10 dB over their bed with a wide spread per category (pops 5.6–10.6 dB between quartiles), and the tick's level is a choice.
- The four stereo sines fit entries (floss_lid, thock_space, switch_flip, bamboo_swish) keep their 0.3 fits and their old, too quiet side; a 0.4 refit would change every preset using them, so they stay as they were.

## Detail Files

Open with `muse.read` as needed.

- `../detail/sfx-bank.md` — file sizes, build commands, seed-bank warning, meta, full category table.
- `../detail/sfx-04-members.md` — per-member profiles, `profile` / `audit` / `original`, originality rules, 0.4 knobs.
- `../detail/sfx-knobs.md` — full pitch table, apex closed form, click/toggle heard-partial rule.
- `../detail/sfx-audit-detectors.md` — warning-code table, glide detector, layer heuristic, drip allowance, 16 flagged sounds.
- `../detail/sfx-mix-keys.md` — mix-key table, mixer helpers, gain formula, silent-bed fallback, stop-down.
- `../detail/sfx-preset-measurements.md` — calm / crisp / minimal and launch tables, selection, measured replacements.
- `../detail/sfx-fit-adding.md` — the 15 fit entries, adding your own fit, ship criteria, licence rules.
- `../detail/sfx-cost.md` — render and kit-render timings.
