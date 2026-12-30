# motion-smear-blur.md: smear lengths, implementation, colour split and focus rules

## Smear decay (R4.2)

Directional smear decays ~halving each frame over 2-4 f: kernel 20 -> 4 -> 2 -> 0 in 3 f, or a thin 2 -> 0.7 -> 0.25 gaussian over 6 f (motion.md R4.2).

## Smear length by situation

| Situation | Smear length / blur | IDs |
|---|---|---|
| Word arrival | 8-30 px along the entry axis (10-20 px vertical for rising words, 24-30 px horizontal for slide-ins) | M917, M920, M929 |
| Card/panel move | 15-35 px | M926, M944, M942 |
| Cursor, mascot sweep | 8-25 px along travel | M919, M943 |
| Whip | grows 3 -> 65 px (blur 2 -> 5) during the last 3-5 f; 100-140 px on a whip-out | M916, M931, M919 |
| Pan jump / one-frame camera smear | up to ~500 px around a 140 px core for ONE frame | M928 |
| Drop/burst on a vertical move | 100 px vertical smear on one frame | M919 |

Batch data: 3-65 px in ordinary use, 100-140 px on whips. PRACTICE (extrapolation): set the length to ~0.5-1x of that frame's displacement and keep it under ~0.15 W.

## Implementation

SVG `<filter><feGaussianBlur stdDeviation="sx sy"/></filter>`: `"20 0"` horizontal, `"0 20"` vertical, applied via `filter: url(#id)`; tween stdDeviation per frame. For a diagonal travel (M916 45 deg, M918 -30 deg) put the element in a wrapper rotated to the travel angle, blur along x, rotate the element back. For radial streaks (crash-in logos) stack 64-96 scaled low-alpha copies whose length halves each frame (M929, M932). One-sided smears (trail only behind the object) read better than a symmetric blur for cursors (M943).

## Colour split (R4.3)

When a first word or a hero object arrives with smear, add an RGB split (cyan -/+10 px, yellow +10/-5 px, blue) on the FIRST word only, peak 1-4 f, gone by <= 9 f; for a crash-in use a cyan/amber fringe of ~15 px decaying in ~5 f — because the effect reads as speed and is spent where it matters (M929, M932, M927, M930).

## Blur-focus reveal (R4.4)

When a status line, CTA word or label should appear without moving, resolve it in place: blur 12 -> 0 px, opacity 0.1 -> 1, 4 f per word, words back-to-back (or 8 -> 6 -> 4 -> 1.5 -> 0 px with opacity 0.12/0.3/0.65/0.9/1) — because it reads as inference/focus, nothing types (M919, M920).

## Rack-focus backgrounds (R4.5)

When a UI sits behind a headline, blur the UI, not the type: 0.7 -> 5.5 -> 10 -> 11 px over ~0.7 s (cap ~11 px) with 0.1 darkening while the headline stays crisp; for a defocused-but-readable backdrop hold ~4 px and let the cursor blur with it; pull focus back by animating blur 4 -> 0 over ~0.46 s, never by opacity — because the proof stays visible and the type stays legible (M918, M942, M943).

## Depth defocus (R4.6)

When a UI exits or recedes, defocus by depth (top row 0.9 px, bars 3.2, labels 4 px) and leave the hero stat sharp; secondary panels sit at 7-15 px (M953, M956, M958).
