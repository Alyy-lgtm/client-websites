# Mask, pixel and zoom evidence — transitions.md detail

Measured timings behind T6, T8, T9, T10, T11, T12, T13, T14 and T19 in
`../transitions.md`. Positions are normalised frame coordinates (x, y in
0–1); sizes are % of H or W. Open when you need an exact timing or position
to copy, not a pattern to follow.

## T6 — blur-matched cut: the full exit track (M937)

- Exit: scale shrinks slowly 1.0 → 0.82 over 0.6 s, then accelerates
  0.74 → 0.25 in 0.48 s, opacity 1 → 0.42, blur 0.7 → 18 px (0.84–1.08 s),
  with an 8 px blurred copy at 0.4 opacity.
- Cut at 1.12 s into the zoomed state starting as an 80 px defocused pale
  smear.
- A bottom → top soft focus wipe, 4 f (lower line sharp at 1.20, upper at
  1.28); no white frame.
- Heavy blur on both sides of a cut with a wipe crossing it (M930 → M931).
- First frame of a new word with 12 px smear continuing a whip vector
  (M916).

## T8 — mask / clip-edge wipe through glyphs

- *Erase (M962).* Clip-path inset-left 0 → 100% across a line in 5 f,
  cutting mid-glyph (fractions 0.94 / 0.87 / 0.76 / 0.33 / 0.23 / 0),
  accelerating, while the line slides the same way and its carrier dot shifts
  0.59 → 0.51. The visible text shrinks to its last fragment (a trailing
  number), then nothing. The dot then eases to exact centre in 0.07–0.13 s
  and holds 0.17 s.
- *Two independent soft masks swap a question for a name (M926).* Erase
  front, keep-right: x 0.44 at 2.34 s → 0.52 (2.47) → 0.57 → 0.61 → 0.63,
  gone at 2.60. Reveal front unmasks the wordmark behind the dots with a
  25–45 px mint leading edge: x 0.35 (2.24) → 0.40 (2.47) → 0.48 (2.54) →
  0.60 (2.67), peak ~60 px/f, done 2.74. The erase front leads the reveal
  front (a ~0.1 s empty breath). The wordmark is revealed in place (left
  edge creeps 0.35 → 0.32) while the mark slides back across the text as its
  tail.
- *Centre-outward erase (M947).* The first word erases from its right and
  the second from its left; fragments still visible over the next word's first
  letters for 2–4 f.
- *Soft L → R wipe of a status line (M919).* 0.16 s, followed by a green check
  drawn on in 0.08 s.
- *Clip-edge reveal / collapse of a surface.* A window opens from a 0.10 W
  slit with top/bottom fixed and content cropped, never stretched; jump
  +0.22 W in one frame (M944). A surface collapses around an orb while
  children stay full size and are cropped by the shrinking rounded mask over
  10 f (M943).

## T9 — stair / block wipe: the measured front

80 px (0.06 W) jumps; 3 stacked brand-colour rects at 0.68 / 0.30 / 0.20
opacity (core ~0.8, bands ~0.44, ~0.2). Glyphs inside the core white, in the
bands grey, outside charcoal. The front travels right and up in discrete
positions: core x −0.06–0.31, y 0.74–1.00 at 2.64 s → x 0.38–0.56, y 0.63–0.84
at 2.72 → x 0.69–0.75, y 0.53–0.69 at 2.80 → two 80 px columns 2.84–2.96 →
gone 3.00. The new text reveals behind the front (the first word at 2.64,
then +1 glyph/frame, whole by 2.92) (M937).

## T10 — pixel / mosaic dissolve: full timings

- *Mosaic bridge (M968).* A 12 × 12 hard-cell grid (cell 106.7 × 60 px) at
  peak for 2 f, retreating to the corners in 3 steps (85.3 × 48 at 1.07 s,
  75.3 × 42 at 1.13, 64 × 36 at 1.20, none at 1.27), over blurred lavender
  blobs. The ground ramps near-white → cool → cream by 1.60.
- *Number or logo resolve (M945).* Final value present from the first frame,
  resolves L → R through 12–15 px squares and ASCII to real glyphs while
  scaling 96 → 176 px, hold 0.47 s, dissolve from both outer digits toward
  the centre in 0.33 s.
- *Flame resolve (M946).* A flame fills inside its silhouette with 2–3 px
  dots on a 6 px grid, dense dots, then solid rising from the base (0.6 s);
  the word with a solid front L → R over ~13 f with paired frames.
- *Field → object.* Dots from the ground dissolve at ~50% fill, then drop
  out in place 25% → 10% → 2.5% → 0 over 0.27 s (M927). 190 → 120 → 60 →
  15 random dots fading over 0.2 s (M963).

## T11 — zoom-through: the full dive track (M974)

Scale 1 → 21.9x in 0.533 s at a constant octave rate (motion.md §6.6).
Translation follows the underscore, not the frame centre, so the logo's
wordmark exits right (only its first letter at 0.40 s, gone 0.47) and the
underscore's left end exits left after 0.40 s. The underscore becomes a
white pill/mass (0.68 H tall at 0.73 s, 0.93 H at 1.08 s, full width, 11 px
periwinkle band at the top). Fade IN PLACE over 3 f (opacity 1 / 0.48 /
0.04 / 0), 3 blank frames (1.133–1.183 s), then a container zooms OUT from
outside the frame (top/bottom 0.05/0.98 → 0.16/0.88 → 0.22/0.82 → 0.25/0.78
over 0.62 s, stroke 10 → 4 px), a 10 px outline band at the vanished pill's
line.

Related (M919): zoom onto a button to ×4.39 before the click, then the
zoomed group slides out left accelerating (button left edge 0.37 → −0.16 W
in 5 f, smear 20 → 140 px), 2–3 empty frames follow.

## T12 — pull-back reveal: variants

- Grid pulled back in two surges: 2.5 → 1.85 (0.28 s), near-stall (1.79 →
  1.73 over 0.28 s), → 1.08 (0.32 s) → 0.875; tiles popping 1 f apart as the
  pull reveals their cells (M937).
- Card expanding as a zoom-out: header content 1 → 0.389 while the surface
  grows, width .63 → 1.06 → .82, children stepping in whole every 1–2 f
  (M939).
- The pull is released 0.40 s after completion, so cause → effect reads.

## T13 — whip pan: crisp and smear versions

- *Crisp version (M934).* World x 0 → −1000 px over 0.79–2.00 s: 27% of
  travel in the first 10 f (ease-in), 31% in 2 f, 49% in the 4 f around the
  peak (12.9% W/f at 1.25–1.29), 24% over a final 15-f tail; no blur. Panel
  gone 1.21, wordmark 1.38, link lines retract during the pan (right line to
  0.09 W by 1.25, gone 1.29). Badge size constant, so it is a pan not a zoom.
- *Smear version.* Pan accelerates 0.73–1.50 s with blur building, then whip:
  last 3 f blur and ~100 px smear, one-frame discontinuity (T6) (M931).
- Whip up-left 2.42–2.75 with smear 3 → 65 px, hard cut mid-whip at 2.79,
  3 empty frames (M916).
- A form jumps ~260 px in one frame at 4.47 with 9 px blur and a duplicate
  frame, easing to rest by 4.64 while a screen-fixed headline lands (M958).

Evidence for T13: M934, M931, M916, M919, M922 (whip 2.47–2.80, peak
0.027 H/f + 0.024 W/f), M958.

## T14 — scale cut: the full list

- Blocks 0.037 W → 0.136 W (3.7x) in one frame at 4.38 s, the tile
  background keeping its own scale and drift (0.07 W/s), then back to
  0.035 W at 5.29 (M964).
- Prompt text hard-cut 1.00 → 0.42x → 1.57x of large; the cut at 1.17
  coincides with the copy jump (a multi-word tail appears) so the eye reads
  one cut, and a second cut at 2.07 to a close-up 3.86x (M949).
- Exactly ONE 50% double-exposed frame (both buttons grey, cursor at the old
  spot), then a 2.33x close-up as a hard state; the cursor scales only 1.5x
  (M943).
- Discontinuous camera jump after an ease-in push, 0.04 W → 0.27 W (M956).
- 1.0 → 2.46x in one frame mid-typing, with peripherals stepping to
  0.65–1 px blur and 0.4–0.5 opacity in the same frame (M923).
- Hard change into a 2.5x-zoomed grid (M937).

## T19 — hard replacement of a word or line: full timings

- Drop leading words in single frames (0.84 s, 0.88) without re-centring;
  add new words at 0.92, 1.08, 1.24 (backspace-and-retype) (M914).
- Phrase 1 → phrase 2 hard cut at 1.67 (M920).
- The line leans out (7 → 14 px/f in the last 2 f), then a hard replace
  (M921).
- A phrase winds up (0 → 95 px, scaleX 1 → 0.923, steps 13.7, 23.5, 35.3,
  45.1, 58.8, 73.5, 95.2 px per frame, 24 px smear at f50) and is replaced
  at f51 (1.70 s), with a 1-f empty gap at most (M929, M936).
- Words vanish in hard steps 2 f apart (M964).
- Exit words 1 f apart (3–4 f each), overlapping the next entrance ~2 f
  (M938).
- Per-glyph flip: old glyph squashing to a hairline, new growing from a
  baseline hairline (2–2.4 f per slot at 60 fps), fixed left anchor (M973).
- Service / name swaps with logo and name on the same frame, 0.36 s apart;
  only the pill width easing 2–3 f (M955).
- One-frame identity switch: scramble ±12 deg → 39 deg, hard switch to
  exactly six glyphs; muddy node → red over 5 f after a 1-f step (M947,
  M958).
