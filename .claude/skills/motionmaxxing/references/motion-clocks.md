# motion-clocks.md: on-twos implementation, stepped keyframes, 60 fps morphs and the word-stagger signature

## On-twos implementation (R5.2)

Quantise time: `const f = Math.floor(frame/2)*2` and seek every timeline to `f/30`. Land all onsets and durations on even frames; the camera timeline gets the raw frame, the drawn layer's timeline gets the quantised one (two timelines, one `seek`). In a 24 fps comp 12 fps drawn poses are plain 2-f holds; in a 30 fps comp use 2-f holds (15 fps) or quantise t as `Math.floor(t*12)/12`. Stepped typing, glitch rectangles, radius steps and dial states are discrete states by design and are never tweened (M929 rectangles step every 2 f, M926 radius at five instants).

## Stepped keyframes (R5.3)

When a thing must feel hand-posed: reach each pose in 1 f and hold 1-2 f (a phone: 6 poses at 0.03/0.07/0.10/0.20/0.30/0.40 s; a camera: held steps at 1.70/1.80/1.87/1.90-1.97 s), and run the easing curve across the poses (M955, M957) — because pose holds are what make the motion look drawn.

## Real 60 fps morphs (R5.4)

A liquid brand transform (flip, dive, rosette spin) uses a true 60 fps clock with no holds on the morph: glyph squash 2-2.4 f per slot, icon spin to ~30 deg/f, dive x1.5-2 per 4 f@60 (M973, M974).

## Word-stagger signature move

The measured default for letters and rows is a 1-3 f median stagger (motion.md R1.8). The signature move for whole-word headline builds is different: 6-7 f @60 = 3-4 f@30 inside a phrase, 10 f@60 before the stinger (M921). Use it for whole-word headline builds (see type.md), not for letter cascades.
