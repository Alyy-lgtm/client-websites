# Catalog looks, occlusion cache and quality tiers — detail, 2026-09-09

Detail behind the 2026-09-09 sections of `validation-report.md`: the numbers a
later reader needs to re-check them. Frame verdicts, cache conclusions and tier
conclusions are in the report; this file adds sizes, fingerprints, the capture
command, the before/after table and the items the report only names. The looks
build is `index-*.js` 819.47 kB (gzip 224.94), up from 805.91 kB (gzip 219.58) as
recorded for that build; the tier table below records the tier revision's own
build as 805.50 kB (gzip 219.37).

## Per-look frames

All four non-default look frames are 1280×720 PNG, `plate=1` (no app chrome),
`--settle-ms 1400`, GPU (ANGLE Metal), captured from the same build as
`captures/`, one per look with `--query "plate=1&look=<id>" --view overview`
into a scratch directory.

| Look | File | Size | sha256 |
| --- | --- | --- | --- |
| `ghibli` | `look-ghibli.png` | 266 kB | `6f6bdd1c51b3da256b5efa41950a02f421a191538a6a5a3bf3b592b289a54e0b` |
| `tilt-shift` | `look-tilt-shift.png` | 329 kB | `40986667adf589be0753bc56af2ac1ef0dab04ff3966174374841ae47fe6b6d6` |
| `night-lantern` | `look-night.png` | 279 kB | `ec30beb54e84e0d0c6109080841864aa2da3f65f1b657b48d058573136434694` |
| `overcast` | `look-overcast.png` | 236 kB | `24a745d88d4c88540acd7f3fb6f976069a3717ed2a0ab9a2e4ebf8690763ca32` |

The default `dusk-golden-hour` frame is `captures/overview.png`, 307 kB. What each
look frame shows is judged in `validation-report.md`; the table above is the
fingerprint record for those frames.

The look table, with each look's source records and its departures, is in
`village-look-table.js` and summarised in
`design-system.md#catalog-looks-2026-09-09`. Each look is copied from a record's
`defaults.values`, with every retuned number named in that table.

## Occlusion cache — measurement method

The cached quantity, the key, the geometry signature and `AO_CACHE_VERSION`
are in `validation-report.md`. The one detail the report does not carry is the
measurement method: `.local/first-frame.py`, three loads in one browser context
so `localStorage` survives, reading `performance.now()` at
`window.__sceneReady`, on M4 Max through ANGLE Metal at 1280×720.

## Quality tiers — measurements and caveats

Tier policy, the family maps and the switch distances live in
`village-tiers.js` and `village-tier-families.js`; the reasoning is in
`design-system.md#quality-brief-2026-09-09`. Both readings below are on the same
host and renderer (Apple M4 Max through ANGLE Metal, headless Chromium
1280×720); the "before" column was measured on the shipped revision-8 build
before any of that revision's edits, not carried over from the SwiftShader logs.
The host probe reported `quality_ceiling T3` (Blender 5.2.1) and
`capture_mode_expected gpu` (darwin, `--use-angle=metal`).

| Measure | Before (revision 8) | After (revision 9) |
| --- | --- | --- |
| Draw calls, overview | 2,902 | 2,330 (−19.7%) |
| Draw calls, fox | 2,060 | 1,774 (−13.9%) |
| Draw calls, mill (close view) | 1,955 | 1,955 (unchanged: T2 adds no draw call) |
| Triangles, overview | 335,679 | 340,491 (+1.4%: baked hero 12,598 vs module 10,604) |
| Triangles, mill | 213,443 | 213,443 |
| Frame time, overview | 8.3 ms median / 8.4 p90 | 8.1 ms median / 8.4 p90 |
| Page to first frame | 0.45 s (same build forced to T1) | 2.37 s (1.70 s of it the occlusion bake) |
| `index` chunk | 740.93 kB (gzip 200.10) | 805.50 kB (gzip 219.37), +8.7% |
| New assets | — | `watermill-t3.glb` + a 45.88 kB GLTFLoader chunk |
| Build output | 3.6 MB | 5.5 MB |
| Node tests | 159 | 170 |
| Distinct textured materials | 0 | 60 across the five landmarks (21 / 13 / 9 / 3 / 14) |
| Capture mode | swiftshader | gpu |

Frame time is vsync-bound at 120 Hz on this host, before and after, so this
revision makes no frame-rate claim in either direction: the draw-call and
triangle counts are the measurement, not the ms. One reading per view on one
machine.

The tier conclusions — the overview saving, the re-baked hero, the switch
inspection, T0 behaviour, the T2/T3 frame observations, T2 coverage, the bake
cost, the mill scale and the frozen T3 bake — are in
`validation-report.md`. Three items live only here:

- `captures/mill.png` (537 kB) and `captures/fox.png` (520 kB) are over the
  400 kB line the earlier revision kept; they are shipped as captured, because
  re-encoding would invalidate the digests in `capture-log.json`.
- Two modules were split to stay under 200 lines, both re-exporting everything
  they moved so no call site changed: `village-tiers.js` →
  `village-tier-surface.js` (the T2 build path: surface settings, `tierFor`,
  `buildAt`, the bake), and `village-ao-cache.js` → `village-ao-codec.js` (the
  pure half: key, byte format, geometry signature).
- The per-view quality block `capture.py` gained in this phase: `unusable_views:
  []`, every one of the ten views `usable: true`, luma means 0.43 (overview) to
  0.63 (pond), no near-black view and no near-plane wall.
