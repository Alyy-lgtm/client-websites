# motion-slop.md: slop tells for motion

Each row restates a rule from motion.md as the AI default to avoid. Open with `muse.read` when reviewing a render for motion slop.

| An AI default would | Do instead |
|---|---|
| Use one ease (`power2.out`, 0.6 s) on every tween | Pick per role from the 12 eases: softLand 12 f, glide 10 f, cruise 6 f fades, accelExit 13 f exits; CTA moves 6 f |
| Fade every element in with opacity 0 -> 1 over 0.5 s | Move it: offset/scale/blur decaying over 12 f, opacity only as a 4-6 f helper; hard-cut 16% of entries |
| Ease-out everything including exits | Landing 58% out; leaving 37% in; scale and blur exits accelerate; exit across the frame ends at peak speed |
| Bounce every pop (back.out(1.7)) | Overshoot on < 9% of moves, late lean (popOver), once per film as a payoff spring; CTA/proof ~5% |
| Constant stagger (0.1 s for all) | 1-3 f uneven gaps overlapping at ~0.5 of the move; CTA 8 f |
| Grow a logo from scale 0 and fade | Start 1.4-5x and scale DOWN, with excess halving every 2 f; `snapSettle` 18-30 f |
| Smooth global zoom-in | One-frame snap 0.56-0.77x + 0.3-0.6 s tail; two-push pans; hard scale cut; constant-octave dive |
| Blur everything the same 20 px or smear on some beats and not others | One blur grammar per film: per-element smear on frame 1 of fast moves decaying over 3 f, OR crisp steps, OR render-time shutter blur (R4.8); backdrop blur capped ~11 px |
| Hold a settled frame for 1-2 s | No dead frame: one living thing (1-3 px/f drift, a creep, a sweep, moving light) on every hold; a designed breath of 0.6-1.5 s only before a payoff; only the payoff holds still, < 1 s |
| Drive every film toward "motion on 99% of frames" and constant energy | That figure is for 3-7 s moments; human whole films run a mean motion median 6.8 (IQR 4.4-9.8) and breathe; use the band as a question, not a dial |
| Start big on every logo, word and cursor in every film | Arrival decelerates from oversize, once; spend scale once and let the ending get smaller (R3.6b) |
| Press with ripple ring and glow | 2-6 f squeeze to 0.75, target reacts 0-1 f later, brightens, slower release; no ring |
| Mix 24, 30 and 12 fps motion in one beat | One clock per moment; on-twos quantised to even frames; drawn things at 12 fps on a smooth world |
| Move every part with its own tween | One camera group; cursor on its own layer; text never zoomed alone |
| Treat a whip as a fast ease | 8-f whip, peak speed at t 0.25, cut at peak, blur-matched both sides (or content changes inside it in a crisp film) |
