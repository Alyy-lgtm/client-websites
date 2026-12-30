# motion.md: how things move

See also: transitions.md (joins between beats), type.md (word cadence and arrival), ui-demo.md (cursor, press and camera inside UI beats), layout.md (sizes and placement), director.md (film-level clock and grammar), world.md (light, depth, finish, grain; shutter blur), slop.md (review after rendering; fades and holds), tools.md (`render.mjs --shutter`, `look.py` motion note).

Durations, curves, smear, clocks, camera and physical behaviour for a launch/explainer film.

**Evidence.** **MEAS** = frame-sampled statistics over 50 moments and 4,288 distinct moves (hook 12, turn 8, proof 24, cta 6; staggered siblings counted once; three tile-mosaic moments excluded). **Moment IDs** (M913...) = single-film observations. Where they disagree the MEAS number is the default and the anecdote is a **signature move**: use rarely, one per film. Full tables are in `references/motion-tables.md`.

**Conventions.** Time as `s (f@30)`; 1 f = 0.033 s, 3 f = 0.10, 6 f = 0.20, 10 f = 0.33, 15 f = 0.50, 30 f = 1.0. Sizes are % of frame height H or width W; px are on the 1280x720 reference stage (x1.5 at 1920x1080). Eases are named `M.ease.<name>`: plain t -> value functions (GSAP takes them directly, `ease: M.ease.softLand`, `duration: frames/30`); the runtime exports exactly crashIn, popOver, bounceHard, snapSettle, softLand, whip, glide, cruise, softInOut, gentleIn, accelExit, crashOut. Rule format: **WHEN** situation -> **DO** decision -- *because* effect (IDs).

---

## 1. The measured defaults

### 1.1 Durations

All moves pooled: median **10 f (0.33 s)**. Medians by property: translate x/y **12 f**, scale **10 f**, rotation **11 f**, opacity **6 f**, blur **7 f**, size **8 f**. Full distributions in `references/motion-tables.md`.

**R1.1** WHEN you set a duration with no other information -> DO use translate/scale entries 12 f (0.40 s), opacity 6 f (0.20 s), blur 7 f (0.23 s), exits 13-14 f for translate and 10 f for scale; treat 6 f and 24 f as the p25 and p75 edges -- *because* these are the measured medians and any film built on 20-30 f ease-outs for everything is slower than the whole sample (MEAS).

Entries and exits run at nearly the same speed (translate 12 f in / 13-14 f out, scale 11 / 10, opacity 6 / 7, blur 8 / 7). What changes is the role: a CTA enters at **6 f** with 39% snap curves and almost no overshoot (4.3%), while a turn exits slowest (14-16 f) with the most ease-in (33%).

**R1.2** WHEN the beat is a CTA/sign-off -> DO halve the entry times (6 f) and keep overshoot out; a hero mark or button still runs 18-30 f on snapSettle (close.md C1, C8) -- *because* the close is the most staccato part of a film (MEAS). Full rule in `references/motion-tables.md`.
**R1.3** WHEN the beat is a turn -> DO give it the longest exits (14-16 f) and lean on acceleration (33% ease-in) -- *because* turns are built on things being pulled away and replaced (MEAS). Full rule in `references/motion-tables.md`.

### 1.2 Landing decelerates, leaving accelerates

Landings ease out 58% of the time; leavings ease in 37% (scale exits 42%, blur exits 63%, translate exits 47-48%). Travel shapes, % done at 10 / 25 / 50% of the time: snap 50/86/95, firm 26/60/85, soft 9/35/73, linear 9/24/50, S-curve 2/11/41, gentle accel 2/7/23, hard accel 0/2/8.

**R1.4** WHEN an element lands -> DO ease-out (softLand 12 f, glide 10 f, snapSettle 11 f for hero/CTA) -- *because* it reads as heavy and certain; 58% of landings do this (MEAS; M913, M914, M916, M919 land 60-72% of travel in the first 4 f). That fast-first-4-frames landing is the entry signature move: use it for the hero object or the first beat, one per scene.
**R1.5** WHEN an element leaves across the frame or into a cut -> DO accelerate (accelExit 13 f, crashOut 17 f, gentleIn 9 f) and end at peak speed; 23-29% of exits still ease-out or run linear (shrink-to-centre, blur-outs, things swept by a camera move) so do not make every exit ease-in -- *because* an accelerating exit is "thrown away" and clears the frame with no dead frames; peak speed sits at t~0.9 (MEAS; M920 card 17 -> 111 px/f = 6.5x, M919 button edge 0.37 -> -0.16 W in 5 f).

### 1.3 Opacity, blur, cuts versus fades

Elements mostly arrive and leave by **moving**, not fading: 3,392 transform entries vs 584 opacity fades; exits 60% moves, 15% fades, 25% hard steps. Opacity is a 6 f entry / 7 f exit helper; blur travels a median 5 px over 7-8 f, blurring in ease-out (58%) and blurring out accelerating (63%).

**R1.6** WHEN something enters -> DO make it move (offset, scale or blur decaying) and use opacity only as a 4-6 f helper (0.12-0.3 -> 1) -- *because* motion carries the arrival; a pure opacity fade is the AI default (MEAS; M919, M920).
**R1.7** WHEN a UI piece, row or word should read as a system event -> DO hard-cut it on (1 frame, no fade) -- *because* 16% of entries and 25% of exits in the sample are hard steps and a step reads as state, not animation (MEAS; M939, M940, M921).

### 1.4 Stagger and overlap

Sibling onsets are 1 f apart 56% of the time; the per-group median interval is 3 f (p25-75: 1-5 f), widest in CTAs at 8 f. Gaps are uneven more often than metronomic (55% vs 45%), and siblings overlap: interval / move duration has a median of 0.5, so each tail runs under the next entrance. The 1-f gaps are letters in a row, tiles in a cascade (13 tiles 1 f apart, M918), rows. Whole **words** run slower (2-5 f; 8-12 f when voice-led; see type.md). The whole-word signature is 6-7 f @60 = 3-4 f@30 inside a phrase, 10 f@60 before the stinger (M921; `references/motion-clocks.md`).

**R1.8** WHEN repeated siblings (letters, tiles, rows, avatars) arrive -> DO space onsets 1-3 f apart with uneven gaps (e.g. 3,2,2,2,2,2) and run each move ~2x longer than the gap so tails overlap -- *because* a whole wave under ~0.6 s reads as one gesture; a uniform timer-delay reads as a loading list (MEAS; M933, M935, M918).
**R1.9** WHEN a CTA stack of elements arrives -> DO widen the gaps to ~8 f (0.27 s); CTA words in a blur-resolve still run back-to-back at 4 f each (type.md 3.4) -- *because* the sample's CTA groups are the only ones that slow down (MEAS, 5 groups).

### 1.5 Overshoot: rare, late, small

Only 8.8% of moves (k >= 4) overshoot by > 3%, and 88% of overshoots > 5% peak late, after 35% of the duration (median t = 0.65-0.70): a slow lean past the mark and back over 15-24 f, not a fast spring. Median overshoot is 19% of that move's own travel. Full numbers in `references/motion-tables.md`.

**R1.10** WHEN you want a bounce -> DO use popOver (peak 1.08 at t=0.72, 15 f) as a small late lean, at most once per beat (hook/turn ~1 in 8 moves, proof/cta ~1 in 18); the one VISIBLE spring of the film is R1.11 -- *because* an overshoot on everything is the AI default; the sample puts it on under 9% and mostly late (MEAS; M914, M948, M973).
**R1.11** WHEN the payoff of a beat needs a physical reward (a card docks, a pill springs out) -> DO make it the film's ONE visible spring: snap to 0.9x of the target, spring to 1.0 over ~0.17 s with a small wobble, children on 2-f stagger with ~0.06 H overshoot (signature move; M948, M957, M939). Pick "none" for technical films, "one spring" for consumer films.

### 1.6 Drift and no dead frame

**Drift moves** (k >= 20 f, flat velocity, linear): 221 distinct in 35 of 50 moments. Median 26 f (0.87 s), translate ~2.5 px/f (median travel 69 px), scale ~1.16x. Slower background creeps seen in single films: 1.1-1.5 px/f (M920, M921 — M921: -88 px = 6.9% W over 67 f@60), 0.02 W per 2.9 s (dot grid, M914), 0.027 W/s (M923), 0.07 W/s (tile field, M964).

Motion on ~99% of frames was measured on **3-7 s moments** from a gallery of dense, prompt-card clips; it is context for how much a held frame should stay alive, **not a target for a whole film**. Human-made whole films are calmer: mean frame-to-frame luma motion median **6.8 (IQR 4.4-9.8)**, a bright-ground launch film is still for about 55% of its length. `look.py` prints your film's number as a *question*, not a gate: above ~10, does the film breathe anywhere? Below ~3, does it exist?

**R1.12** WHEN a thing must hold for more than 3 f -> DO keep something alive on it (**no dead frame**): linear drift 1-3 px/f, 0.5-1% scale creep, a sweep, a caret, a counter tick, a sway, video, light moving on the ground -- *because* a locked frame reads as a slide. A **designed breath** (0.6-1.5 s, a reason you can state, immediately before a payoff or after a matched cut) is wanted and may be quiet, with one living thing on it; only the payoff the viewer must read may be perfectly still, and then for under ~1 s (hero figure up to 1.2 s; a resolved CTA lockup 0.6-1.4 s with something alive, close.md R2.6). Never a breath in a hook. M946's 3.66 s living mark is a measured outlier, not a licence past the 1.4 s end-hold gate (MEAS; M913, M916, M920, M946, M955).
**R1.13** WHEN a clip ends -> DO end mid-motion (accelerating exit, still-shrinking lockup, half-faded field) -- *because* the cut is the edit and the next frame inherits the speed (M913, M916, M920, M929, M931, M944; ends-at-rest only in M946).

---

## 2. The 12 measured eases

Fitted to the median curves of clusters of real moves (RMSE over 21 points: 0.02 = identical, 0.06 = close). 89% of measured moves lie within 0.12 of one of these, 53% within 0.06; the eases are anchors on a continuum, interpolate in between. "Share" = distinct moves nearest this ease (n = 3,573). Full table (shapes, frames, shares, uses) and the pick-the-ease table are in `references/motion-eases.md`.

The 12, by job: landings `softLand` (power ~3, 12 f, 9%; 85% entries; hook/proof workhorse) and `glide` (power 1.7, 10 f, 14%); fades, drift and counters `cruise` (linear, 9 f, 18%; every drift is linear); opacity/blur/ramps `softInOut` (S-curve, 9 f, 14%); exits `gentleIn` (power 2.07, 9 f, 9%) and `accelExit` (power 2.6, 13 f, 5%; peak speed t~0.9); hero entries `snapSettle` (54/84/96/98, 11 f, 6%; **CTA 23%**; 79% entries); big fast moves `whip` (power 2.5, 13 f, 6%; true whips median 7-8 f); pull-offs ending in a hard cut `crashOut` (power 4, 17 f, 4%); the late lean `popOver` (peak 1.08 @ t 0.72, 15 f, 2%; 88% of overshoots); slams `crashIn` (peak 1.18 @ t 0.27, 10 f, 1%); the big overshoot `bounceHard` (peak 1.48 @ t 0.62, 22 f, <1%; use sparingly).

Pick by job: landings `softLand` (hero card close-up: `snapSettle` 11 f then a 0.4-0.6 s tail), CTA cards `snapSettle` 6 f, whole-word arrival `softLand` 12-15 f, logo crash-in `snapSettle` 18-30 f, camera push `glide`/`cruise`, pull `accelExit`/`crashOut`, whip entry `whip` 7-8 f, drift `cruise` 26+ f, press `glide` 2-6 f, release `popOver` 6-10 f, fades `cruise` 4-7 f, blur-in `glide`/`softInOut`, blur-out `gentleIn`, exit off-frame `accelExit`, one-off reward `popOver` 15 f. The full pick-the-ease table is in `references/motion-eases.md`.

---

## 3. Entry and exit grammar

### 3.1 Entries

An entry spends **two or more decaying channels at once**, never opacity alone. Order of use in MEAS: transform moves 71% of entries, blur-in 8%, opacity-only 12%, hard cut 16%. Channels and start states (words rise 0.03-0.07 H, cards from 0.6 H below the frame, blur 3-18 px, opacity 0.12-0.3 -> 1) are in `references/motion-entries-exits.md`.

**R3.1** WHEN anything enters -> DO start the beat already in progress on frame 0 (a card mid-open, a word half-risen, a hand at speed) and cut onto it -- *because* the first frame of the clip carries the momentum of the previous one (M933, M934, M938, M914, M918).
**R3.2** WHEN an item pops in whole -> DO give it a 1-f reveal of its final form with a small settle (3-10% over 7-14 f) rather than a morph -- *because* a hard cut into ~90% of the final state then a settle reads as engineered (M962, M964).
**R3.3** WHEN several entries share a beat -> DO give each a different offset size and ease tail (fan that closes), not one shared curve -- *because* different decays read as separate bodies (M937 words, M938).

### 3.2 Exits

Exit by moving (60% of exits) or by one hard frame, never by a fade between scenes. Exit types — accelerate off-frame (ease-in 6-10 f, 17 -> 111 px/f), shrink into the centre (scale ~0.3), clip/mask wipe through glyphs (5 f), words out one frame apart (3-4 f each, up 0.07 H and grey), dissolve to cells or strips, hard cut off (1 f, 25% of exits), single-object fade (linear 10 f, one object only) — are in `references/motion-entries-exits.md`.

**R3.4** WHEN an element is removed -> DO let it exit by moving (60% of exits) or by one hard frame, and give the exit ~3-4 f when it is a word (exits are faster than entrances) -- *because* a fade leaves a ghost that the eye has to wait out (MEAS; M938).
**R3.5** WHEN a drawn highlight or stroke leaves -> DO exit with NEW motion (the tail pushes out, curls to a smaller arc), not the entry reversed -- *because* reversed motion reads as an undo (M933).

### 3.3 Start oversized and come down

**R3.6** WHEN an object with identity (logo, word, cursor, card, mark) enters -> DO start it at 1.4-5x and scale **down** to rest, never grow it from zero, never fade it up -- *because* "arrives from the camera" reads as authority and makes the hit without a bounce (M929, M932, M947, M959, M968). Measured starts by object are in `references/motion-entries-exits.md`.
**R3.6b** WHEN you apply R3.6 -> DO read it as a rule about *arrival* (the thing decelerates in from oversize, never grows from zero), not as a recipe for a giant cropped first word or a logo that crashes in at every end. Spend scale once per film and let the ending get smaller (director.md section 6); a calm brand's logo may arrive at 1.1x with a long ease (close.md C4) -- *because* "start big" repeated in every beat is a house style, and an arrival that is always the same size says nothing.
**R3.7** WHEN the rule seems to fail -> DO allow growth from small only when the growth IS the content: a 1-f-apart cascade, a growing object that becomes the next scene, a loader dot -> QR, or identity objects starting no smaller than ~0.30-0.60x. The cases are in `references/motion-entries-exits.md`.

---

## 4. Smear and blur

Three grammars, chosen once per film (R4.1): per-element smear, crisp steps, or camera shutter blur (R4.8). All use blur as a **focus** tool (type resolves, backgrounds rack-focus); only the smear grammar adds per-element directional smear on fast moves, and only the shutter grammar blurs everything by its own speed.

**R4.1** WHEN you choose a film's blur language -> DO pick ONE and keep it: **smear** (directional blur along the travel axis on every fast move; consumer/AI-agent/premium, M916-M920, M926, M929, M931, M937), **crisp steps** (hard steps and cuts, no smear even at 165 px/f; technical, developer, indie, flat vector, M913, M914, M921, M934, M939, M962-M969), or **shutter blur** (R4.8). In a crisp film change content during the move instead (panels exit with the pan, M934) -- *because* mixed grammars read as different authors. Never combine shutter blur with per-element smear (double blur) or with an on-twos stepped film (the blur would smear the held poses).

**R4.2 Directional smear (smear films).** WHEN an object makes a fast move -> DO apply a blur along the travel axis only, on the FIRST frame of the move (peak), decaying ~halving each frame over 2-4 f, plus 1-3 low-alpha trail copies (0.22/0.12/0.06) peaking on frame +1 -- *because* the smear reads as speed from frame 1 and is gone before the object is read (M929, M919, M920). Decay variants, lengths by situation and implementation are in `references/motion-smear-blur.md`.
**R4.3 Colour split.** WHEN a first word or a hero object arrives with smear -> DO add an RGB split on the FIRST word only, peak 1-4 f, gone by <= 9 f (crash-in: cyan/amber fringe ~15 px, ~5 f) -- *because* the effect reads as speed and is spent where it matters. Full numbers in `references/motion-smear-blur.md`.
**R4.4 Blur-focus reveal.** WHEN a status line, CTA word or label should appear without moving -> DO resolve it in place: blur 12 -> 0 px, opacity 0.1 -> 1, 4 f per word, words back-to-back -- *because* it reads as inference/focus, nothing types (M919, M920). Full numbers in `references/motion-smear-blur.md`.
**R4.5 Rack-focus backgrounds.** WHEN a UI sits behind a headline -> DO blur the UI, not the type (cap ~11 px, 0.1 darkening), headline stays crisp; pull focus back by animating blur 4 -> 0, never by opacity -- *because* the proof stays visible and the type stays legible. Full numbers in `references/motion-smear-blur.md`.
**R4.6 Depth defocus.** WHEN a UI exits or recedes -> DO defocus by depth and leave the hero stat sharp; secondary panels sit at 7-15 px (M953, M956, M958). Full numbers in `references/motion-smear-blur.md`.
**R4.7 Blur peaks to expect.** Entering card 6 px, disc dock 12, orb 15, button burst 25, roll 22, hero counter 12-17, whip 9, logo 18 -> 0 (M939-M946, M954, M958, M968).
**R4.8 Shutter blur (render-time).** WHEN the film is smooth (30 or 60 fps interpolation, camera moves, gliding type) and you want the look of a real lens -> DO render with `node scripts/render.mjs --shutter 180 --subframes 8` (add `--grain 0.03`): each output frame averages 8 sub-frames across a 180-degree shutter (half the frame interval), so every moving thing is blurred by its own speed and a still thing stays sharp -- *because* continuous, physically consistent blur is what separates a rendered camera from stacked tweens, and it costs no authored smear. Rules: this *is* the film's blur grammar (R4.1), so author no per-element smear or radial streaks on top; fast cuts and whips need no extra blur; stepped, on-twos, glitch or crisp films must not use it; render time grows with the sub-frame count (4 for drafts, 8 for finals); keep grain at one level for the whole film (world.md finish). Check at real speed: type that must be read sharp within 3-4 f of landing.

---

## 5. Frame clocks

**R5.1** WHEN you start a film -> DO choose ONE clock per moment: (a) smooth 30 or 60 fps for brand morph/UI dive (M921-M924, M973, M974); (b) smooth 24-30 for camera/type with stepped reveals (M964-M966); (c) **on twos**: every pose holds 2 frames, every onset lands on an even frame (M947-M949, M967-M969, M945 pairs); (d) **12 fps drawn things on a 24 fps world** (hand-drawn loops, ring/fill/check poses) while the camera, type and cursor stay smooth (M933, M934); (e) 30 fps hard cuts on a constant interval (M962: every 10 f = 0.333 s) -- *because* mixed step rates read as a bug. On-twos implementation (quantised seek, two timelines) is in `references/motion-clocks.md`.
**R5.3 Stepped keyframes.** WHEN a thing must feel hand-posed -> DO reach each pose in 1 f and hold 1-2 f, and run the easing curve across the poses (M955, M957) -- *because* pose holds are what make the motion look drawn. Pose timings are in `references/motion-clocks.md`.
**R5.4 Real 60 fps morphs.** WHEN you want a liquid brand transform (flip, dive, rosette spin) -> DO use a true 60 fps clock with no holds on the morph (M973, M974). Numbers are in `references/motion-clocks.md`.
**R5.5 Held duplicate frames.** Real frame-accurate holds do appear inside smooth moves (a repeated frame in a camera jump, M940, M946 world jerk, M928 whip) -- one repeated frame in a fast move adds impact; use sparingly (1-2 per film).

---

## 6. Camera

**R6.1** WHEN you simulate screen use -> DO put the entire UI in ONE camera group and move that single transform; dot grids/backgrounds stay screen-fixed; cursor, mascot and drag stack live on their own top layer outside the camera and scale with camera scale; screen-fixed headlines are not parented to it; text is never zoomed separately -- *because* one transform reads as a lens, many tweens read as animation (M913, M914, M917, M918, M919, M953, M958).
**R6.2** WHEN you reframe -> DO prove the scale with a fixed texture: a dot grid pitch doubling, the cursor growing, a hairline thickening -- *because* a 2x zoom must read as 2x and not 3x (M931, M914).

**R6.3** WHEN the camera should reveal or reframe -> DO one-frame snap (ratio 0.56-0.77) followed by a 0.3-0.6 s decelerating tail (`softLand`, 9-18 f); never one global ease-out zoom; sometimes fire the snap on a trigger (the last checklist tick releases the pull-back 0.40 s later, M913) -- *because* the jump has the punch of a cut, the tail lets the frame be read (M913, M914, M923). Measured snaps are in `references/motion-camera.md`.
**R6.4 Two pushes.** WHEN a pan crosses the scene -> DO build it as two pushes with different accelerations, never one ease -- *because* a single ease reads as a keyframe, two pushes read as an operator (M966, M918, M917). Full numbers are in `references/motion-camera.md`.
**R6.5 Parallax.** WHEN layers pan -> DO run them on separate tracks at **2-2.4x** speed ratios and let some layers not scale at all -- *because* depth comes from speed difference (M966, M964, M957, M936). Full numbers are in `references/motion-camera.md`.
**R6.6 One shared track.** WHEN you pan a wide timeline or list -> DO run every part on one track, no zoom -- *because* a rigid track reads as camera, growing bars read as charts (M940). Full numbers in `references/motion-camera.md`.
**R6.7 Accelerating scroll.** WHEN a long log scrolls past as proof of volume -> DO accelerate from ~6 px/f to ~250 px/f over ~1.8 s, decelerate over 9 f onto one readable block and hold it 0.8 s (M939). Full numbers in `references/motion-camera.md`.
**R6.8 Slow-in, fast-middle, long-tail.** WHEN a card/panel carries the camera settle -> DO 27% of travel in the first 0.46 s, 42% in 3 f, the last 25% over a 0.7 s tail, no overshoot (M933). Full numbers in `references/motion-camera.md`.

Whips (MEAS, 207 whip-sized moves): median **8 f**, 68% decelerate (entry whips 79% ease-out), 24% accelerate (mostly exits), peak speed at t = 0.25. Full whip data is in `references/motion-camera.md`.

**R6.9** WHEN the camera whips between regions -> DO give it 3-5 f of travel around the peak (entry: `whip`, 7-8 f; departing half: `accelExit`), with the cut landing at peak speed and the new content starting along the same vector -- *because* motion continues in the viewer's head across the cut (M934, M931, M916, M919).
**R6.10 Blur-matched.** WHEN the film uses smear -> DO ramp blur and smear on the last 3 f of the old view, cut into a view that is already blurred, and resolve over ~8 f; in a crisp film do not blur, change the content during the whip (M931, M937, M934). Full numbers in `references/motion-camera.md`.
**R6.11 Content in the whip.** WHEN a whip exits one thing and enters another -> DO have an anchor ride the pan (cursor, bead, card), size constant -- *because* the eye needs a carrier through a fast move (M922, M934).

Push/pull multipliers (MEAS): all pushes median **1.46x** over 10 f, all pulls **1.32x** over 13 f, camera-wrapper pushes **1.63x** over 18 f, camera-wrapper pulls **1.82x** over 17 f (62% ease-in). Full table is in `references/motion-camera.md`.

**R6.12** WHEN you size a camera move -> DO read the multiplier off the duration: 1.25x for a 6-f punch, 1.4x for 12-18 f, 1.5x for 20-45 f, 2.4x only for slow drifts; for a reveal pull go 1.8x with an ease-in; the per-moment hero scale move is ~4x -- *because* these are the measured pairings (MEAS).
**R6.13 Dive zoom.** WHEN the camera dives from a brand into the product -> DO scale from frame 0 with no hold at a constant octave rate (x1.5-2 per 2 f@30), accelerating 0.4 s then decelerating to ~1.1 s, interpolating log(scale); translate toward a feature of the logo (the underscore) not the centre so it exits the frame edge; let that feature become a near-full-frame mass, fade it in place in 3 f, show 3 blank frames, then zoom a container OUT to rest. Full scale series (1 -> 21.9) is in `references/motion-camera.md`. Use vector or oversampled sources; a 22x raster zoom softens (M974).
**R6.14** WHEN the camera appears to hold -> DO keep it moving at >= 0.003 H/f or ~1 px/f (grid drift, scrubber creep, slow shrink, badge growth); where the camera must be still, move something else (M913, M914, M923, M934, M936, M964).
**R6.15** WHEN the camera ends a moment -> DO end it still accelerating with no settle (pan ends hard at 0.39 -> 0.31 W, M913; accelerating roll to -76 deg with 22 px smear, M944; accelerating card up to the last frame, M924).

---

## 7. Physical bodies, pulses and springs

**R7.1 Bodies.** WHEN several shapes leave or arrive as "physical" -> DO simulate each as its own body (own path, rotation, one small bounce), bring at least one in late (0.60 s), settle the pile by 1.8-2.2 s and HOLD 0.8-1.0 s motionless as the weight beat, then bring the next idea; shapes pass behind words without covering ink -- *because* a group translation reads as a slide, individual bodies read as consequence (M938). Full numbers are in `references/motion-physical.md`.
**R7.2 Pulses.** WHEN something is pressed -> DO an asymmetric press/release: fast squeeze (cursor 2 f; button to 0.76-0.80 over 11-13 f@60), slower release (19 f@60, or a +5% rebound), the target reacts 0-1 f after the cursor; brightening of the target (#4C4DF5 -> #7FA7F5) beats a ripple ring. NEVER a ripple ring or white flash as the default (M914, M919, M922, M931, M953, M956, M959). Full numbers are in `references/motion-physical.md`.
**R7.3 Springs.** WHEN you add overshoot -> DO keep leans to R1.10 and spend the visible spring once per film (R1.11). popOver for the lean, bounceHard only for a ty drop or scale pop in a film that is otherwise ease-out. Full numbers in `references/motion-physical.md`.
**R7.4 Anticipation.** WHEN a move needs wind-up -> DO use a 3-f drift opposite to travel, or a 0.1 s still before a press -- *because* wind-up makes the next move read as intended; only 5% of moves carry it, so use it on the key one. Full numbers in `references/motion-physical.md`.
**R7.5 Stepped-then-smooth objects.** WHEN a hand-posed thing meets smooth motion -> DO keep it on its own clock (R5.1) and let a physical bit (tail, loop, ring) exit as new motion (M933, M934).

---

## Slop tells for this topic

The slop tells for this topic live in `references/motion-slop.md` — each row restates one rule above as the AI default to avoid. Open it with `muse.read` when reviewing a render for motion slop.

## Detail Files

- `references/motion-tables.md` — all MEAS tables (durations, entry vs exit, by role, landing vs leaving, opacity and hard cuts, stagger gaps, overshoot, still frames) and the role rules R1.2/R1.3 in full. Open with `muse.read` for a distribution or a number only summarised above.
- `references/motion-eases.md` — the full 12-ease table and the pick-the-ease table. Open with `muse.read` when choosing an ease for a specific job.
- `references/motion-entries-exits.md` — entry channels, exit types, oversized starts by object, and the growth-from-small cases (R3.7). Open with `muse.read` when building a specific entry or exit.
- `references/motion-smear-blur.md` — smear decay variants, lengths and implementation, colour split, blur-focus reveal, rack-focus and depth defocus. Open with `muse.read` when authoring smear or checking a blur value.
- `references/motion-camera.md` — snap numbers, two-push/parallax/shared-track/scroll grammar, whip rules and data, push/pull multipliers, dive-zoom series, camera micro-drift. Open with `muse.read` when sizing a camera move or a whip.
- `references/motion-clocks.md` — on-twos implementation, stepped keyframes, 60 fps morph numbers, whole-word stagger signature. Open with `muse.read` when implementing a stepped clock or a headline build.
- `references/motion-physical.md` — bodies, pulses, springs, anticipation, and stepped-then-smooth objects in full. Open with `muse.read` when building a physical arrival or a press.
- `references/motion-slop.md` — the slop tells table (each row restates one rule above as the AI default to avoid). Open with `muse.read` when reviewing a render for motion slop.
