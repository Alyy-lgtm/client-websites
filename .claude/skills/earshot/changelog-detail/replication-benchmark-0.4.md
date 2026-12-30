# Replication benchmark — 0.4.0

The fit engine as re-made in 0.4.0, measured with `eval/forge/replicate.py`
(targets read from a folder you pass, or a frozen split file with
`--split-file`; results go outside the repo or under `out/`; an explicit
`PYTHONPATH` picks the engine). Tuned on the dev split only; each held-out
set opened once. Details and the regressions in
[docs/FIT.md](../docs/FIT.md#the-replication-benchmark-04).

The reference clips are a private set of licensed clips (not in the repo:
no audio, no clip name and no per-clip model ships; aggregate measurements
of them — medians, IQRs — CLAP cosines to them and parameters tuned toward
them do). Tuned on a fixed 78-clip dev split; the 38 held-out clips were
opened once, at the end of the first round, and a fresh 28-clip held-out
set, frozen before any further tuning, at the end of round C2.

The fresh held-out set is harder and more bedded than the benchmark (its
isolation bar is lower): compare engines on it, not its numbers with the
other rows. The 0.4.0 rows were measured before the release review's hybrid
side fix (a hybrid's residual now leaves its tone layer's stereo side out),
which can change hybrid candidates on stereo tonal clips; they were not
measured again.

| split | engine | CLAP (median) | mel gap dB | high / good / fair / poor | takes pass |
|---|---|---|---|---|---|
| dev (78) | 0.3 | 0.884 | 1.43 | 19 / 20 / 31 / 8 | 29 |
| dev (78) | 0.4, first round | 0.907 | 0.90 | 30 / 26 / 20 / 2 | 46 |
| dev (78) | 0.4.0 | 0.921 | 0.85 | 40 / 20 / 17 / 1 | 42 |
| held-out (38) | 0.3 | 0.878 | 1.73 | 7 / 8 / 19 / 4 | 21 |
| held-out (38) | 0.4, first round | 0.909 | 0.98 | 14 / 9 / 12 / 3 | 25 |
| held-out (38), opened | 0.4.0 | 0.903 | 1.04 | 14 / 11 / 12 / 1 | 25 |
| fresh held-out (28) | 0.3 | 0.853 | 0.87 | 2 / 6 / 14 / 6 | 8 |
| fresh held-out (28) | 0.4, first round | 0.830 | 0.75 | 4 / 3 / 14 / 7 | 12 |
| fresh held-out (28) | 0.4.0 | 0.851 | 0.58 | 5 / 6 / 13 / 4 | 7 |

On the fresh held-out set 0.4.0 is level with 0.3 on the median CLAP
(0.851 against 0.853) and ahead on the mean (0.860 against 0.844), the mel
gap, the grades (grade up on 7 clips, down on 2) and the take CLAP (0.863
against 0.809); fewer takes pass the take check (7 against 8), and the
onset error grew (1.00 octave against 0.53).

## Known gaps from 0.4.0 (not fixed in 1.0.0)

- The four stereo sines fit entries (`fit/click/floss_lid`,
  `fit/key.space/thock_space`, `fit/snap/switch_flip`,
  `fit/whoosh.short/bamboo_swish`) keep their 0.3 fits with the old, too
  quiet side: calm uses all four, crisp three (not bamboo_swish), minimal
  switch_flip and launch floss_lid and thock_space, and a refit would change
  those presets' takes (calm, crisp and minimal stay byte-identical to
  0.3.0).
- The bed check has no CLAP guard: on the fresh held-out set it dropped a
  knock's bed although the plain fit had 0.087 less CLAP, and a plain fit of
  a bedded clip keeps the bed in its sound (four of the six new take
  failures there).
- Onsets: the onset error grew against 0.3 on the fresh held-out set (14 of
  28 clips off by more than an octave).
- Take clicks left: a loud grain inside an air-only key's attack and one
  modal-layer click in a hybrid take; a comb ring in the ring-out tails of
  short modal clips (7-8 dev clips).
- Multi-pulse counts on long gesture wins (7 of the 28 dev clips with 3 or
  more pulses miss by more than 2) and clips of 0.5 s or longer (3 of 13
  high on dev).
- Takes passing fell this round (dev 46 -> 42, fresh held-out 12 -> 7)
  although the take CLAP rose.
- Both held-out sets are now opened; a next round needs a new one.
- No listening test of the 0.4 sounds: they were chosen and checked by
  measurement (profiles, audits, CLAP).
