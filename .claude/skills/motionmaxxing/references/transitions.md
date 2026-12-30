# transitions.md: how beat A becomes beat B

See also: motion.md (eases, whips, camera, shutter blur), type.md (line
replacement), ui-demo.md, close.md, director.md, world.md, slop.md (Part 1b:
when a fade is right), layout.md (section 0: a chapter break is never a
label).

How 53 measured moments (M913–M974) leave one beat and enter the next.
Nearly every join is a hard cut made invisible by something else: motion, a
carried object, a wipe crossing the cut, matched blur, or an effect that
turns into the next scene. Scene-to-scene crossfades do not occur in this
corpus — a default, not a law: a calm brand voice, a dissolve that *is* the
meaning (privacy, forgetting), or a blur copying a real focus pull may fade
(slop.md Part 1b). Durations and eases are in motion.md; swapped-line type
is in type.md.

Conventions: time `s (f@30)`; 1 f = 0.033 s, 3 f = 0.10, 6 f = 0.20,
10 f = 0.33. Positions are normalised frame coordinates (x, y in 0–1);
sizes are % of H or W. Rule format: **WHEN** situation → **DO** decision —
*because* effect (IDs). Full measured examples are in the detail files at
the end.

## 1. Anatomy of a cut

1. **A accelerates into the cut** (last 3–8 f): growing exit steps, a shrink
   with its biggest step on the final frame, blur/smear ramping, or an
   action peak.
2. **The cut itself**: one frame, zero fade. 96% of moments have hard
   visibility switches (median ~20 cut-frames per moment); 25% of exits are
   hard steps.
3. **B's first frame is already moving or already built** (card sliding
   105 px in frame 1, M914; modal at 1.42x already zooming out, M918; word
   half-risen, M938; hero mid-open, M933).
4. **Optional 0–3 empty frames** where the vector continues (3 after a whip,
   M916; 2–3 after a slide-out, M919; 1 text gap, M936).
5. **B's entrance continues A's vector** (new word drifts up-left after the
   up-left whip, M916; the smear ending A starts B, M925 → M926).

**R1.1** WHEN you plan a cut → DO author it as a pair: spec A's last 6
frames and B's first 6 frames together (object, position within ~0.02,
scale, colour, blur, ground, velocity), then draw both — *because* in every
handoff something concrete is identical across the cut (all films).
**R1.2** WHEN a clip ends → DO end on a peak (peak velocity, maximum
compression, still-shrinking lockup, half-faded field) — *because* the next
clip inherits momentum; settled endings exist only in M946 (3.66 s living
hold) and M968 (0.67 s static lockup before its outro).

## 2. Catalogue

### T1. Hard cut on motion
Cut mid-move at peak velocity, never on a settled frame (button edge
0.37 → −0.16 W in 5 f, M919; whip cut mid-smear at 65 px, M916). B opens in
motion (card 862 → 757 px in frame 1, M914). If B is empty or one frame, let
it arrive built, then move it: layout visible at full size, overlay clearing
in ~0.36 s, panel dropping 0.09 H decelerating (M940, trace panel after the
1.28 hard cut). Default for any scene boundary. Eye: velocity and direction.
Full numbers: carried-object detail file.

### T2. Carried-object match cut
The same object (or layout) at the same position and pose on both sides.
Match position within ~0.02, scale, colour and velocity vector; start B
mid-motion — e.g. dot (0.28, 0.50) → (0.27, 0.50) (M962 → M963); token
module x 0.32, ticker x 0.40, subtitle y 0.58 becoming the app header
(M921 → M922). Use when two clips must read as one take; every film does this at most boundaries. Eye: the object that does not change. Full list: carried-object detail file.

**R2.1** WHEN a film has several moments → DO choose one carried object per
boundary (caret, dot, card, headline, cursor position, ground colour, text
string) and record it in a handoff table — *because* a film of 15 different
looks still reads as one piece (M947–M959, M913–M920).
**R2.2** WHEN the recurring character exists → DO let it dock into a UI slot
each time, changing scale up to 6x between moments (disc: 0.25 W → 0.22 W →
0.036 W → 0.10 W → 0.04 W) — *because* the viewer follows one object
(M942–M944).

### T3. The effect becomes the next scene
The thing finishing A is the ground or surface of B. A bead runs the device
rim, growing ×1.5–2.2 per 0.05 s, then hands off to a white disk (17x
total); the new scene's first element is the old action's carrier (M922). A
centre disc grows 0.01 W → fills the frame by 1.58 s (M935). A feathered
teal haze rises from the bottom (feather 0.28 H, 0.4 s), content swells
1.07 → 1.20x, and at the peak frame everything gives way to a pale gradient,
never a solid colour (M938). Burst, wave and band timings: effect-and-ground
detail file. Use when A's last action has a visible product and B is a
different ground or act. Eye: the effect's growth and direction.

**R3.1** WHEN the ground must change → DO make the effect of A's last action
fill the frame and become B's ground — *because* the change has a cause and
a direction; never a white flash (M922, M924, M943, M938).

### T4. Container replacement
The old container contracts ~9% (0.70 → 0.64 W, 0.13 → 0.12 H, biggest step
on the last frame) and a new container takes its place at full size: bar and
pointer gone, new card 0.83 × 0.85 at x 0.09, y 0.08, faint 0.02 W halo,
ground one step darker
(#ECEBE3 → #C4C2B1) (M969). Or a ONE-frame placeholder card/capsule (0.30 W × 0.06 H, radius 16 px,
#EEEEEE, 1 px #727672 rim, x 0.35–0.65, y 0.74–0.80) steps in on the last
frame and the next scene fills it (M966).
Use when A ends on an input or list and the result is the next container, or
when B's content is not yet known. Eye: the container outline and position.
Variants: effect-and-ground detail file.

**R4.1** WHEN the next scene is a result in a box → DO contract A's container
~9% on `M.ease.gentleIn`, then replace it outright at full size with a faint
halo and a one-step ground shift; use a 1-f empty capsule/card if B needs a
beat to arrive — *because* the cut is the proof of the click and no frame is
spent on a loading state (M969, M966).

### T5. Grey/flat dip hiding a theme flip
A 4-frame contrast dip masks a light → dark flip plus a magnification
(24 fps, M916): 30% (1.21 s) → 65% (1.25) → ONE flat #7D7D7D frame (1.29)
→ dark macro under a grey veil (1.33) → clear by 1.42. The same object
magnifies ~1.5x and inverts to dark; the sliding selection pill continues
onto its target (peak 0.04 W/f, no overshoot). For a state change inside a
scene, use hard light plateaus of 0.3–0.4 s with a 1-f gap (M944). Use when
the film changes mode (human UI → AI part). Eye: the continuing pill and
the same object at 1.5x.

**R5.1** WHEN a theme flip would be visible → DO hide it in a 4-frame flat
grey dip, not a black cut, and carry the object's motion across (M916); for a
state change within a scene use hard plateaus of 0.3–0.4 s with a 1-f gap,
never cross-fade (M944).

### T6. Blur-matched cut
The exit ends blurred and the entrance starts more blurred, so the cut
disappears into defocus. Exit: scale 1.0 → 0.82, then 0.74 → 0.25, opacity 1 → 0.42, blur 0.7 →
18 px; cut into a zoomed state starting as an 80 px defocused pale smear;
bottom → top soft-focus wipe, 4 f; no white frame (M937). Whip version:
last 3 f ramp text blur 8–20 px and ~100 px smear, one-frame discontinuity
into a view at ~2x already blurred, sharpens over ~8 f (M931). Also: heavy
blur on both sides of a cut with a wipe crossing it (M930 → M931); a new
word's first frame with 12 px smear continuing a whip vector (M916). Full
exit track: mask/pixel/zoom detail file. Use only when the film's language
includes blur; in a crisp film use T13 instead. Eye: blur level and
direction.

**R6.1** WHEN you cut between zoom levels with blur → DO ramp the exit blur
3–8 f, start the entrance at ≥ the exit's blur (18 → 80 px) and resolve over
~8 f (0.27 s), bottom-to-top or in place — *because* equal-or-greater blur
on the incoming side hides the discontinuity (M937, M931).

### T7. Wipe that starts in A and finishes in B
A gradient or band begun at the end of A completes in B's first frames, so
the cut hides inside the wipe. A grey-to-white gradient sweeps down from the
top (max ~0.43 H) while the card stays put; B's frames 0–2 hold a blurred
remnant of it, and the white finishes wiping the dark away by 0.10 s (M930 →
M931). Feathered scene wipe, painted in the NEXT scene's ground colour:
feather 0.31–0.42, 0.56–0.6 s long; under-wipe text stays sharp; the next
hero starts 0.1–0.12 s before the wipe completes; rotate direction across
the film; the wipe starts 0.1–0.2 s before the voice line ends (leads the
voice by 0.16 s) (M939, M940). Full timings: effect-and-ground detail file.
Use when both scenes are content-heavy; use plain T1 when the incoming scene
is empty or one frame of UI. Eye: the wipe edge and its overlap with the
incoming hero.

**R7.1** WHEN two content-heavy scenes meet → DO start the wipe in A
(0.1–0.2 s before the voice ends), let it finish inside B's first 3 frames
over a blurred remnant of A, and paint it in B's ground colour with a
0.31–0.42 feather — *because* overlap kills dead time and the wipe reveals
rather than erases (M930, M931, M939, M940).

### T8. Mask / clip-edge wipe through glyphs
A clip edge or soft mask sweeps through text (or a logo) so lines erase and
reveal mid-glyph; no crossfade. Erase: clip-path inset-left 0 → 100% in 5 f,
cutting mid-glyph, accelerating (M962). Or two soft masks swapping a
question for a name: the erase front leads the reveal front by ~0.1 s; the
reveal front has a 25–45 px mint leading edge, peaking at ~60 px/f (M926).
Centre-outward erase: first word from its right, second from its left
(M947). A window opens from a 0.10 W slit, content cropped never stretched,
jump +0.22 W in one frame (M944). Full timings: mask/pixel/zoom detail file.
Use when text must be replaced in place. Eye: the moving mask edge (mint
25–45 px leading edge in M926).

**R8.1** WHEN a line is replaced by another thing → DO sweep a clip edge
through it (5 f, accelerating) or run two soft masks with the erase front
~0.1 s ahead of the reveal front, never crossfade — *because* mid-glyph cuts
feel physical and the gap is a breath (M962, M926).

### T9. Stair / block wipe in screen-grid steps
A wipe whose front advances in whole screen-grid jumps, no interpolation:
80 px (0.06 W) jumps; 3 stacked brand-colour rects at 0.68 / 0.30 / 0.20
opacity (core ~0.8, bands ~0.44, ~0.2); glyphs inside the core white, in
the bands grey, outside charcoal; new text reveals behind the front
(+1 glyph/frame) (M937). The stair-edged white wave of a brand motif floods
left with the world jerking left (M946; offsets in T3). Use when the film's
world is a grid of tiles or a stepped brand shape. Eye: the stepped front
and the text revealed behind it.

### T10. Pixel / mosaic dissolve with stepped coverage
A field of real hard-edged cells dissolves or resolves; opacity is not used.
Field → logo: cell 0.025 → 0.02 W; coverage 90% (0.00 s) → 60% (0.08) →
35% (0.13) → 10% (0.21) → 0 (0.33), opening bottom-up; the stripe band
resolves from white/magenta residue by 0.42 (M965). Mosaic bridge: a 12 × 12
hard-cell grid at peak for 2 f, retreating to the corners in 3 steps over
0.27 s (M968). Number resolve: the final value is present from the first
frame, resolves L → R through 12–15 px squares and ASCII to real glyphs
while scaling 96 → 176 px, hold 0.47 s (M945). Use when the brand has a
pixel/dot/ASCII texture, or a logo/number needs a "digital" reveal. Eye:
the cell grid and the front.

**R10.1** WHEN you dissolve a field → DO use real cells 1.5–2.5% W with
stepped coverage (90 → 60 → 35 → 10 → 0 over ~0.33 s, from the bottom, or a
grid retreating to the corners in 3 steps over 0.27 s) — *because* pixel
occlusion reads as craft and opacity reads as default (M965, M968).

### T11. Zoom-through / dive into a logo detail
The camera scales into one logo detail until it becomes the next surface:
1 → 21.9x in 0.533 s at a constant octave rate (motion.md §6.6);
translation follows the underscore, not the frame centre, so the wordmark
exits right (only its first letter at 0.40 s, gone 0.47); the underscore
becomes a white pill/mass (0.68 H at 0.73 s, 0.93 H at 1.08 s, 11 px
periwinkle band at the top); fade IN PLACE over 3 f, 3 blank frames, then a
container zooms OUT from outside the frame over 0.62 s (stroke 10 → 4 px)
(M974). Full track: mask/pixel/zoom detail file. Use for brand → product
("the logo contains the product") or a close-up zoom as click setup. Eye:
the feature dived into.

### T12. Pull-back reveal with snap
The product is shown as one magnified fragment, then revealed by pulling
back. A card at 3.3x (0.76 W × 0.44 H, text 36 px) shows a 3-step checklist;
the editor fades up behind it over 0.48 s while the pull-back starts slowly
(3.31 → 3.01); the last tick lands mid-pull (2.72); one-frame snap (scale
2.50 → 1.41, ratio 0.56) and a 0.56 s decelerating settle to 1.0 at 3.72
(M913). Variants in the mask/pixel/zoom detail file; the pull is released
0.40 s after completion so cause → effect reads. Use when "it was inside a
real product" is the beat. Eye: the fragment that stays in frame while the
camera retreats.

### T13. Whip pan with content changing during the whip
A fast pan (median 8 f, peak ~13% W per frame, peak speed at t 0.25) in which old content exits and new content arrives inside the move.
Crisp version: world x 0 → −1000 px over 0.79–2.00 s, 49% of travel in the
4 f around the peak (12.9% W/f); no blur; badge size constant, so it is a
pan not a zoom (M934). Smear version: last 3 f blur and ~100 px smear,
one-frame discontinuity (T6) (M931); whip up-left, smear 3 → 65 px, hard
cut mid-whip at 2.79, 3 empty frames (M916). Use between regions of one UI or
two UIs on the same ground. Eye: a constant-size anchor or the continuing
vector.

### T14. Scale cut
Scale changes in one frame, never by a zoom tween, ideally with a content
change in the same frame. Blocks 0.037 W → 0.136 W (3.7x) in one frame at
4.38 s, the tile background keeping its own scale and drift (0.07 W/s), then
back to 0.035 W at 5.29 (M964). Prompt text hard-cut 1.00 → 0.42x → 1.57x,
the cut at 1.17 coinciding with the copy jump so the eye reads one cut
(M949). Full list: mask/pixel/zoom detail file. Use when the scale change
is the edit (a different distance), not a camera move. Eye: the unchanged
object at a new size.

**R14.1** WHEN you change scale → DO decide camera vs edit: a zoom tween says
"camera", a one-frame cut says "different distance"; for the cut, change
content in the same frame and keep the background at its own scale and
drift — *because* a zoom interpolation announces itself and a snap reads as
editing (M949, M964).

### T15. Ground flips by act (dark / light)
The ground inverts at an act boundary, always caused by an object or hidden
in motion: dark → light via a growing object (T3, M922), a gradient wipe
(M930 → M931) or a dark band sweep (M924); light → dark by a hard cut at
the sign-off with the name slammed from 3.5x (M932; M929 to #0F1013) or
hidden in a grey dip (M916, T5); a sage tint over 0.5 s then a hard switch
(M925); a continuous sRGB ramp over 0.7 s timed to what is leaving
(#ECEEEB → #41977F, never cut, M926); dark → cream → one-step-darker cream
(#1E1212 → #ECEBE3 → #C4C2B1, M967 → M969). Full list: effect-and-ground
detail file. Use when the film has acts with different semantics. A
"ground" is a surface, not a flat swatch per scene; the flip is carried by
an object, and the act is never numbered or labelled (layout.md section 0).
Eye: the object or band changing the ground.

**R15.1** WHEN the ground must flip → DO flip it with a growing object, a
band/wipe crossing the frame, a cut hidden in fast motion, or a 0.5–0.7 s sRGB
ramp timed to what is leaving; never a white flash or a crossfade — *because*
the flip then has a cause and a direction (M922, M924, M926).

### T16. Localized glitch rectangles (≤ 6 frames) as a bridge
A few black static rectangles over part of the frame bridge a UI → logo hard
cut: 6 frames, re-randomised every frame, the hard cut inside the middle
rect; no full-frame scanline, no crossfade. It follows a UI contraction to
0.53x; the logo size matches the contracting UI at the same centre (M932).
Full rect timings: effect-and-ground detail file. Use for UI → sign-off
when a glitch aesthetic is on-brand; keep to one rect per 2 frames,
localized.

### T17. Occlusion (a rising card covers the old content)
A surface rises or slides over the previous content; nothing fades. Card
top edge y 0.96 → 0.35: 62% of the 0.61 H travel in the first 0.13 s (peak
0.22 H/f), no overshoot; it hides a headline and an object bottom-up (M916).
Full timings and variants: effect-and-ground detail file. Use when the new
scene is "on top of" the old. Eye: the surface edge.

### T18. One-frame double exposure and carry-over ghosts
1–3 frames where A and B coexist, or a one-frame word/card carries across:
exactly one frame at 50% double exposure (both buttons grey, cursor in the
old spot) before a hard close-up (M943, 2.73 s); a 2-f ghost of the previous
headline with blurred 4–5 px thumbnails shifted 30–60 px outward on frame 1,
then the hard cut (M942); a 2-f ghost of the old word behind the new hero
(0.18 W grey), fragments over the new letters for 2–4 f (M947). Full list:
carried-object detail file. Use when you want the cut felt but not seen, or
a handoff needs one more frame of identity. Eye: the surviving ghost.

### T19. Hard replacement of a word or line
Text replaced without a transition: drop leading words in single frames
(0.84 s, 0.88) without re-centring, add new words at 0.92, 1.08, 1.24
(backspace-and-retype) (M914); phrase 1 → phrase 2 hard cut at 1.67 (M920);
the line leans out (7 → 14 px/f in the last 2 f), then a hard replace (M921);
a phrase winds up (0 → 95 px, 24 px smear at f50) and is replaced at f51
(1.70 s), with a 1-f empty gap at most (M929, M936); per-glyph flip, old
glyph squashing to a hairline, new growing from a baseline hairline (2–2.4 f
per slot at 60 fps), fixed left anchor (M973). Full timings:
mask/pixel/zoom detail file. Use when a statement is replaced by the next.
Eye: the fixed anchor.

### T20. Strobe / reel flip (montage bridge)
Many plates or card/badge pairs flip on a rhythm to read as range or volume:
14 full-bleed plates, first plate 2 f, then 4 f each (0.067 s, ~15 plates/s),
20 slots (14 + 6 repeats), hard switches, tiny internal drift only; entered
on a peak-velocity cut (1.23 s), exited by a hard cut (2.53 s) (M948);
13 card + badge pairs on a syncopated 4/2-f pattern (~9 swaps/s) over a
0.30 → 1.0 scale track (M967); a 4-f ten-mockup stack (M947); services
swapping every ~11 f (M955).
Use when you must show breadth without reading each item. Eye: the fixed
container; the rhythm.

## 3. Choosing a transition

### 3.1 Decision table (by what changes)

| What changes | First choice | Alternatives | Numbers |
|---|---|---|---|
| Nothing but state (same UI, new moment) | T1 hard cut + T2 carried object | T18 ghost | cut at peak velocity; B starts mid-move |
| Ground (dark ↔ light) | T3 effect becomes ground | T15 band cut; T5 grey dip | bead ×1.5–2.2 per 0.05 s, 17x |
| Scale (different distance) | T14 scale cut + content jump | T12 pull-back | 3.7x in 1 f; snap 0.56–0.77 |
| Subject (text → UI, UI → UI) | T7 wipe finishing in B | T4 container; T17 occlusion | feather 0.31–0.42, 0.56 s |
| Subject (text line → text line) | T19 hard replacement | T8 clip-edge wipe | 1-f replace; clip sweep 5 f |
| Act (claim → product, product → claim) | T1 + T2, one carried object (never a number or label) | T15 flip; T16 glitch | claim 1.5–3.0 s, product same or longer |
| Brand → product | T11 zoom-through into a logo detail | T12 pull-back | ×21.9 in 0.53 s, 3 blank frames |
| Product → brand/sign-off | T4 contraction + T16 glitch + T1 | T14 scale cut to 3.5x | UI to 0.53x, mark in 7 f, name from 3.5x |
| Field/texture → logo or number | T10 pixel dissolve, stepped coverage | T9 stair wipe | 90 → 0% in 0.33 s; 80 px steps |
| Words → an icon continuing the sentence | T19 + gap-matching | T3 | gap = badge width (M958) |
| Question → answer/name | T8 two soft masks | T19 | erase leads reveal ~0.1 s |
| List/form → result | T4 container replacement | T17 | 0.70 → 0.64 W, then full-size replace |
| Montage of styles | T20 strobe | — | 4 f plates, 2 f first plate |

### 3.2 Rules

**R3.2.1 No crossfades between scenes.** WHEN you leave a scene → DO
hard-cut it, wipe it with a feathered mask in the next ground, or let an
effect become the next scene; fade only a single object (one headline line
0.75 → 0.18 over 4 f, the last phrase over 10 f, a ghost behind a new hero)
or a single identity swap on a shared centre (icon dissolve 8 f, M973; dial
and rings 8 f, M936) — *because* "no cross-fades anywhere" holds in
M941–M944, M913–M920 and the rest of the sample; the only whole-scene
overlap is ONE 50% frame (M943). A fade is allowed where the object is the
same and its motion continues across it.
**R3.2.2 Cut cadence.** WHEN you set scene or shot lengths → DO inside a beat
cut every 0.3–2.3 s (0.33 s on a beat grid, 0.36 s for item swaps, 0.7–1.3 s
for stinger beats, 1.5–2.5 s for claim and product phases), let chapter
claims run 1.5–3.0 s with the product phase the same length or longer,
shorten scenes toward the end and let the last scene linger (1.70 / 1.50 /
0.80 / 1.44 s, M929) — *because* rhythm is built from the pace of cuts
(M929, M947 beats 1.30/1.07/0.70/0.43 s, M962, M953–M959).
**R3.2.3 Beat grid.** WHEN the film is music-led → DO cut on a constant
interval (10 f = 0.333 s for four consecutive cuts), make each state complete
at the cut (dashes full length, labels present) and let secondary detail echo
1–3 f later in two waves (even ticks +1 f, odd +2 f); ~11-f drum for list
swaps; syncopated 4/2-f pattern for reels (M962, M955, M967, M948). WHEN
voice-led → DO land onsets on the spoken word and let the wipe or reveal
start before the word (wipe leads the voice by 0.16 s, wordmark reveal
completes 0.16 s before it is spoken) (M925, M927, M926, M939) — *because*
the viewer hears the cut as part of the line.
**R3.2.4 Both sides planned together.** WHEN you write a transition → DO fill
one row of a handoff table before animating: A's last frame and B's first
frame (object, position, scale, colour, blur, velocity), the carried element,
the cut type and the frame it fires on — *because* the cut works only if A
and B were drawn together (M921–M929, M930–M938, M939–M946, M947–M959).
This is R1.1 as a handoff row.
**R3.2.5 Transitions belong to the brand's own shapes.** WHEN you pick or
design a transition → DO build it from a shape that already lives in the
film: a wave of the logo's own mark (M946), a cell grid in the brand colour
(M965, M968, M937), a dot or ring that is the brand (M926, M962), a bead
along the device rim (M922), a glitch rect only if the brand is glitchy
(M932), a stripe band (M965) — *because* a generic wipe reads as a template;
the film's own geometry reads as authored.
**R3.2.6 One grammar.** WHEN the film's motion language is crisp steps (no
smear) → DO use T1, T2, T4, T9, T10, T14, T19 and put content change inside
whips (T13 crisp version); WHEN it is smear → DO add T6 and the blur-matched
whip — *because* mixed grammars read as different authors (motion.md R4.1).

## Slop tells for this topic

See `transitions-detail/slop-tells.md` for the full AI-default vs do-instead checklist; every row restates a rule in sections 1–3 above.

## Detail Files

- `transitions-detail/carried-object-evidence.md` — full measured T2
  match-cut list, T1 exit/entrance numbers, and the full T18 ghost list.
  Open with `muse.read` when you need an exact position, size or timing to
  copy.
- `transitions-detail/effect-and-ground-evidence.md` — full timings for T3
  (burst, wave, bead, dot, band, wash), T4 variants, the T5 dip, T7 wipes,
  the T15 ground-flip list, and T16/T17 variants. Open with `muse.read`
  when you need an exact effect or ground timing to copy.
- `transitions-detail/mask-pixel-zoom-evidence.md` — full timings for T6
  blur-matched cuts, T8 masks, the T9 stair front, T10 pixel/mosaic
  resolves, the T11 dive track, T12 pull-back variants, T13 whips, the T14
  scale-cut list, and T19 word-replacement timings. Open with `muse.read`
  when you need an exact mask, cell, zoom or replacement timing to copy.
- `transitions-detail/slop-tells.md` — the AI-default vs do-instead
  checklist for transitions. Open with `muse.read` when reviewing a film
  for transition slop.
