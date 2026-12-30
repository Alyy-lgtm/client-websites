# Fit entries — table, adding your own, and ship criteria

`earshot fit` turns a recording into a model (../docs/FIT.md); a fitted model in a bank file is a sound like any other, `fit/<role>/<name>`, with its source.

## The 15 shipped entries

| id | what | model | length (take) | CLAP to the recording | kinds |
|---|---|---|---|---|---|
| `fit/click/floss_lid` | a small plastic click | sines | 0.13 s | 0.96 | click, tick.crisp |
| `fit/tick/domino` | domino pieces knocking together | sines | 0.14 s | 0.94 | tick |
| `fit/pop/mouth_plop` | a soft mouth plop | hybrid | 0.28 s | 0.96 | pop |
| `fit/pop/lip_pop` | a short pop | modal | 0.22 s | 0.95 | pop |
| `fit/land.light/fingertip_book` | light finger steps on a book | modal | 0.38 s | 0.94 | land.light, tock |
| `fit/land.light/finger_wood` | a finger tap on a wooden counter | modal | 0.34 s | 0.93 | land.light, tock |
| `fit/land.light/finger_phone` | a finger tapping a phone | hybrid | 0.33 s | 0.93 | land.light, text |
| `fit/whoosh.short/bamboo_swish` | a short whoosh | sines | 0.48 s | 0.94 | whoosh.short |
| `fit/key/medium` | one mechanical key, press and release | hybrid | 0.43 s | 0.94 | key |
| `fit/key/thock` | one low mechanical key press | modal | 0.45 s | 0.94 | key |
| `fit/key/lubed` | one mechanical key press | modal | 0.42 s | 0.98 | key |
| `fit/key.space/thock_space` | a mechanical keyboard space bar | sines | 0.39 s | 0.95 | key.space |
| `fit/snap/switch_flip` | a switch flip | sines | 0.19 s | 0.94 | snap, click |
| `fit/bell/small_bell` | a small bell struck once | sines | 1.66 s | 0.94 | bell |
| `fit/hit/bamboo_tok` | a bamboo hit | hybrid | 0.17 s | 0.97 | hit, tock |

## How the shipped 15 were chosen

46 CC0 recordings were fitted (`earshot fit --clap`) for the film roles. A fit ships when:

- its grade is high: CLAP to the recording ≥ 0.92 and mel distance within 2.5 dB of the model's own floor (two renders of the model);
- five takes (seeds 0–4, rendered as the bank renders them, at the shipped `vary`) pass the take check: no hard artifact beyond the recording's own (`polish.PolishRef`), every audit warning also on the recording itself, CLAP ≥ 0.90 to the fit's render and within 0.06 of the fit's CLAP to the recording (compared over the recording's length: CLAP repeat-pads a short clip, so another length reads as another rhythm), excess energy within 1.5 dB of the fit's, loudness spread ≤ 2 LU. The check tries vary 0.3, then 0.15, then fresh noise only; a fit clean only with fresh noise does not ship (its takes barely differ);
- the source is CC0 1.0 and no title, author or page names a commercial sound library (a re-upload is not the recordist's to release).

15 of 46 pass, all at vary 0.3. Of the other 31, 20 grade good or fair; of the 11 high-grade ones, 7 make takes that drift from the recording (CLAP), add an artifact the recording lacks (a comb ring, a rising glide) or spread over 2 LU, 3 are clean only with fresh noise, and one is a re-upload. Two shipped sounds, the small bell and the lubed key, show the comb-ring warning on some takes, as their recordings do: in a kit, such a take is re-rolled on a new seed (or kept with its warning when no re-roll is clean).

## Add your own fit

```bash
# 1. a CC0 / public-domain recording of ONE sound, trimmed close (a short fade-out at the cut is fine)
earshot fit door.wav -o made/door_fit.py --clap --takes --report   # model made/door_fit.json + quality + floor
# 2. hear and audit takes the way the bank will render them
python -c "from earshot.forge.fit import auto; from earshot.forge import sfx; import soundfile as sf; m = auto.load('made/door_fit.json'); [print(s, sfx.check(auto.render(m, seed=s, vary=0.3, take=True, bed=False))['summary']) or sf.write(f'made/take{s}.wav', auto.render(m, seed=s, vary=0.3, take=True, bed=False), 48000) for s in range(5)]"
# 3. add it to a bank file of your own (or, in a checkout, the default earshot/forge/bank/fit.json)
python -m earshot.forge.bank add-fit made/door_fit.json --id fit/hit/door --source source.json --vary 0.3 --bank my_bank.json
#    source.json: {"id": "freesound:123", "title": "...", "author": "...", "license": "CC0 1.0", "url": "https://..."}
EARSHOT_BANK=my_bank.json earshot sfx render fit/hit/door -o door_take.wav --seed 3
```

- `--takes` scores the candidates on seeds 0–2 (a fit meant to make takes); `--clap` lets CLAP help choose (loads CLAP, about 50 s). The report's `quality` against `floor` says how close the fit is (FIT.md, "Quality metrics").
- Lower `--vary` (0.15, 0) when takes drift: listen to the takes, and run `earshot sfx check` on them. A fit with no vary knob (an air-only gesture: `auto.knobs_of(model)` has none) is refused with `--vary` above 0.
- Bank and kit takes are the sound alone: a fit of a recording whose bed was stripped (`post['bed']`, a steady pre-roll under the sound) renders without that bed (`bed=False`), as step 2 does.
- The licence must be CC0 or public domain; `--allow-license` keeps an attribution licence (credit the source), and NC or ND licences are always refused: a fit is a derivative of its recording and the bank ships in an MIT package.
- The entry keeps the model (its fit report dropped), seed, `vary`, the source, the measured note of a tonal fit (`pitch_hz`: the pitch knob tunes it through the fit's own pitch / transpose / size knob, within an octave), the kinds (`--kinds`, default the role in the id) and the usual meta and fingerprint (`bank check` re-renders it).
