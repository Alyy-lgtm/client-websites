# Effect and ground evidence — transitions.md detail

Measured timings behind T3, T4, T5, T7, T15, T16 and T17 in
`../transitions.md`. Positions are normalised frame coordinates (x, y in
0–1); sizes are % of H or W. Open when you need an exact timing or position
to copy, not a pattern to follow.

## T3 — the effect becomes the next scene

- *Burst → ground.* Navy burst grows 0.37 → 0.81 W with blur 3 → 25 px over
  5 f (3.93–4.07 s); lavender glow radius 0.26 → 0.47. Next clip frame 0 is
  the burst as a black band with lavender page strips at y 0–0.18 and
  0.82–1.0, a cropped copy from the previous scene still at the top left, the
  disc carried across at 12% opacity. The band expands to full frame by
  0.30–0.33 s; the strips slide away (M943 → M944).
- *Wave → wipe.* The brand shape's own white stair-edged wave starts at
  x 0.73 at 1.80 s and floods left while the world jerks left by −0.04,
  −0.10, −0.29, −0.41, −0.63, −0.86 W (per-frame jumps up to 0.22 W, one
  repeated frame). Full white at 2.23 s, then the logo pixel-resolves (M946;
  see also T9).
- *Growing bead → full-frame disk.* A 0.04 W bead runs the rim of the device
  and grows ×1.5–2.2 per 0.05 s (0.07 W at 4.00, 0.11, 0.24, 0.37 at 4.12),
  then at 4.13 hands off to a white disk 0.58 W, 1.01 W at 4.20, pure white
  by 4.23 (17x total). The new scene's first element is the old action's
  carrier (M922).
- *Centre dot → next surface.* A centre disc 0.01 W → 0.23 (1.00) → 0.47
  (1.25) → 0.68 → 0.90 (1.42) → fills the frame by 1.58 as a rounded rect
  relaxing from a circle, the content on a separate scale track (M935). A
  dot → 0.33 H disc by a hard step then +11% ease-out (M962). A dot →
  0.15 W QR in 0.30 s (M954).
- *Dark band over the button.* A far-track dark band sweeps down with a
  25 px blurred edge; only a 13% dark strip is left on a pale frame at 1.83,
  the cut at 1.85 sits inside it (M924).
- *Shapes → wash → brand.* Feathered teal haze rises from the bottom
  (feather 0.28 H, 0.4 s), content swells 1.07 → 1.20x, objects fade
  bottom-first; at the peak frame everything gives way to a pale gradient,
  never a solid colour (M938).

Evidence: M922, M924, M935, M938, M943, M944, M946, M954, M962.

## T4 — container replacement: variants

- One-frame lone empty rounded card as B's first frame, carrying border and
  surface colour (M914 → M913).
- After the lockup softens (1.5 → 6 px blur), a one-frame step at 4.27 s to a
  new blurred mint panel 0.34 W × 0.20 H, 45 px radius, that opens the next
  shot (M926).
- An empty near-white UI frame with the same panel position as B's first
  frame (M941 → M942).
- Badges replaced by a dumbbell in 1 f at 1.90, then 5 f recolour (M958).

## T5 — grey / flat dip: the measured dip

24 fps source (M916). Contrast washes 30% (1.21 s) → 65% (1.25) → ONE flat
#7D7D7D frame (1.29) → dark macro under a grey veil (1.33) → clear by 1.42.
Across the dip the same object is magnified ~1.5x (rail height 0.14 H →
0.21 H, labels 0.05 H → 0.07 H) and inverted to dark. The action carries
over: the selection pill that was sliding right continues onto its target,
left edge 0.32 → 0.38 → 0.45 → 0.56, decelerating, peak 0.04 W/f, rim smear,
no overshoot.

Harder-step variant for a state change inside a scene (M944): light plateaus
of 0.3–0.4 s with 1-f gaps — white 3.90–4.20, teal 4.23–4.53, cyan 4.57–4.97,
white 5.00.

## T7 — wipe that starts in A and finishes in B: full timings

- Grey-to-white gradient sweeps down from the top edge (<10 px strip at
  2.87 s, #F4F4F4 to y 0.10 and grey to y 0.21 by 3.07, max ~0.43 H) while
  the card sits at the same position. B's frames 0–2 hold a blurred remnant
  of exactly that: dark lower gradient from y 0.63, blurred sticker blobs cut
  by the bottom edge, the same card bobbing down to y 0.76. The white
  finishes wiping the dark away by 0.10 s (M930 → M931).
- Dark band sweeping down over the hero with a 25 px blurred edge, the cut
  inside it (M924).
- Bottom-up wash (mask opaque .72 → .07 over 0.28 s), then a hard cut to an
  empty field (M940 at 1.28).
- Teal band top → bottom with 0.22 H falloff, covering to y 0.58 at 3.67 s;
  the scene vanishes exactly as the next headline word lands (M927).
- Feathered scene wipe (M939 chat → diagram 3.12–3.68 s; diagram → card
  5.68–6.28 s; M940): feather 0.31–0.42 of the wiped axis, 0.56–0.6 s long
  (a short wash 0.28–0.32 s), painted in the NEXT scene's ground colour
  (#F1F7F9). Under-wipe text stays sharp and static. The next hero starts
  0.1–0.12 s before the wipe completes. Rotate direction across the film
  (R → L, B → T, B → T, R → L). The wipe starts 0.1–0.2 s before the voice
  line ends (the wipe leads the voice by 0.16 s).

## T15 — ground flips by act: the full list

- Dark → light via a growing object (T3: bead → disk, M922), via a gradient
  wipe from the top edge (M930 → M931), via a dark band sweep (M924).
- Light → dark by a hard cut at the sign-off with the name slammed from 3.5x
  (M932 at 2.54 s; M929 at 4.00 s to #0F1013 with a radial-streak crash), or
  hidden in a grey dip (M916, T5).
- A ground that tints to sage over 0.5 s while everything accelerates out,
  then a hard switch (M925, 3.00–3.54 s, switch 3.50).
- A continuous sRGB ground ramp over 0.7 s timed to what is leaving
  (#ECEEEB → #41977F as the cards vanish, never cut, M926).
- Act-boundary hard cuts dark → cream → a one-step-darker cream (#1E1212 →
  #ECEBE3 → #C4C2B1, M967 → M969).
- Dark bookends with a light middle (M930–M932); a black stage at the
  product-reveal beat (M944).

Evidence: M922, M924, M925, M926, M929, M930, M931, M932, M938, M944, M967,
M969, M916.

## T16 — glitch rectangles: the measured bridge (M932)

6 frames (39–44 at 30 fps), re-randomised every frame (dense 1 px static
plus pale inner blocks): 1.30–1.33 s a 0.17 × 0.37 rect at (0.26, 0.27) over
the left of the UI; 1.37–1.40 a 0.39 × 0.12 rect at (0.45, 0.35) with faint
red lines (5 px pitch) and orange-red sparks (one rect only); 1.43–1.47 a
0.08 × 0.06 rect at (0.66, 0.61), gone by 1.50. The hard cut to the logo
ground is at 1.37, inside the middle rect. It follows a UI contraction
(+3–8% breath over 0.3 s, then ease-in to 0.53x with 6 px blur and 12 px
smear); the logo size matches the contracting UI (0.16 W card → 0.11 W mark
at the same centre).

Entry-burst variants:

- 0.07 W squares in packets of 1–3, each blinking 1 f, colour stepping every
  1–2 f over ~90 events in 0.5 s (M930).
- Five flat rectangles stepping every 2 f, never tweened (M929).

## T17 — occlusion: the measured rise (M916)

Card top edge y 0.96 (0.08 s) → 0.58 (0.21) → 0.41 (0.42) → 0.36 (0.58) →
0.35 (0.71): 62% of the 0.61 H travel in the first 0.13 s (peak 0.22 H/f), no
overshoot. It hides a headline (gone by 0.38 s) and an object (gone by
0.63 s) bottom-up. A brand mark rides the card with a vertical smear 0.05 H
at 0.13 s, gone 0.54.

Related variants:

- New card inserted at the TOP as a blank tinted card, text popping in 2–4 f
  later; the stack shoved down in piecewise-linear jumps (first jump ~105 px
  in one frame, one 2-f hold, 0.02 W lateral drift) (M940).
- Cards paint above a headline, with right cards overlapping its last letters
  (M941).
- Black band expanding vertically y .02–1.0 in 0.20 s, page strips sliding up
  (M944).
