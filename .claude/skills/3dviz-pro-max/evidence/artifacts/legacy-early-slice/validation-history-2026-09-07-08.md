# Validation history, 2026-09-07 to 2026-09-08 — legacy early slice

Superseded revisions and retired scenes behind `validation-report.md`. Nothing here
is current evidence: the numbers were replaced by the 2026-09-09 revision, and the
matrix, cube, Object Lab and character scenes no longer exist. Keep this file for
provenance and for challenging the decisions recorded in it.

## Revision sequence

| Date | Revision | Tests | `index` chunk | Capture |
| --- | --- | --- | --- | --- |
| 2026-09-07 | Early slice (matrix, cube, village, Object Lab) | 9 model tests | ~522 kB (133 kB gzip) | parent browser, 1280×720 |
| 2026-09-07 | Latent Village catalog application | 32/32 | — | SwiftShader, 1440×1000 |
| 2026-09-07 | Water surface correction | 33/33 | — | Chrome headless, 1440×1000 |
| 2026-09-07 | Control and render workload correction | 41/41 | — | no browser render, at the user's request |
| 2026-09-08 | Atmosphere, instancing and picking | 33 (27 + 6 new) | 686.70 kB (gzip 180.85) | 7 views + 1 click, SwiftShader |
| 2026-09-08 | Rebuilt on kits | 152 (146 + 6 new) | 740.88 kB (gzip 200.09) | 8 views + 1 click, SwiftShader |
| 2026-09-09 | Mixed quality tiers | 170 (159 + 11 new) | 805.50 kB (gzip 219.37) | 8 views + 1 click, GPU |
| 2026-09-09 | Catalog looks + occlusion cache | 188 (170 + 18 new) | 819.47 kB (gzip 224.94) | 10 views + 1 click, GPU |

The 2026-09-09 rows are the current state; they live in `validation-report.md`.
Everything below is the 2026-09-07–08 record.

## Scene retirement — 2026-09-08

The matrix, cube and Object Lab scenes were removed by maintainer decision; the
twelve files that went with them are listed in `validation-report.md`. The
rejected character scene, its models, test and study document were removed the
same day. Only Latent Village remains, and `main.js` imports
`village-scene.js` alone.

Observations of the retired scenes were real when recorded but their artifacts no
longer exist, so they cannot be reproduced. Their five passed `check-run` events
were retired through correction events in
`evidence/dataset-changes/early-slice-scene-retirement/`; no existing event line
was rewritten.

State at removal, observed on 2026-09-08: `pnpm test` ran 27 Node tests, 27
pass, 0 fail, and `pnpm build` passes. Before the removal, 17 Node tests passed,
including recorded-history solve, cancellation/reset, speed-change continuity,
matrix playback and collision-aware village motion. A parent Chrome observation
had an 18-move Random scramble complete, Solve animate the recorded inverse and
return to visibly solved faces and the Solved status; the village overview
rendered distinct buildings, a transparent framed glasshouse, small articulated
creatures, pond and bridge, with individual object framing subject to the
selected camera view. Earlier parent observations established matrix Play
progression, stopping at 1, and exact singular selection at 0.50; the next step
then landed on the next quarter milestone, a camera adjustment framed the full
family, and final narrow-layout verification was still pending.

A separate pass the same day recorded the character removal itself: production
build passes and includes no character-scene chunk, remaining tests pass 48/48
sequentially, public documentation links and JSON examples pass, and
visible-browser inspection confirmed exactly four scene buttons and a loaded
Object Lab. That was the state before the matrix, cube and Object Lab scenes
were removed, so it does not describe the slice after removal.

## Atmosphere, instancing and picking — 2026-09-08

Production build passed: `index-*.js` 686.70 kB (gzip 180.85 kB), CSS 5.03 kB,
physics chunk `village-workshop-physics-*.js` 2,854.92 kB unchanged; Vite's
>500 kB advisory still prints. Captures ran 7 views + 1 click at 1280×720,
`console_errors: []`, `page_errors: []`, `ready_timeout: false`, Playwright
1.62.0.

Viewer contract at that date: `views === ["overview","mill","pond","door","cargo",
"fox"]`; `setView("nope") === false`; `window.__sceneReady === true`. (`layout`
and `bridge` were added to the contract in the 2026-09-09 showcase run.)

- Tone mapping is applied once: `window.__renderStats().toneMapping` is `0`
  (`NoToneMapping`) on the renderer, so the only tone map is the
  `ToneMappingEffect` at the end of the `EffectPass`. Two builds of the same
  frame, stack on versus `post = null`: mid-scene patch luma centre 166.99 /
  161.62 (+3.3%), island mid-left 167.29 / 164.09 (+2.0%), lower meadow 165.68 /
  162.63 (+1.9%), all inside the ±5% budget.
- Bloom has one source: a disable-emissive rebuild (motes, lantern bulbs and
  window panes at `emissiveIntensity 0`) left no diffuse surface glowing; the
  lantern bulb core luma fell 206.0 → 170.8 and its 14–26 px halo 179.0 → 169.4.
- Canvas picking: hovering the observatory sets `cursor: pointer` and draws the
  ground ring; clicking selects it (`aria-pressed` flips on landmark 1, the
  description swaps); a 60 px drag selects nothing; a click on empty sky selects
  nothing and clears the cursor.
- Draw calls (`renderer.info.autoReset = false`, covering shadow, colour and post
  passes of one composited frame): overview 1800 calls / 289,271 triangles; mill
  1060 / 172,207; fox 1255 / 209,653; 17 shader programs.
- Scene composition then: 907 individual meshes + 5 `InstancedMesh` covering 410
  decorative instances (was 1,317 individual meshes); 169 distinct materials, 145
  from the shared cache (was one material per mesh).
- Background gradient: deep `#1f2f45` at the top through a `#b58c66` band at the
  horizon. On `captures/overview.png`: zenith band mean luma 41.3, horizon band
  156.8, buildings 145.8 with a maximum of 240.3, observatory 150.5. The
  brightest pixels sit on lit village surfaces, not on the sky.
- Three depth layers: near shore 143.9, buildings 145.8, far island rim 117.3.
  Lowering fog density 0.02 → 0.014 moved the far rim and horizon read and left
  the near field alone. A fog on/off A/B was not captured.
- `captures/mill.png` frames the waterwheel, hub, bearings and sluice at 4.7 m.
  Clicking the mill from the sidebar or from the canvas focuses it; the recorded
  probe used the observatory because it is unambiguous at overview distance.
  In `captures/fox.png` the moon deer walks the same lane as the fox and overlaps
  it in that frame; both creatures cast contact shadows. The scene badge and drag
  hint fade out while a focus tween or follow is running
  (`body[data-focus="true"]`) and fade back when the tween lands.
- Kept captures then: `overview.png` 248 kB, `mill.png` 328 kB, `fox.png`
  316 kB, `capture-log.json` 2 kB. The other five frames (`default`, `pond`,
  `door`, `cargo`, `click-0-village-door`) were inspected and left in the ignored
  `.local/` directory, not committed.
- Checklist `visual-anti-slop.md` on `overview.png` and `mill.png`, all 14 items:
  1 no single PointLight as key — pass, key is a DirectionalLight, there are no
  PointLights; 2 no untinted white ambient — pass, hemisphere `#d6ebff` /
  `#52615a`; 3 every light has a job — pass, key casts the shadows, hemisphere
  fills the north faces, fill separates the shaded side, the environment carries
  bounce; 4 hero at the highest contrast — pass with a caveat, the brightest
  pixels (240) are on lit village surfaces, but the horizon band's *mean* (157)
  is still 4% above the observatory's (151), deliberate: a dusk band dark
  enough to lose would stop reading as dusk; 5 background never flat — pass, 1×256 gradient
  plus fog; 6 fog with three depth layers — pass, 144 / 146 / 117 near / mid /
  far; 7 a scale cue in frame — pass, the inn door leaf is a stated 1.03 m in
  the scene's own units and the yard crate a stated 0.44 m collider box, the
  island itself a stated ±7.7 m miniature; 8 at most three hue families plus an
  accent — pass, cool blue-green, warm ochre-timber, foliage green, plus
  turquoise water; 9 non-focal saturation ≤ 45% — **opt-out**, the pond and
  stream are `#167c88` (~70% S), water is the accent this island is built around
  and is focal in two of the six views, while every other non-focal surface is
  under the cap; 10 bloom threshold ≥ 1.0 with emissives above it — pass,
  threshold 1.0, only motes and lantern bulbs above it, verified by the
  disable-emissive rebuild; 11 camera not dead-centre at eye level — pass, home
  view (15, 12, 17) m onto (0, 1, 0), a three-quarter down-angle; 12 FOV 35–50° —
  pass, 39°; 13 three distinct roughness values — pass, 0.16, 0.25, 0.4, 0.58,
  0.65, 0.82, 0.95; 14 no uniform grid, no identical clones — pass, every
  scatter carries per-instance rotation, scale and ±4% hue jitter.
- Checklist `inspection-per-frame.md` on all eight frames, all 12 items: 1
  console clean — pass; 2 horizon or sky present — pass in overview / mill /
  door / fox, **not applicable** in pond and cargo, which are authored top-down
  inspection views with no sky in frame; 3 three depth layers — pass in the
  overview, the close views are deliberately two-layer; 4 hero highest contrast
  — pass, see item 4 above; 5 labels readable at 1280×720 — pass, the sidebar
  readouts and button labels were read at 100%; 6 no z-fighting — pass, no
  flicker on the coplanar path/ribbon or the stream's polygon-offset surface; 7
  hero not clipped by the near plane — pass, `OrbitControls.minDistance` 4 m
  clamps the focus tweens, near plane 0.1 m; 8 nothing floats — pass, every
  creature, building and scatter instance has a contact shadow; 9 controls
  change visible state — pass, the `#village-door` click frame shows the leaf
  swung open and the label flipped to "Close inn door"; 10 reset restores the
  home view — pass, `setView("overview")` returns to the framing of
  `overview.png`; 11 reduced motion respected — pass,
  `prefers-reduced-motion` starts the village paused, not re-captured in this
  pass; 12 frame time noted — **not measured**, software rendering makes any
  number here meaningless.
- Limits of that pass: software renderer only, no GPU, mobile or frame-rate
  claim; draw-call numbers are a single reading per view on one machine; the
  before/after comparison of the whole skill was not part of the pass; no new
  check of physics, water or support behaviour, because those tests were re-run
  unchanged and the atmosphere work does not touch their inputs.

## Rebuilt on kits — 2026-09-08

Before/after, revision 7 → revision 8: tests 146 → 152; `index` chunk 686.49 kB
(gzip 180.83) → 740.88 kB (gzip 200.09), +7.9%; physics chunk 2,854.92 kB
unchanged; draw calls overview 1800 → 2902 (+61%), fox 1255 → 2029 (+62%),
mill 1060 → 2075, not like-for-like because the view was re-aimed at the wheel;
triangles, overview frame, not recorded for revision 7 → 335,679; scene objects
907 meshes + 5 InstancedMesh / 410 instances → 1368 meshes + 94 InstancedMesh /
1859 instances; distinct materials 169 → 314; world colliders 210 → 164;
`groundHeight`/`supportAt` 0/200 sample differences
(`node .local/support-parity.mjs`).

The draw-call rise is the price of blueprint detail, published rather than
trimmed: a kit tree is 8–13 meshes where the authored cone tree was 4, and
`props/lantern-post` alone is 29. That cost is why six of the seven pole lanterns
stayed authored and only the bridge-head one is a blueprint, and why the shore
ring and the reed banks use the blueprints' `instancing` handles instead of
their groups.

What the frames showed then, at 1280×720: in `mill.png` the mill close-up carries
a readable detail ladder — silhouette of gable, tiled roof and wheel with its
launder breaking the -X end; medium detail of wheel rims and spokes, paddles,
timber posts and braces, four recessed windows with sills, the launder trestle;
fine detail of iron rim straps, hub bolts, lapped tile courses with one slipped
tile, sill drip lines and a coopered barrel with four hoops. Before the rebuild
the same view showed the mill as one of five buildings across the island at
roughly 300 px wide. In `overview.png` the island still reads as one composition
with the same landmark places, heights and silhouette roles; the tower gained
crenellations, string courses and a banner, the mill gained a storey, the
glasshouse gained a striped market counter in front of its panes. In `fox.png`
the follow camera holds the three-tail fox while the moon deer walks behind it on
the `quadruped-walker` rig, split hooves, muzzle, ears and horns all separable at
that distance, with the kit well, two barrels, the fence run and reed clumps in
frame.

No regression was found in water (`.local/captures-after-full/pond.png` shows
pond and stream at the same level with the same marks and ripples), in the cargo
yard (`cargo.png` shows the crate in its reserved yard) or in creature routing:
all four creatures roam, and the 60-second replay in
`village-physics.test.js` passes unmodified.

What was not observed in that pass: no GPU, mobile or frame-rate check — every
number is one SwiftShader reading; no before/after triangle comparison for the
overview view, because revision 7 recorded draw calls but not triangles; the pond,
door and cargo frames were read once each from `.local/`, and only the three
shipped frames were worked over the checklists; nothing certifies that the
blueprints are historically or botanically accurate — they are authored creative
starting points, and the scene is a fictional miniature.

### Checklist results for the kits rebuild

`templates/checklists/visual-anti-slop.md` (16 items) and
`inspection-per-frame.md` (13 items), worked over
`captures/{overview,mill,fox}.png` plus the click frame in `.local/`. Lighting,
sky, fog, post and camera were not touched by this pass, so the four toggle items
are carried from revision 7 and marked as carried rather than re-run — a carried
pass is not a fresh observation.

Visual anti-slop: 1 no single PointLight key — carried from rev 7; 2 no untinted
white ambient — carried; 3 every light has a job — carried; 4 one hero at
highest contrast — pass, in `mill.png` the lit mill wall and wheel are the
brightest area; 5 background never flat — pass, gradient sky, sampled top vs
bottom differ (rev 7 measurement, sky unchanged); 6 fog with three depth layers
— carried, the three layers are visible in `overview.png` (near rocks, village,
far treeline); 7 scale cue in frame — pass, the inn's 1.15 m door leaf (rev 7
recorded 1.03 m; the two figures differ as recorded), the well
and the barrels are in `fox.png` and the click frame; 8 at most three hue
families + accent — pass, cool blue-green, warm ochre-timber, foliage green,
turquoise water accent, with the market canopy's red inside the ochre family at
reduced value; 9 non-focal saturation capped — not re-measured, the item's own
ill-posedness (no lightness floor) is unchanged; 10 bloom threshold ≥ 1.0,
emissives above it — carried, the kit lantern-post adds emissive glazing at
intensity 1.7, above the threshold, a practical not a diffuse surface; 11 camera
not dead-centre at eye level — pass, every named view is a three-quarter with a
raised eye; 12 FOV in band — carried; 13 three distinct roughness values — pass,
0.16 glass, 0.25 brass, 0.35–0.4 iron, 0.65 default, 0.78–0.94 timber and stone;
14 no uniform grid, no identical clones — pass, the twelve trees are twelve
seeds, the shore ring and reed banks carry per-instance rotation, scale and hue
jitter, and the fence posts lean per instance; 15 nothing frozen — pass,
`--motion-check 2000 --expect-motion` exit 0, `differs: true`; 16 detail ladder
on the hero — pass, counts in
`design-system.md#detail-ladder-self-check`, the mill close-up carries 3 / 5 / 5.

Inspection per frame: 1 console clean — pass; 2 horizon or sky present — pass;
3 three depth layers — pass in `overview.png`; 4 hero highest contrast — pass in
`mill.png`; 5 labels readable at 1280×720 — pass, sidebar readouts read at 100%;
6 no z-fighting — **not checked**, needs orbiting, and no orbit pass was run this
revision; 7 hero not clipped by the near plane — **not checked** at
`minDistance`; 8 nothing floats — pass with a caveat, the island itself is a
deliberate floating diorama and the shore boulders sit against its skirt, as
before; 9 scene is alive — pass, motion check, and all four creatures roam in
the 60 s replay test; 10 controls change visible state — pass, the door click
frame shows the leaf swung out of a real opening and the button label flipped to
"Close inn door"; 11 reset restores the home view — not re-run; 12 reduced motion
respected — not re-run, the code path is unchanged; 13 frame time noted — not
measured, SwiftShader only.

### Decisions a reader should be able to challenge

- **The moon deer's rig is 1.7× the blueprint's default scale.** At the
  blueprint's own proportions the locked-stride envelope (1.0 m radius) could
  not route out of the pond meadow, and the creature stood still for the whole
  replay. At 1.7× the deer is the same 1.2 m tall it was before and roams 6.5 m
  in 30 s. The alternative was to revert the deer, per decision D-11.
- **The fox, dragon and owl keep their authored meshes.**
  `quadruped-walker` always builds horns, hooves and a single tail; a
  three-tailed spirit fox built from it would be a different animal. No blueprint
  covers a winged dragon or an owl.
- **`planVillage()` is unused.** A seeded plan sites its own plots, which would
  move every landmark that `village-picking.test.js`, the focus presets and the
  capture views name. Only the layout module's `nearestPathPoint` is used, to
  keep the flower drifts off the lanes.
- **Two crates, a well, a clothesline and a fence run were moved** from their
  first placements because they closed navigation gaps the fox and the dragon
  need. That is a real constraint of adding props to a scene whose routes are
  already tight, and it is why the props now sit inside the building solids they
  belong to.

## Early slice and Latent Village — 2026-09-07

The first slice had matrix, cube, village and Object Lab scenes. Its model tests
(9 tests) covered six cube faces followed by their inverse and four repetitions, a
mixed sequence with its exact reverse, integer/bijective piece positions, a known
R corner destination, and signed triple-product volume for t = 0, 0.25, 0.5, 0.75,
1 (tolerance 1e-12). They did not claim all browser integration, arbitrary
imported-state legality or solver correctness. Production compilation passed with
13 modules transformed; package installation passed with `pnpm install` and an
independent pnpm-lock.yaml. Pause passed: the button changes to Resume motion,
and a paused cube turn was used for the reset check. Orbit/zoom and narrow layout
were not checked and require further browser observation. The matrix slider and
singular midpoint passed in the model and in the parent browser check. Cube undo
and reset of a paused in-progress turn were observed: reset cancels the pending
action and rebuilds the exact solved pose. The build emitted the standard
bundle warning: one minified chunk of approximately 522 kB (133 kB gzip). The
implementation session ran at `http://127.0.0.1:4174/` because 4173 was occupied;
hash routes were `#village`, `#matrix` and `#cube`.

Parent browser observations at 1280×720: matrix t = 0.50 giving a plane and
determinant 0; t = 1 giving determinant −1.5 and reversed orientation; cube R
turning, overlapping turn buttons disabled, and Undo returning solved; oversized
village bodies hiding their features, corrected by a scale overwrite in
`village-scene.js` and a rebuild, after which small creature forms and the hearth
were visible; matrix Reset to identity returning the slider to 0, matrix to
identity and determinant/volume to 1; with global pause active, an R turn entering
Turning R with move buttons disabled, and Reset cube returning Solved and
re-enabling move buttons. Mobile was not tested. The sidebar has
`overflow:auto` and remains scrollable when controls exceed the available
height. The determinant claim is
source-grounded in MIT 18.06 Lecture 20 (transcript, PDF pages 8–9, on absolute
volume, handedness and rows/columns equivalence) and WCA 12a1.

The Latent Village catalog application was observed in desktop Chrome headless
with SwiftShader at 1440×1000, plus a 390×844 viewport showing a readable stacked
layout and no horizontal document overflow. Machine-readable checks and code
fingerprints are in `village-validation.json`; the catalog walkthrough in
`../../evals/skill-behavior/village-application/README.md` is the preceding
analysis, not runtime evidence. The mill exposes a detailed hub, fasteners, axle
supports and sluice; at zero flow the output was 0.00 rad/s and the sluice closed.
Opening the door revealed the recess through an actual split facade, the leaf
remaining on its hinge. Cargo was observed falling (3.43 m/s, 0.39 m above deck),
then settled at 0.00 m/s near the deck; nudge changed its motion, pause retained
the same readout, and reset restored 60% flow, 1.0 m release height, a closed door
and resting cargo. Numerical underside clearance accounts for box rotation, and
the rest predicate includes angular speed. The initial cargo/door camera frames
were occluded; dedicated directions resolved those inspections. Plant scatter was
excluded from the delivery yard after flowers were seen intersecting its deck.
Creature inspection follows the selected resident; the fox stayed in frame after
moving along its path, and manual orbit cancels following. All four scene
switches loaded with the error panel hidden and no captured JavaScript exception;
the other scenes' full interaction matrices were not re-observed in this pass.

Limits that still describe the village — stylized procedural species geometry,
authored locomotion, mill flow as an authored control, one solid cargo collider,
bridge crossing outside the verified route set, and the replay and collision
limits — are in `validation-report.md` under "Limits that still apply".
Screenshots and the browser harness are
local ignored files under `.local/latent-village/`; they are not published demo
assets.

## Water, control and render workload — 2026-09-07

The preceding village pass missed water readability: testing flow phase and a
wheel stop did not establish a readable, continuous lake. The old stream used a
flattened tube with glossy partly metallic material, and moving marks sat above
its surface; its lit tube profile read as pale solid mass. Pond coverage existed
in geometry; foliage, buildings and paths also occluded it, so the report does
not claim every apparently empty pixel was missing water.

The stream was replaced with a stationary flat ribbon joining the persistent pond
at a shared water level. Both use rougher nonmetal turquoise surfaces; thin,
low-opacity marks and rings animate separately just above the surface. Dry-land
plant scatter excludes the pond, and Inspect the pond exposes a dedicated
high-angle view. Flow zero preserves the filled surface in this authored
non-draining model. The parent inspected actual 1440×1000 Chrome headless frames
at zero and full flow: turquoise coverage remained, mill readouts were 0.00 and
0.90 rad/s, and small rings supplied motion without replacing the surface. The new
regression raycasts pond interior, stream width and confluence while checking
coverage across flow, pause and reset. Code fingerprints and observations are in
`water-validation.jsonl`; local screenshots are
`.local/latent-village/pond-zero.png`, `water-full.png`, `water-zero.png`. This is
a stylized rendering fix, not a fluid solver.

The user then reported little visible slider response and excessive resource
usage, and explicitly requested no headless checks, so no browser rendering or
performance benchmark was run for that correction. The flow input previously
changed model values without resuming global Pause; it now calls the same host
resume action explicitly and is labeled Current strength, with an explanation
that the percentage changes current/wheel speed rather than lake level. Surface
marks have stronger local contrast while retaining the water footprint. Actual
DOM-handler tests exercise zero/full input and reset against the scene's real
models; perceived motion still needs the user's visual check.

The previous render callback drew continuously even during global Pause. A
demand-driven RAF loop now stops after paused camera damping settles, suspends
when the document is hidden, and invalidates for controls, input, resize and
scene selection. Active drawing has a 60 fps ceiling, a 1.5 pixel-ratio cap and
1024 px shadows. Static support XZ bounds skip impossible raycast candidates
while preserving exact remaining queries; cached bounds must be rebuilt if those
surfaces change. These checks establish configuration and behavior, not a measured
CPU/GPU reduction or visual smoothness.

The user confirmed the slider changes wheel speed but the surface still reads as
flat color, so shared 128×128 procedural color/normal textures were added, with
world-XZ alignment and periodic UV motion, keeping persistent coverage. Textures
are generated once; no per-frame upload flag or extra reflection/refraction scene
pass is added. The normal texture is disposed with scene materials. No headless,
browser render or hardware measurement was run; the user will assess actual
appearance. See the appended revision 6 entry in `water-validation.jsonl`.
Focused texture/coverage/control tests passed 4/4: stable shared texture buffers
and upload versions through flow/pause/reset, aligned confluence UVs, and
color/normal disposal signals. These are code checks, not an observed rendering
pass.

Three dataset revision proposals from this period are saved with snapshots and
hashes but remain unpromoted; canonical record/event counts are unchanged. Skill
feedback from this period is addressed in the object-reasoning and
physical-interaction references.

## Object Lab — 2026-09-07 to 2026-09-08 (retired)

Observed 2026-09-07 in desktop Chrome through native UI, with Three.js 0.180.0
and Rapier compat 0.20.0. The scene was added alongside the original examples to
investigate the sanitized object-understanding feedback; it does not establish
that every village object or knowledge record is now satisfactory.

The first Object Lab pass observed separate timber slats, diagonal braces, dark
straps, fasteners, a stamped plate and a seamed ball on a solid platform. Drop /
reset produced an observed airborne frame (crate speed 2.29 m/s, height 2.53 m)
and a later settled state near center height 0.70 m. The off-center Push action
produced a visibly tilted crate and changed displacement/orientation; the initial
weaker impulse was too subtle, so the illustrative impulse was increased and
re-observed. Show colliders displayed the actual enclosing box, sphere and floor
shapes, and the renderer uses exact solver poses while the overlay is enabled.
Global pause held the accessibility-reported elapsed time at 79.3 seconds across
observations; drop / reset then resumed motion and reset elapsed time (observed
0.6 seconds after the action). The sequential integration test covers drop, ball
rebound, settled floor contact, zero-delta pause, off-center angular response,
reset, partial-step interpolation and actual friction parameter updates/rejection.
Independent review found and resolved repeated debug-buffer allocation; the
overlay now reuses its buffer and disposes it on capacity changes. Review also
corrected a gear-ratio condition in the knowledge dataset. Limits: illustrative SI
parameters; one solid crate collider rather than board-level contacts; no
fracture, deformable material or calibrated engineering model; repeated pushes can
leave the platform, reset restores bodies; no mobile-device or hosted-install
check; the Rapier lazy chunk triggers Vite's size advisory, a build warning not a
measured performance result; native screenshots were inspected in-session, not
saved as public demo assets. These observations are a bounded artifact check, not
a model-quality benchmark.

The playground upgrade (2026-09-08) expanded it to 37 dynamic bodies: crate,
ball, 21 tower blocks, 13 dominoes and a steel pendulum. Source inspection
confirms a fixed 120 Hz step, eight solver iterations, CCD on dynamic bodies, a
spherical pendulum joint and a rod collider. The rod collider stops 0.2 m below
the anchor to clear the joint housing; the visible rod retains its full length.
Main-body friction, rubber restitution, gravity and playback speed are exposed
separately. Reset restores poses and simulated time while preserving these
parameters. The parent inspected the actual visible browser at
`http://localhost:4176/#lab`: swing and smash displaced upper tower blocks; Start
dominoes produced a cascade reaching the last domino; mouse dragging lifted the
crate, with an observed readout of 3.79 m/s and center height 1.01 m; pause
displayed Resume motion; pressing Home on the playback slider set 0.10× and
resumed motion; the narrow 625 px layout was corrected to place the scene above
the controls; the collider overlay was inspected against the bodies, floor and
gantry; switching to the matrix and back restored the lab and default controls;
from Pause, setting gravity to zero and increasing friction to 0.70 each resumed
motion. Read-only review found and resolved a narrow-screen camera-distance clamp
and a stale drag-tether endpoint; the final production build passed. All 49 Node
tests passed sequentially. Limits: friction changes each dynamic body's main
collider, not the pendulum rod's secondary collider; the floor stays at 0.65;
crate boards share one enclosing collider; dragging is a bounded spring force at
the center of mass, not a hand joint or board-level contact; rubber restitution
combines with its contact partner; no deformation, fracture or aerodynamic model
is implemented; low retaining walls do not guarantee containment under repeated
strong impulses. Wide/desktop layout and interactions beyond those listed were
not freshly browser-verified in this pass.
