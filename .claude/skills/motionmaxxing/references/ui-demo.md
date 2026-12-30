# UI demo: showing a product working

See also: idea.md (film shapes; the case is part of the idea), judgment.md (show the consequence, not the claim), brand.md (real UI with identity; the capture's screens), world.md (the world the UI sits in), motion.md (eases, camera, press physics), layout.md (UI framing, magnification, page chrome), type.md (typing cadence, counters, meaning on the word), transitions.md (cuts between UI scenes), close.md (click and typed-prompt endings), slop.md (UI patterns U1-U12, N5).

A UI demo is a magnified fragment of a product, a persistent pointer, and a chain of cause and effect the viewer can read in under a second per link. All times at 30 fps with seconds in brackets unless stated; positions 0-1 of frame (x right, y down); sizes % of frame height H or width W. Full per-moment numbers and evidence (moment IDs) for sections 1-11 live in `ui-demo-detail/mechanics-evidence.md`.

Reading order: section 0 decides *what* is demonstrated; 1-3 are the grammar; 4-11 are mechanics; 12 is the recipe book (mechanics, not a default film); 13 is the slop list.

## 0. The case: what the demo is about

Mechanics below say how a UI beat moves, not what it should show. That is decided here, first.

**0.1 One specific case with stakes**, trigger to result: one trade from question to the alert that fires; one lead from discovery to the message landing in the team's channel; one shop built from one sentence; one late arrival turned into a sent apology. Not three features in a row — a case with stakes is a story, a feature tour is a slide deck.

**0.2 Real, specific, slightly odd, well-designed content**, from the capture's copy and screens first (brand.md §3): the real sender, icon and app name, a time stamp, a sentence in the product's own voice, a real product the customer would sell or write (a shop for vintage postage stamps, a microgenre playlist). "Project Alpha", "Your Brand Here", lorem ipsum, a stock name and a round-number stat prove nothing real was gathered. Invented items you keep are declared in NOTE.md, never as an on-screen disclaimer.

**0.3 The product "thinking", "loading" or "working" is shown with an object from the customer's world, never an AI symbol**: a wok tossing ingredients for a food-ordering agent; the real agent log; a ring of user-dots around a shrinking figure. No orbs, sparkles, neural nets, glowing brains or scrambled-glyph "AI" text. Section 8 holds the status/shimmer mechanics; this rule decides what the thing being worked on *is*.

**0.4 Show the consequence, not the claim**: the price line crosses the threshold and a real notification fires; a cursor drags a misplaced word into place; a coin is scanned into a ghost of dots. The strongest version has the product perform inside the sentence (type.md §0.1). When there is a claim and a proof, run the flow first, then say the line.

**0.5 Recipes are mechanics, not a default film.** A "prompt box + send arrow + cursor click" beat is a cliche of 2025-26 AI-product films; as the default structure of every film it is a genre, not an idea. Choose the film shape in idea.md (director.md §3a) first; use a recipe only for a beat that shape calls for.

## 1. Framing real UI

**1.1 Crop to ONE object and magnify it**: card 0.76W x 0.44H (3.3x), prompt card 1.6x, tab rail 1.5x, dashboard 1.7x, modal 1.4x, send button 4.4x (2.3x if the cursor must stay in shot, 0.27W macro for a push-in). Keep the top and bottom ~28% of frame empty. Text that must be read is >= 4% H (rows 5%, prompt 4-5%, tab labels 5-7%).

**HARD GATE (G1).** The readable object has text >= 0.04 H and the fragment is >= 0.55 W (or cropped by the frame edge), sitting in a world, not on a void. Magnify with the camera, never by resizing the UI's type. A ~0.31 W code card with ~0.03 H text in a large empty ground fails; a wide establishing shot that size is allowed only if it lasts < 1 s and a push-in to readable size follows immediately. Captured UI is tiny (12-14 px = 0.015 H): scale it 2-3x with the camera or build it bigger. When two objects are needed (code, then result) show ONE per frame and cut or move the camera between them (layout.md R3.5) — never equal panels side by side. Texture-size text (9-14 px) is allowed only when the claim is volume or "real product" and nothing must be read, with distinct silhouettes (one tall card ~0.49H, a table, green chips).

**1.2 Reveal by pull-back: one-frame snap, then tail.** Scale ratio 0.56-0.77 in ONE frame (2.50 -> 1.41; 1.47 -> 1.14), then a `M.ease.softLand` tail of 9-18 f. Precede it with a slow accelerating creep (3.31 -> 3.01 over ~12 f), fading the surrounding UI up behind the card, and release ~12 f after the last completion beat. After the snap: a 2-frame push (1.06 -> 1.30), decaying to 1.37, a ~0.6 s hold with only a sub-pixel creep, then an accelerating pan ending hard with no settle.

**1.3 One camera group** for every part; scale the window, never its bars or text separately. Dot grids and backgrounds stay screen-fixed or drift on their own. Parallax between layers is 2-2.4x (tiles > diagram > orb).

**1.4 Pan or whip in two phases, not one ease.** Pan (`M.ease.softLand`): ~1.2 H/s falling to 0.18 H/s over 2 s, no hold. Whip (`M.ease.whip`, leaving half `M.ease.accelExit`): ~1.6 H/s plus 1.4 W/s at peak while shrinking 20%, decelerating after. For a timeline: one shared track at peak ~0.1 W per frame, ~2.9 frame-widths in 3.3 s, a fixed 0.03 W left gutter clipping everything.

**1.5 A scene opens on UI already built and moving**: the prompt card mid-slide with 105 px gone on frame 1; the modal at 1.42x already zooming out; the trace panel complete, then dropping 0.09H while a pale overlay clears in ~11 f. For a product shot, keep the carried element (header, brand) lit at frame 0 and lift the rest from near-black over 9-30 f with a screen-blend colour wash sweep, not opacity fades.

**1.6 Backdrop defocus by blur, not opacity**: 4 px keeps copy readable (hold it; the cursor blurs with it), 7-15 px for non-hero panels, cap ~11 px when a headline sits over it (headline never blurred, UI darkens ~0.1). Pull focus back to the destination form by animating blur 4 -> 0 px over ~14 f.

**1.7 Flat surface, with the product's identity.** No browser bar, URL, traffic lights, bezel or full-screen screenshot; keep the real icon, name, sender, time and sentence. A floating card/modal/rail/dashboard plane on a dark or pale ground; neutral greys (#141414 panels, #171717 prompt, #F8F8F8 fill), a 1-1.5 px hairline (#262627 on dark, #DCE1DE on pale), radius ~0.2 x card height for prompt cards, no shadow or at most ~12% soft, a dot grid or very low-contrast gradient behind (pitch 0.06-0.11 W, dots 2-3 px) or a real ground from the capture (world.md). Grid pitch proves zoom: pitch doubling = 2x. A generic white card with three toolbar circles and a send arrow is vibe-coded UI (slop.md N5).

**1.8 Output cards keep live content playing inside them** (video, footage cover-fit and never stretched, wide -> portrait by cropping) with a warm bloom (~20 px) or a neon flash decaying in ~10 f. Output stats appear whole (M917, no count-up); values caused by a control animate instead (§11).

## 2. The cursor

**2.1 Design it per ground, one family per film**: white arrow or hand with a 3-4 px dark outline on dark; black arrow with a 1 px white edge on pale; or a custom bevelled arrowhead in the film's accent. Size at rest 0.04-0.06 W (0.11 H if cursor-led). Never an OS cursor, emoji or I-beam. Pick one grammar per film and do not mix: (a) **arrow-only** — the cursor never changes shape, the UI carries all response; (b) **pose film** — the cursor swaps art in one frame (arrow -> pointing hand 3-5 f before the click; press pose = finger bend, height 0.06 -> 0.04 H; pointing -> thumbs-up with an 8 px bounce and no scale).

**2.2 Enter oversized, scaling about the TIP**: 1.5-2.2x, up to 5x blurred 5 px and mostly off-frame, shrinking to 1.0 over ~26 f. The first frame step covers ~60% of its travel, then a long `M.ease.snapSettle` tail; total travel 0.5-0.9 s, 85% done in the first ~0.7 s plus a 0.5 s creep. It shrinks 15-20% as it nears a close target.

**2.3 Travel on a curve, heading rotating with it** (heading -20 -> -195 deg over a ~0.7 s loop; a 20 deg clockwise lean at peak speed). Arcs dip well below the start (0.23 H) to a distant button at peak ~80 px/frame, with a one-sided 20-25 px smear (only if the film uses smear). Straight lines are only for drags. In stepped films use 2-frame steps, each ~0.72 of the previous, x converging faster than y so the path bends.

**2.4 Park, sized to what the viewer must find**: 2 f for an obvious button, 3-5 f for a switch, 0.16-0.5 s when the camera must zoom onto the target, 0.3 s hover before a pose swap. Finish any camera zoom BEFORE the press. Hover states act early: a hover rim (#73C8F2) ~0.4 s before a drop; a hover square behind a trigger 5 f BEFORE the hand lands, popup opening 6-7 f after landing.

**2.5 Several cursors: one job each**, started on different frames, an event about every 9 f; each gets a name pill (~0.06 W x 0.04 H) and jumps (not interpolates) across a cut.

**2.6 Leave by one of**: accelerating off-frame (0.04-0.06 W per frame at peak, curved, tilting 10-45 deg, edge-cropped by f+3); the whole zoomed view sliding away with it (smear 20 -> 140 px, 10 f, then 3 empty frames); shrinking to nothing in place in ~9 f; or parking blurred in a layer behind (4 px) until the next beat.

**2.7 The cursor (and a dragged stack) sits on its OWN top layer outside the camera group**, scaling by its own factor (1.5x when the UI zooms 2.33x). Exactly one instance at a time. It rides a shrinking button during a contract.

**2.8 Enter relative to typing by its job.** Focusing the field: enter before typing (M914: in at 1.84 s, typing at 2.48 s). "Send"-only: enter ~0.4-0.7 s before the last character lands, or just after.

## 3. The click

**3.1 Cause then effect.** Cursor press: 2 f down to 0.71-0.90, tip down ~0.03 H, 3 f back to 1.0. Target reaction: 0-1 frame after the cursor minimum, to 0.63-0.81 (0.97 for a quiet close-up), the arrow glyph inside it lagging one frame. The reaction lands on the same frame the page responds.

**3.2 Weight is asymmetry**: fast squeeze (`M.ease.glide`), slower release (6 f down, 10 f up), hold the minimum for 2 f, release without overshoot (`M.ease.softLand`), OR a single small rebound to 1.05 over ~10 f (`M.ease.popOver`). At most one rebound style per film.

**3.3 Put the response in the UI, never in a graphic on the cursor**: a hard colour step on the target (green -> coral, no tween), a tint plate at ~0.25 opacity peaking at the press frame, a bar dipping 15% and recovering in ~4 f, a sheen band (25-45 px) crossing the button in 7-16 f, a glow peaking at 35 px blur @40% about 7 f after press and decaying over ~0.3 s. A "sent" state without a press: cross-colour the button over ~8 f, no scale.

**3.4 No rings.** Ripple rings appear in exactly one film (M914: born ON the press frame at 0.7x button radius, outer to 1.6x then 2.4x, transparent in ~14 f); six other films forbid them. Use rings only if the film already speaks in thin accent rings elsewhere.

**3.5 End a CTA-style click at maximum compression or before the release**: the last 7 f accelerate (button 0.947 -> 0.74, biggest step on the final frame), one frame of label smear (0.44 W wide) at the press, then cut to the next scene at max velocity; or end 0.11 s after the pointer arrives and never show the send.

## 4. Typing prompts

*Runtime:* `M.type` also types multi-line and syntax-highlighted code: give the host `<span class>` children and real line breaks and the caret follows the last glyph in 2D (runtime/README.md, Typing). Typed code must still be magnified to >= 0.04 H (gate G1).

**4.1 Pick the rate by what the viewer must do with it:**

| The viewer must... | Rate |
|---|---|
| recognise "a person typed a command" | ~82-85 chars/s (2.8-3.4 chars/frame at 24-25 fps; 68 chars in ~0.8 s, per grapheme in bursts 3/3/4/3) |
| read the content | 21-24 chars/s, bursty (22 chars in 0.93 s, pauses while something else moves) |
| see a short result land | burst ~84 chars/s (21 chars in 0.25 s), ~0.5 s stall, second burst |
| watch a human author a line | ~1 char per frame (30 chars/s) with irregular 1-frame holds, ~40-45 chars/s for 40 chars in ~1 s |
| see a field fill fast | 2-3 chars/frame (~70 chars/s) |

**4.2 Write the cadence by hand**: 1-frame letter bursts, 6-10 frame pauses after spaces (hold 10 f after the first word, 6 f after the second), skipped intermediate states ("Th" never shown, a two-letter word arriving as 2 letters at once, no lone letter before a pair), gaps of 0.02-0.07 s inside words, ~0.10 s before an ending letter, ~0.20 s before a space, a slower last word (a glyph every 3 f). Keep any deliberate typo. Metronomic one-character-per-frame typing is the clearest slop tell.

**4.3 Caret: clear the placeholder, show a lone accent caret 1 f before the first character, keep it SOLID and non-blinking while typing and during result bursts.** Blink only in a hold after typing, on its own clock (~0.25 s phases). A big caret may die in 1 frame instead of blinking.

**4.4 Anchor by text role**: composed title text re-centres on every event and the carrier (dot, caret, emblem) follows its live right edge; a field's text is left-anchored and the caret follows the last glyph; a numeric field grows LEFT around a stationary caret ($1, $19, $194 ...). When erasing, wipe with a clip edge through the glyphs while the line slides, or backspace one letter per step without re-centring survivors.

**4.5 The newest glyph lives for 1 f**: the leading 1-3 glyphs brighter or in the accent, then settle (fresh #F5E8FF -> accent, plus ~2 faint ghost glyphs at the leading edge; red for 1 f; violet -> ink over ~17 f). Wave typing: each glyph lives 14 f at 60 fps, path +25 -> -24 -> 0 px, x slide from +15 px, colour accent -> ink; in a container wider than the frame (1.78 W) whose whole group pans so controls arrive by pan, not by pop.

**4.6 Step the camera during typing**: drift 1.6 -> 1.5x, then ONE-frame contraction ~0.77 mid-line so the whole input is visible, a fast `M.ease.softLand` return to canonical, then regrow ~1.13x so the send button is big for the click. For a text-only beat, hard-cut the scale on the same frame the copy jumps ahead; never zoom-tween.

**4.7 Placeholder: grey, clipped by the frame edge or fading in as a whole string (0.15 -> 1.0 over ~6 f); clear it in one frame before the caret appears.** Never type placeholder text.

## 5. Toggles, cascades, checklists

**5.1 A switch flips in 2 frames**: knob moves, one pale in-between frame (#CED9DC), full colour; no glow, no bounce, no ring. The flip starts ~1 f after contact, before the press bottoms out; the cursor recoils to 0.92 over 3-5 f and returns to 1.0 in ~10 f.

**5.2 A cascade starts ~5 f after the master**, 2-3 f per item with uneven gaps, 5-7 items, whole wave <= 0.6 s (17 f for 7 rows), each item its own 2-frame flip. Or, when the pointer glides over without clicking, begin ~2 f after its peak speed and finish as it stops.

**5.3 A wave across a 2D grid is origin-first on an orthogonal lattice** (5-10 px jitter, never hex/random): centre rows lead outer rows by 3-6 f, ~5 f per column early so the front is convex; the wave's starts span ~1 s; each badge runs avatar -> arc -> ring (~270 deg, closes, wiggles) -> fill -> slash -> solid disc -> check in ~1.5 s on a 12 fps pose clock while the camera runs 24 fps.

**5.4 A checklist is a three-state machine**: pending = dashed ring + white text; active = rotating spinner (ring dim, arc bright, 34 px) + GREY text (#808086); done = check + white text. Swap the icon in ONE frame (no scale pop) while the row nudges 14-18 px right and returns over 6-8 f. Cadence ~0.9 s per row. Baton: the NEXT row dims and its spinner grows 16 -> 33 px 2-3 f BEFORE the previous check, text brightens ~2 f before its own check, so the list never idles. Rows enter bottom-to-top 2 f apart, whole, sliding ~37 px in ~10 f; each step is a concrete verb plus a number.

## 6. Drag and drop

**6.1 A card dragged into a field: reaction stack, earliest first.** Target grows (box bottom 0.61 -> 0.69 H over ~14 f) and a hover rim (#73C8F2) appears ~0.4 s before the drop; the card rises (0.63 -> 0.37 H, ~11 f) with the hand pinned to its top edge, a 2-frame hold at the crest, tilts -8 deg over ~8 f then back to 0 by the drop; the drop is ONE frame (card 0.18 x 0.28 -> a 0.12 square attachment, radius 0.04 -> 0.02, hand -> arrow swap on the same frame, fill flash #DBEBF6); a soft patch slides off by ~7 f; a bottom tint fades by ~0.6 s; the ground cools ~4% across the drag.

**6.2 A stack into an uploader: stack and cursor on their own layer**, hold still, fan contracts ~11 f, then travel together ~16 f with a slow start, peak speed mid-way (no overshoot, smear 0.08 W along the travel, -30 deg). No press flash. The drop is cards shrinking to nothing about their own centres in 3 f each with 1-frame stagger and blur up to 10 px; they do not fly to slots; the cursor scales to nothing in place over ~9 f. The next beat (a tile cascade) starts in the same frame range.

**6.3 Items into a folder: four items from four different edges on ~3 f staggers** (one as a huge ~20 px-blurred foreground square), a grab that lifts 0.03 H with no halo, a curved drag while scaling 0.14 -> 0.09 W, the stack hidden by a glass folder lip, folder + cursor vanishing on ONE frame. Then the result may spring (+0.06 H overshoot, thumbnails on 2-frame staggers): this is the film's single overshoot.

**6.4 A card dragged over another: press 0.72**, drag slow-fast-slow, the card painted over its neighbour which slides the other way underneath.

## 7. Cards, carousels, orbits, popups, selection

**7.1 Data cards stack in with one repeatable birth**: a 1-frame pale slab with ~25-30 px horizontal blur that grows to 0.5 H over ~14 f while darkening to the card colour; ~22 f apart; each front card lasts ~0.8 s then retreats to a rear peek (left edge 0.50, 0.21 W). Give each card one live micro-proof (a gauge to 77% of the arc, only the last digit rolling in a masked slot, a waveform wiping L -> R). Labels sit above, not as tabs.

**7.2 A list receiving a new item at the top**: insert the newest as a blank tinted card, fill its text 2-4 f later (whole, one-frame pop), shove older cards in piecewise-linear jumps (the first ~105 px in ONE frame, one true 2-frame hold), add ~0.02 W lateral drift per card. Move DOWN if the previous clip scrolled UP. Exit with a bottom-up wash, then a hard cut.

**7.3 A row of cards ending on a choice**: cards 0.26 W x 0.52 H, pitch 0.27 W; the hero shrinks into the first slot (~14 f); the row slides ~36 f with peak ~85 px/frame and 25 px smear, `M.ease.softInOut` and NO overshoot; the stop IS the selection (travel of 5 pitches, ~1.35 W; the chosen card ends near centre); it then grows 1.46x over ~23 f, ending mid-ease.

**7.4 A selection reaching the form**: collapse the chosen card's SURFACE inward around the orb (10 f) while its children keep size and are cropped by the shrinking rounded mask; shrink the siblings IN PLACE and fade over ~5 f (never slide them off); pull focus on the form by blur 4 -> 0 over ~14 f; fly the orb on a curved path down, left, up for ~24 f (diameter 0.22 W -> 0.036 W, 5 px blur at peak speed, no overshoot) into the form's slot; change the slot's label to the choice.

**7.5 An orbit: nine or ten upright items (faces never rotate)**: nine at 40 deg spacing, or ten of irregular size (tall ones further out); enter by `M.ease.softLand` convergence (radius 650-800 -> 330-450 px, smear halving every 0.1-0.2 s); radius collapse ~8 f while rotation decelerates 17 -> 10 -> 1 deg/frame; a swell (1.8x for ~4 f) travels AGAINST the orbit with gaps widening 0.07 -> 0.27 s; exit as a clockwise 2-3 f stagger on an expanding orbit; for a hook, fling 7x faster with the headline swelling 1 -> 1.3. A token ring on an ellipse (radii ~0.10 W x 0.15 H, upper tokens smaller) lights each token at its own slot 1-2 f apart.

**7.6 A card-stack opening (rolodex) is a signature move, use rarely**: two perspective stacks mirrored about the logo (3-5 sheets, outer wider, top photos inverted), on screen at frame 0; flip fast for 3 f, advance slowly ~1.5 s, then spin as one rigid unit (2 -> 4 -> 11 -> 29 -> 74 deg, scale 1 -> 2.0 over 0.7 s, blur to 10 px) and cut while still large.

**7.7 A menu or popup opens by height-wipe** (0.29 -> 0.41 H in ~4 f), rows to full opacity 1-2 f apart top-down, a divider growing L -> R over ~0.67 s, hover square before the hand lands. Exit by sliding down with the camera and fading only the last 4 f. Never fade the whole panel in.

**7.8 A card becoming a canvas: animate a zoom OUT, not in** — the container grows while its header content shrinks (scale 1 -> 0.39, one width overshoot 0.63 -> 1.06 -> 0.82 W), children step in whole 1-2 f apart and are shrunk only by the zoom, and a thin connector draws last.

## 8. Agent work beats

**8.1 The agent "thinking": status text per whole word** — blur 12 px and opacity 0.1 -> sharp in 4-5 f, words back-to-back (3 words in 12-15 f), grey ink; then TWO shimmer passes: a masked brighter COPY of the text, band ~0.23 W, 13 f each with a ~6 f gap, accent hue; no spinner, no dots, never per-character.

**8.2 One persistent agent marker**: sweep in from beyond the edge with ~25 px smear, decelerate hard, settle; scale with the camera; later drop straight down over ~15 f (slow start, ~100 px smear at burst) leaving a green check where it was; at the end shrink about its fixed centre (0.14 W -> 0.06 W over ~0.6 s), no translation. Never fly in from above, never bounce.

**8.3 A full agent step, in this order**: act (send) -> 3 empty frames -> marker arrives -> status words -> shimmer x2 -> the user's prompt returns as a right-aligned bubble (opacity 0.2 -> 1 in ~0.4 s, text NOT shrunk) -> L -> R wipe of the status (~5 f) + a check drawn on (~2-3 f) -> result status (smaller, 40 px vs 80 px as the camera pulls back) -> result cards at near full size 2 f apart with footage playing and a warm bloom -> layout scrolls up 0.04 H accelerating -> next status begins and stays unresolved at the cut.

**8.4 Colour: one hue for "the machine is acting"** (typing, scan, sweep, shimmer, halo) and a second signal (green) ONLY for "done"; never on the same object at once.

**8.5 "A lot of work": at least three items in progress at once**, about 0.9 s per step, a concrete verb plus a number per row, completion releasing the camera (1.2). For logs: start fully populated and moving (frame 0), accelerate scroll (section 10), let new system events step in whole.

## 9. Phone and device

**9.1 A 3D phone as hero: crop it** (top corners off-frame, bottom ~0.97 H, screen ~0.39 W), start at yaw -54 / x-tilt 29 / roll 11 and reach -9 / 24 / 2 in SIX held poses inside 0.4 s (0.03, 0.07, 0.10, 0.20, 0.30, 0.40 s, each reached in 1 f and held 1-2) under ~1870 px perspective, scale 0.79 -> 0.95, visible side thickness 0.05 W -> 0.01 W early, then a mild drift. All screen UI is one perspective plane. Headline BEHIND the device, a large sparkle IN FRONT of its corner; no drop shadow.

**9.2 Without 3D, fake depth with stepped 2D camera jumps** (jumps at 4, 6, 7 f, held 2 f each, a gentle enlarge to ~1.8x, a dive in held steps 3, 2, 2, 7 f long) plus a separate parallax star layer drifting ~0.07 H per frame; or keep the phone flat and rim-lit (a 2-4 px accent edge) and move the camera: cut in at 0.9 W with the lower half out of frame, pan, whip, zoom.

**9.3 With no pointer, use an eye carrier**: a shaded 0.04 W bead riding the device rim during the camera move, growing x1.5-2.2 per 3 f into the next scene, finally a disk 17x larger that becomes the new (white) ground. Light/dark flips come from a growing object, never an opacity flash.

**9.4 A window that must "land" then give way to titles**: open from a 0.10 W slit with top and bottom fixed and contents cropped, never stretched; hold, then +0.22 W in ONE frame; panel and gallery rise on two slightly different tracks (16 px smear); a logo disc docks 0.10 -> 0.04 W with 20 px smear at peak; then tip the window back over ~34 f (top 0.11 -> 0.46 H, sides splay, lower half off-frame) and drift ~4 px for 2 s as a plinth under the headline. End on an accelerating roll to -76 deg (22/18 px smear) with no settle.

**9.5 A phone or notification that must be rebuilt** (the real UI cannot be captured): use `runtime/native-ui/` (`NativeUI.phone`, `lockScreen`, `notification`, `banner`, `list`, `tabBar`, `appScreen`; `NativeUI.arrive` for the roll-up and `NativeUI.macro` for the camera push that makes it readable; API in `runtime/README.md` "Phone UI", reference `examples/phone/index.html`); a physically rendered device is `M.hero3d` with `kind: 'phone'` (README "3D"). A real screenshot always wins over a rebuild.

## 10. Dense scrolls and logs

**10.1 A long chat or log proving volume: start fully populated and already moving**, one group y, no blur: ~6 px/frame early accelerating continuously to ~250 px/frame (0.35 H per frame) over ~55 f (1.84 s). The first 0.4 s moves only ~0.07 H. Let the viewport run EMPTY after the last block; do not fill it. Decelerate over ~9 f onto a short, large, readable list (8 lines at y 0.14-0.45) and hold it still 0.8 s (24 f). New system events step in whole, then ride the scroll.

**10.2 Content passing too fast to read: blocks of distinct silhouette** (table card, one tall red/green diff card ~0.49 H, green chips) at 9-14 px text; keep ONE landmark.

**10.3 Wipe between UI scenes with a feathered mask** (0.31-0.42 of the axis, 0.56-0.6 s) painted in the NEXT scene's ground, starting 0.1-0.2 s before the voice line ends; enter the next hero (6 px blur) 0.1 s before the wipe completes; rotate directions R -> L, B -> T. Hard cut only when the incoming scene is empty or a single UI frame.

## 11. Counters inside UI

Full counter mechanics (step sequences, hero-number arrivals) live in type.md section 8 and `type-detail/counters-evidence.md`; this section states them in UI form.

**11.1 A control moving numbers: drive several numbers off one handle**, updating EVERY frame on `M.ease.softInOut` with no overshoot ($60 -> $193 limit, 161 -> 493 amount, 69 -> 100%, profit $9.6k -> $32.1k in ~50 f at 60 fps, all in the same ~0.83 s as a 1.69x -> 1.0 zoom).

**11.2 Numbers that feel real: end product fields on un-round values** ($194.67, 522.14, 119, 112/500); end hero claims on round values (100.00, 10%). Skip values (a 2,3,4,6,7,8,9,10 percent sequence omits 5), hold 1-3 f per value, step sizes decaying toward ~0.07 so it lands rather than stops (15-23 steps in 0.5-0.9 s). Never tween digits.

**11.3 A counter as finale: decelerate** (about 3 pts/frame at 60 fps to 0.5), park on 99 for ~5 f, land 100 with no flash and keep scaling the whole card (0.43 -> 0.89 W) through the last frame. For a hero number, defocus only its edge glyphs (~12 px on "$" and the last digit) while the centre stays sharp.

**11.4 A timecode or scrubber on screen: let it creep sub-pixel** (never tick), so a 0.6 s hold stays alive.

## 12. Demo beat recipes

Each is a mechanic, not a film; swap content and scale, and choose the film shape first (section 0.5). Full frame timelines live in `ui-demo-detail/recipes.md`.

| Recipe | Beat | Length | Use only when | Evidence |
|---|---|---|---|---|
| A | prompt -> send -> agent result | ~205 f, 6.8 s | the product is typed into | M914, M919, M969 |
| B | toggle -> cascade -> claim | ~175 f, 5.8 s | one switch propagates to a list, then a claim | M933, M935 |
| C | drag -> drop -> output cascade -> headline | ~135 f, 4.5 s | items are dragged in and outputs cascade out | M918, M931 |
| D | checklist -> reveal | ~165 f, 5.5 s | work completes row by row, then the product is revealed | M913 |
| E | select from carousel -> commit into a form | ~270 f, 9 s; two clips | a choice is picked from a row and committed into a form | M942, M943 |

## 13. Slop tells for this topic

The slop tells for this topic live in `ui-demo-detail/slop-tells.md` — each row restates one rule above as the AI default to avoid. Open it with `muse.read` when reviewing a render for UI-demo slop.

## Detail Files

- `ui-demo-detail/mechanics-evidence.md` — the full measured numbers behind sections 1-11 (per-film values, secondary timings and variants for framing, cursor, click, typing, toggles, drag, cards, agent beats, phone, scrolls and counters). Open with `muse.read` when you need an exact value to copy.
- `ui-demo-detail/recipes.md` — the full frame timelines for Recipes A-E (section 12): prompt -> send -> agent result, toggle -> cascade -> claim, drag -> drop -> output cascade -> headline, checklist -> reveal, and select from carousel -> commit into a form, with every frame step. Open with `muse.read` when you need the exact frame timeline to copy.
- `ui-demo-detail/slop-tells.md` — the AI-default vs pro-decision checklist for UI demos (section 13), 28 rows. Open with `muse.read` when reviewing a film for UI-demo slop.
