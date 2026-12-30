# Mix keys (0.4) — detail

Optional role keys for films cut to music. A kit without them plans, keys and locks its takes exactly as before (calm, crisp and minimal have none); a role that has them carries them into the lock, and its takes carry what they need.

| key | meaning | in the lock |
|---|---|---|
| `bed_db` | the role's level over the music bed: the mix's loudest 50 ms at the effect (K-weighted, LUFS scale) this many dB over the bed's level, the median 50 ms K-weighted level of the music in the second before the cue; 0.5–30 | role `bed_db`; each take `l50_lufs` (its loudest 50 ms, K-weighted, at the file's level) |
| `offset_ms` | where the take's sync point (its `align`) sits against the picture event: negative = the sound leads; −500..500 | role `offset_ms` |
| `min_gap_ms` | the smallest spacing of two cues of the role in a run; 0–2000 | role `min_gap_ms` |
| `width` | the L / R correlation every take is set to (1 = mono, 0 = decorrelated), by mid / side on the finished take: the side scaled down, or a decorrelated copy of the mid (three all-passes, above 250 Hz: the low end stays mono) added, solved to within 0.05; 0–1 | role `width`; each take `corr` (measured); `width` is part of the take's cache key |
| `mix` (kit level) | information for the mixer: `{"level": "bed", "duck_db": 0, "stop_down": {"before": [roles], "depth_db": [6, 12], "length_s": [0.3, 0.5]}, ...}` | `mix` |

A mixer turns them into placements with four placement helpers (`earshot.forge.kit`, numpy only):

```python
from earshot.forge import kit
lock = kit.render('audio/kit.json', 'audio/kit')
role = lock['roles']['pop']; take = role['takes'][k]
bed = kit.bed_level(music, t_cue)          # the music's median 50 ms K-weighted level over the second before t_cue
gain = kit.gain_db(take, role, bed)        # dB for this take on this cue (below); without bed_db: role level_db
start = kit.place(take, role, t_cue)       # file start: its align point lands offset_ms after the cue
cues = kit.space_run(cue_times, role['min_gap_ms'])   # a run's cues pushed apart to the gap, in time order
y2, info = kit.stereo_width(y, 0.6)        # any take to an L / R correlation (what `width` does at render)
```

`gain_db`: the reference over-bed levels were measured on the mix, the effect plus the bed under it, so the take alone goes to `bed + 10 log10(10 ** (bed_db / 10) - 1) - l50_lufs` (at 8.5 dB over the bed the take alone sits 7.8 dB over it; at 3 dB, level with it), never past −1 dBFS at the take's sample peak (a bed too loud for a short tick leaves the tick under its bed_db rather than clipping it). `kit.loud_lufs(y)` is the 50 ms measure on both sides, `kit.over_bed(bed_db)` the conversion. Both sides are measured as they play: a mono take or a mono (1-D) music array counts as the two identical channels a player makes of it, as a mono file does through `audio.load`. Where the music is silent or nearly so (under −60 LUFS, `kit.BED_FLOOR_LUFS`: before the music starts, a gap or a drop in the score, an end card after the track) `bed_level` returns `None` and `gain_db` falls back to the role's `level_db` (an effect set 8 dB over silence would be muted).

The stop-down (`mix.stop_down`): in the reference clips 53 % of strong hits come after a dip of 6 dB or more in the 0.5 s before them (9 % of random moments), and nothing ducks under the effects (the low band under bright effects does not dip). A mixer that follows it pulls the music down 6–12 dB for 0.3–0.5 s before a hit, a drop, a big whoosh or a swell, and brings it back on the hit.
