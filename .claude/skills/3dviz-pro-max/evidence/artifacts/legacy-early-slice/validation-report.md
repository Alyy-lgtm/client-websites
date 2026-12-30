# Latent Village validation — legacy early slice

Current state as of the 2026-09-09 revision. Only Latent Village remains in this
slice; everything earlier is history, kept in the detail files below.

## Current state

The village is built on the shipped kit blueprints in
`examples/early-slice/kits/**` (36 module files, byte-identical copies of the
skill's `templates/kits/**`). `kits/**` is a read-only mirror and was not edited.
The catalog-looks change touched no geometry and no material. Physics, colliders,
support, locomotion, water, the workshop cargo, the render loop and the post
stack were untouched by either 2026-09-09 revision.

What ran for the latest revision:

```sh
pnpm test        # 188/188 pass, 0 fail, 0 skipped (170 pre-existing, unmodified + 18 new)
pnpm build       # exit 0 - index-*.js 819.47 kB (gzip 224.94)
python3 ../../skills/3dviz-pro-max/scripts/capture.py --dir dist --gpu --all-views \
  --click "#village-door" --settle-ms 1400 --motion-check 2000 --expect-motion --out captures
#   exit 0 - 10 views, 1 click, console_errors [], page_errors [], motion.differs true,
#   capture_mode gpu, ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)
python3 ../../scripts/check-docs.py    # from the repository root
```

The capture line is 10 views + 1 click, not the 8 + 1 of the tier revision:
`layout` and `bridge` were added to the viewer contract for the showcase after
that run. Every PNG in `captures/` comes from this run, at the default
`dusk-golden-hour` look, so the committed frames match the committed code.
`--settle-ms 1400` is required, not decoration: the focus tween runs 0.9 s and
`capture.py` settles 300 ms by default, so at the default every named view is
captured mid-tween.

## Catalog looks

`?look=<id>` and `?mood=<id>` select one of five looks; unknown ids warn and
fall back to `dusk-golden-hour`. Each look is copied from a record's
`defaults.values`, with every retuned number named in
[village-look-table.js](village-look-table.js). A look owns sky, fog, environment,
lights, tone mapping, post and — for tilt-shift only — the lens. It owns no
geometry and no material. The table, with each look's source records and its
departures, is summarised in
[design-system.md](design-system.md#catalog-looks-2026-09-09).

- `dusk-golden-hour` (default): unchanged from the tier revision — same
  composition, same warm key, same horizon band. This is the regression check
  on the cache: the quantised bake is not visibly different from the cast one.
- `ghibli`: reads as hand-painted daylight, only partly as "painterly". The
  record's blue→pale sky gradient, blue-filled (never black) shadows and 3.5:1
  key-to-fill flattening all arrive. Its value grouping does not: the meadow is
  still the village's pale mint, not three painted green masses, and there are
  no cumulus card layers, because those are geometry. The light is the record's,
  the painting is not.
- `tilt-shift`: reads as a tabletop model. A sharp band across the inn, tower
  and path, soft above and below it, blur increasing monotonically both ways
  from the band, and a 22° lens flattening the island's perspective. Missing the
  record's +18% saturation / +10% contrast lift, so it reads as a *photographed*
  model rather than a *painted plastic* one.
- `night-lantern`: reads as the record's objective almost exactly — warm pools
  around each lantern head, readable surfaces inside them, tinted blue (not
  black) darkness between them, and only the lantern cores glowing (bloom
  threshold 0.9 against the 0.9-ish emissive). The first version, with the
  record's uncut `distance: 0`, was one flat yellow wash; the departure that
  fixed it is recorded in the look table.
- `overcast`: flat, soft and desaturated, with no hard cast shadow anywhere —
  the record's objective — and objects still separate from the ground, because
  the T2 occlusion bake does the grounding the missing shadows would have done.
  At the record's own fog 0.035 the island was a white veil.

Three honest limits. A look is lighting, not art direction: four of the five
records also describe geometry, materials and composition, and none of that is
applied — tilt-shift gets its lens because a lens is a camera setting, ghibli
does not get its clouds. Only `overview` is proved per look; the other nine
views were captured under the default look only. And the default look is
byte-different from the tier revision's frames even though it is the same look:
the AO is now quantised to 1/255 and the bundle changed. It is not visibly
different.

## Occlusion cache

The T2 vertex-occlusion bake is cached (`village-ao-cache.js`), so a warm load
stops paying for a bake that cannot change between two loads of the same build.
Measured on the same host and renderer (M4 Max, ANGLE Metal, 1280×720), three
loads in one browser context, `performance.now()` at `window.__sceneReady`:

| Load | Before (no cache) | After (cache) |
| --- | --- | --- |
| 1 — cold | 2,451 ms | 2,441 ms (bake 1,710 ms, then harvest + one 101 kB write) |
| 2 — warm | 2,258 ms | **535 ms** |
| 3 — warm | 2,218 ms | **475 ms** |
| occlusion, five landmarks | 1,663–1,685 ms every load | 1,710 ms once, then **5.5–5.8 ms** |

That is −79% on a warm cache, against a target of under 1,000 ms. A cold load
is unchanged within noise: the harvest and the single `localStorage` write cost
under 60 ms against a 1.7 s bake. The whole village is 103,869 bytes of cache
across 14 entries (5 landmarks, 9 props) — one byte per vertex, against a 2 MB
budget; over budget the cache would stay in memory and say so.

Only the baked shade is cached, and it is a scalar: every writer in
`kits/kit-surface-ao.js` multiplies r, g and b by the same number, so one byte
per vertex at a 1/255 step carries the whole result — below the step of the
8-bit framebuffer it is drawn into, and 4× smaller than the `Float32Array` it
came from. The key is the module id, its canonical params, the tier and the
surface settings (seed, size, ao samples/radius/dirt, family map). Before an
entry is applied, the group's geometry signature — per-geometry vertex counts
plus a strided hash of the positions — has to match the one stored with it, so
editing a kit module or the village's own assembly misses and re-bakes instead
of restoring a stale bake. `AO_CACHE_VERSION` is the manual escape hatch for a
change that leaves the geometry identical and changes the bake; the cache trusts
its own signature, so a geometry change that keeps every vertex count *and*
every 64-sample strided position hash would restore a stale bake, and bumping
the version is the answer if that is ever suspected.

## Quality tiers

The five landmarks and the eight named yard props are built through
`buildKit(create, {tier, surface})` at **T2** (procedural albedo/normal/roughness
maps plus vertex-baked occlusion). Each landmark is wrapped in a `THREE.LOD`
beside a **T0** blockout proxy, and the Willow Watermill also loads the
Blender-baked **T3** hero `kits/gltf/watermill-t3.glb`, which draws from 9.49 m
out. The instanced background stays **T1** and is not wrapped in a LOD. Tier
policy, the family maps and the switch distances live in `village-tiers.js` and
`village-tier-families.js`; the reasoning is in
[design-system.md](design-system.md#quality-brief-2026-09-09).

Measured on the same host and renderer as the cache table, before on the shipped
revision-8 build: draw calls, overview, 2,902 → **2,330** (−19.7%); draw calls,
fox, 2,060 → **1,774** (−13.9%); draw calls, mill close view, 1,955 unchanged
(T2 adds no draw call); triangles, overview, 335,679 → 340,491 (+1.4%, the baked
hero is 12,598 triangles where the module was 10,604); frame time, overview,
8.3 ms median / 8.4 p90 → 8.1 / 8.4; page to first frame, 0.45 s (same build
forced to T1) → **2.37 s**, 1.70 s of it the occlusion bake; distinct textured
materials, 0 → 60 across the five landmarks (21 / 13 / 9 / 3 / 14).

The overview saving is one object: the mill's 287-mesh assembly is replaced by
the baked hero's single mesh past 9.49 m, and a mesh costs two draw calls
(colour + shadow). Nothing else on the island can be cut the same way — the
remaining landmarks have no bake, and a blockout at the home view is 90 px tall,
so the T0 level is clamped past the 40 m orbit ceiling. Under 2,000 was not
reached: it would take either three more Blender bakes or blockouts in the
shipped frame.

Frame time is vsync-bound at 120 Hz on this host, before and after, so this
revision makes no frame-rate claim in either direction: the draw-call and
triangle counts are the measurement, not the ms. One reading per view on one
machine.

The T3 bake is frozen by construction: it carries no `animate(dt)`, its wheel
cannot turn and its occlusion is baked for one wheel orientation. That is the
whole reason for the distance split. Inspected directly with
`window.__viewer.pinLevel(n)` at the mill view, T2 and T3 differ in wall
brightness (the bake is warmer and lighter) and in roof relief (the bake is
stronger), and the T3 wheel is darker and softer than the procedural one; the
change is visible but the silhouette holds, hysteresis is 0.08, and the home
view is at 26 m, so nothing pops at the overview distance. T0 proxies draw only
under `?level=N`; at the shipped camera range they never draw. The shipped hero
bake is 1,915,772 bytes, sha256 `81a4cdc9b674…`, 12,598 triangles; an earlier
capture set against the previous 1,996,796-byte bake was discarded, not
published.

T2 coverage is uneven and is published rather than hidden.
`window.__viewer.tiers()` reports the colours that stayed flat: 42 of the
watermill's, 28 of the inn's, 18 of the observatory's. The watermill's own T2
proof log shows the same 37-colour list, because that module jitters a hue per
plank and tile while a record maps base palette colours only. Glass, foliage,
water, the fruit and the lantern flames are unmapped on purpose. The occlusion
bake costs 1.70 s at page load (Morel Cottage 0.69 s, Sunleaf Glasshouse 0.63 s —
both authored, sphere-heavy shells); at the records' own 13 samples it is
3.65 s. The mill's kit is displayed at 0.42 scale, so its T2 tiles read about
2.4× finer than the pitch the proof captured; `buildings/watermill.js` has no
size parameters, so a uniform group scale is the only fit. No visible tiling
artefact at any shipped view, but it is not the proved pitch.

At T2 (7.4 m, inside the hero's switch distance) the mill's plaster carries a
tooth, its plinth reads as coursed ashlar, the roof planks separate, and the
barrel beside the wall shows wood grain and darkened hoop shadows, while the
wheel, paddles, hub and axle still turn. The cost: T2's albedo multiplies the
base colour, so the cream plaster reads a step greyer and cooler than the flat
revision-8 wall. At T3 (26 m) the mill's roof shows individual tile courses with
relief, its timber framing reads from the home view for the first time, and there
is contact darkening under the eaves; the silhouette is identical to the module's,
because the bake is that module's own geometry. No regression was found in water,
cargo physics, creature routes, picking or the door.

## What no longer exists

The matrix, cube, Object Lab and character scenes were removed on 2026-09-08 by
maintainer decision. Twelve files went with the first three — `cube-scene.js`,
`cube-state.js`, `cube-playback.js`, `matrix-scene.js`, `matrix-model.js`,
`matrix-playback.js`, `object-lab-scene.js`, `object-lab-model.js`,
`object-lab-physics.js`, `models.test.js`, `playback.test.js` and
`object-lab-physics.test.js` — and the character scene took its models, test and
study document with it. Only Latent Village remains, and `main.js` imports
`village-scene.js` alone. Observations of the removed scenes were real when
recorded but their artifacts no longer exist, so they cannot be reproduced. Their
five passed `check-run` events were retired through correction events in
`evidence/dataset-changes/early-slice-scene-retirement/`; no existing event line
was rewritten.

## Limits that still apply

- One reading per view on one machine (Apple M4 Max, GPU capture). No mobile
  or frame-rate claim beyond the vsync-bound reading above.
- The village regression reproduces the original owl/inn overlap near 18.02 s.
  A 60-second deterministic replay checks static collider clearance and sampled
  rendered bounds, proves each actor travels more than three world units, and
  checks zero-delta pause. A 120-second authored-route replay was checked
  without mutual creature-envelope overlap. These are application correctness
  checks, not a performance benchmark or exhaustive proof for future layouts.
- Environment collisions use conservative axis-aligned bounds from scene
  geometry; creature envelopes include animated extremities and yaw. Hovering
  and ground support are authored controllers — no aerodynamic forces,
  deformable bodies or general rigid-body solver are claimed. Creature
  separation is checked for the authored routes, not handled by dynamic contact.
  Abrupt new terrace routes need a swept support transition before being
  advertised as supported.
- Species geometry is stylized procedural construction, without sculpted texture
  assets or full foot IK. Creature roots use authored locomotion and conservative
  static collision bounds, not mutually interacting rigid bodies. Mill flow is
  an authored control, not CFD. Cargo uses one solid collider and illustrative
  parameters in a reserved yard. Bridge deck/approach support is tested, but
  end-to-end bridge crossing is outside the verified route set.
- The blueprints are authored creative starting points, not historically or
  botanically certified; the scene is a fictional miniature. Decorative plants
  and light motes are non-solid. Vite's bundle-size advisory is a warning, not a
  build failure.

## Detail Files

- [validation-history-2026-09-07-08.md](validation-history-2026-09-07-08.md) — superseded 2026-09-07–08 revisions (atmosphere/instancing/picking, kits rebuild with both checklist tables and the four challengeable decisions, early slice, Latent Village catalog application, water/control/render-workload corrections, Object Lab, character removal) and the scene retirement. Open with `muse.read` when a pre-2026-09-09 number is quoted or a retired scene is mentioned.
- [validation-looks-tiers-detail.md](validation-looks-tiers-detail.md) — per-look frame sizes and sha256 fingerprints with the per-look capture command, the cache measurement method, and the full tier before/after table with the items the report only names (oversize captures, split modules, per-view quality block). Open with `muse.read` when re-checking a look, the cache, or a tier number.
