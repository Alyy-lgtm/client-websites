# Slop: the review file

See also: judgment.md (what good is, with the conditions), idea.md (finding the idea;
cover-the-logo), world.md (grounds, light, surfaces: the cure for flat swatches), motion.md,
type.md, layout.md (section 0: page chrome), ui-demo.md, transitions.md, close.md (the
numbers behind each fix); director.md (what to change when a beat fails; the storyboard
checks); sound-sync.md (section 6a: sound has an arc); tools.md (which script computes
which gate).

Slop is not a style. It is what comes out when no decision was made. This file is used in
three places: **Part 0 runs on your PLAN**, before you build (the twelve default reaches
and the house style, as questions you ask of your own choices); **Part 1 is a lookup** of
what an AI does by default against what a working motion designer decides instead, grouped
by topic, plus **Part 1b**, the conditions under which each "tell" is actually right;
**Part 2 runs on your RENDER** (an honest way of seeing, six gates G0-G5 computed by scripts
where possible, and a checklist); **Part 3** ranks the six fixes that matter most.

Times are at 30 fps with seconds in brackets; sizes are % of frame height H or width W;
evidence is cited as moment IDs (M913-M974) or as N1-N25, the ranked page/template patterns
of Part 1.

How to run it: build a draft, run the scripts (`render.mjs` writes `<out>.mp4.events.json`;
`look.py` uses it for exact cut frames and prints G0, G2, G3, the audio audit and the motion
note; `lint.mjs` computes G5), look at the sheet, work Part 2 top to bottom marking each
item PASS / FAIL / JUSTIFIED (a justified fail names the film-level decision that allows
it; gates are never justified), fix the three highest-impact FAILs in Part 3 order, re-render
and re-check once more. Two passes is the budget; do not polish past that. Never certify
your own film as good: the NOTE.md says what you looked at and quotes the numbers.

---

## Never ship

A film that contains any of these is not finished. Delete the element; do not justify it.
(This list mirrors the "Never ship" block in SKILL.md; if they ever differ, SKILL.md wins.)

1. **Page chrome / HUD:** a brand or film name in a corner, tracked-caps labels, counters
   ("02 / SPEAK", "01 - THE WAIT"), timecodes, BPM/FPS/resolution text, progress bars,
   corner brackets, scene labels over a shot (N1, N2, N13, N21; gate G5; layout.md section 0).
2. **Deck layouts:** a held left-aligned headline block, a kicker above a headline, a title
   then content, header/body/footer, "headline left, device right" (N3).
3. **Generic web-component UI:** a rounded card with a status dot and "label - value", a
   "Good morning" card, three-circle toolbars with a send arrow, zinc greys, skeleton bars;
   invented names or numbers where the capture has real ones (N5, N17).
4. **The name's first association** as the idea (N19).
5. **Invented stats and proof**, stat walls, a stat slide (a centred big number over a small
   label), on-screen disclaimers (N7, N17).
6. **Slogan copy:** triplets of one-word sentences, "Not just X. It's Y.", "Unlock",
   "Meet X", "the future of" (type.md section 0.3).
7. **The house style as a default:** a giant cropped word, texture in the letters, a colour
   flood or circle wipe between beats, a dot that becomes the logo, a lockup built from the
   motif, a transformation chain, a headline typed with a caret (N9, N12, N15; Part 0).
8. **Flat swatch grounds per scene, or a small card on a void** (a 0.3 W object for a 1 s read
   on empty ground) (N4, N5).
9. **A pinned object**: a pill or dock at the same coordinates through three or more shots (N8).
10. **A web-footer ending:** logo + tagline + button + URL, or any end card held past 1.4 s
    (N14; gate G3).
11. **Self-certification:** no `NOTE.md`, gates claimed without script numbers, "justified"
    fails (N25).
12. **A film you did not look at.** A 15 s black render was once certified "VERIFIED / CLEAN".

Slide test (30 seconds, on `look/sheet.jpg`): cover all the text with your hand. If more than
half the frames are "a flat colour with a card or a block on it", it is a deck. Fix the
picture, not the type.

---

## Part 0. The default mind (run on the PLAN)

The root of every default below is the same: **no decision about what this one film is for.**
None of them is banned. Each is fine *if you chose it for a reason you can say in one
sentence about this brand*. What is not fine is arriving there by default. Run this on the
storyboard before you write code (director.md section 7, check 11), and again on the render.

### The twelve reaches

1. **Making a page instead of staging a picture.** Left headline + grey sub-line + phone on
   the right held while the words change; a centred title + subtitle; a heading over a chart
   for every beat; a row of icon tiles. The frame stays put and content is swapped into slots,
   so time becomes pagination. *Ask: would this frame work as a slide or a website hero?
   Then it is a page.*
2. **Showing everything.** Every feature from the brief gets a beat of equal weight; nothing
   is *the* thing. *Ask: what is the one true thing? Which features did I leave out on purpose?*
3. **States instead of events.** Things fade or rise in and hold; the plan describes end
   states ("a phone showing the toggle"). *Ask: does my plan say what happens (what moves,
   what it causes), or only what is shown?*
4. **Premium pastiche.** Near-black ground, radial glow, a gold or coral spark, lens flare,
   one serif-italic word in a sans line, tracked small caps. Six of ten AI films sat on
   near-black; under a third of the designer films did and almost half were bright. *Ask: is
   the ground dark because the brand is dark, or because dark feels expensive?*
5. **Production metadata as decoration.** HUD corners, "BAR 1/8 - 120 BPM", "FILM 01",
   "01 / 04", version numbers, on-screen disclaimers. The look of a design tool mistaken for
   design. *Ask: does the viewer need this text? (They do not need your storyboard.)*
6. **Filling holes with invented proof.** Stat walls, counters to unsourced numbers, grey
   skeleton bars as UI, a redrawn logo, emoji as icons, vibe-coded cards. *Ask: is anything
   on screen invented to look real? Did I open `screens/` and `media/` first?*
7. **The first association of the name.** A name that sounds like stars gets stars; "launch"
   gets a rocket; security gets a shield. *Ask: what was my first idea? Did I write it down
   and look past it (idea.md)?*
8. **Effects standing in for quality.** A new technique every beat (morph, particle cube,
   ribbon, circular text, glitch, 3D bars, orbit rings): showing you *can*. *Ask: is this
   effect here because the idea needs it, or to show effort?*
9. **A script with illustrations.** Words first, a picture under each sentence. (The copy is
   often the best part of an AI film: keep the writer.) *Ask: does the picture have its own
   job, or does it illustrate each noun?*
10. **Sound as wallpaper.** A fixed-tempo loop at a flat level, an onset every half second
    for 15 s, no silence, no build, no hit on the turn; or silence by default. *Ask: where is
    the first big sound or silence, and what visible event is it tied to (sound-sync.md
    section 6a)?*
11. **The ending as a web footer.** Logo + tagline + CTA pill + URL held for seconds, as
    conversion furniture rather than the last beat of the story. *Ask: did the logo arrive by
    cause? Is the ending smaller than the climax? Is it 0.6-1.4 s?*
12. **Minimalism as a hiding place.** A small UI element on a black void, a lone line, long
    holds, a logo alone for four seconds: it looks restrained, but nothing was risked, built
    or crafted. The user has rejected it directly ("it should have more stuff than this").
    *Ask: is more than a third of the film nearly still? Is any frame mostly empty ground
    with something small on it, and is that emptiness doing a job (a breath before a payoff)
    or is it undesigned? Where is the frame someone would screenshot?*

### The second-order default: the "designed" house style

Told "do not make slides, be bold", a model overcorrects into a different default that is just
as recognisable: a giant word cropped off the frame edge, in every film; the repeated-word
marquee band; texture, video or gradient filling the letters; a colour flood or circle wipe
between every beat; a small dot or shape that becomes the logo's dot, "o" or full stop; a
lockup built from the motif of the film (found in all of 21 generated directions); a text
strip sandwiched between rows of texture; everything moving all the time, holds forbidden,
giant type everywhere so giant means nothing; every film a chain of "X becomes Y becomes the
logo" (18 of 22 idea lines). Eight brands made this way read as one designer's reel in eight
colourways. Each of these moves is legitimate when it *is* the idea for this brand. As proof
of effort, it is the new slop. This skill's own defaults can feed it: law 7 (arrival from
oversize), the carrier object and the built-from-parts logo (director.md section 4, close.md
C2/C3/C5) are *options*, not the house style.

### Notice-it questions (the plan check)

- Which of my choices did I *decide*, and which did I *reach for*? (Film shape, ground,
  type, ending, sound, transitions: one sentence each.)
- With the logo and colours swapped, is this the same film I would make for a competitor?
  (Cover the logo.)
- What is the first idea I had? Did I look past it?
- Am I showing everything? What is the one thing?
- Is anything on screen invented to look real?
- Is the ground dark because the brand is dark, or because dark feels premium?
- Is this a transformation chain because that is the best film, or because it is the film
  I always make?
- Is it sparse because the idea wants silence, or because I did not build the world? Where
  is the frame someone would screenshot?
- With the text covered, does every beat still show a picture?

### Mechanical compliance

A checklist can be satisfied by a film that does not exist, and a banned stat card renamed
as a "slot-swap move" is still a stat card. So the gates below are computed on the render by
scripts the agent does not edit, the numbers are quoted in NOTE.md, and everything else is
a question you answer in plain words. A passing gate is a floor, not a verdict.

---

## Part 1. Master table: AI default vs pro decision

### Page, template and house style: the 25 ranked patterns (N1-N25)

Ranked by how hard the user rejects each ("header, footer, text on left side... like slides"
is the strongest dislike), then by how often it appears in the evidence (three rejected AI
films, a v1 test film of this skill, and the earlier A/B tests). Ranks 9, 22, 23 and 24 are
merged into existing rows (T2, M4, M5/G4, X1). `scripts/lint.mjs` computes the page-chrome
and deck items (gate G5). Full tests and pro alternatives: `slop-patterns.md`.

| ID | Pattern | Pro alternative |
|---|---|---|
| N1 | Corner chrome: tracked-caps brand/film name, counter, timecode, BPM/FPS/resolution, corner brackets | Nothing. The frame is the claim, the product, the logo once (layout.md section 0) |
| N2 | Chapter or scene counter: "02 / SPEAK", "01 - THE WAIT", a progress hairline | A ground change plus a carried object, never a label |
| N3 | Deck layout: left-aligned headline with sub-line, kicker above headline, title top-left with content below | One centred line at y .52-.54, or a split phrase whose far half is an object (layout.md R1.1, R1.4) |
| N4 | Flat swatch ground per scene (cream, ink, lavender, green plateaus) | A surface from the capture per act; flat only for a flood or dive under 1 s |
| N5 | Generic UI card as the proof (white rounded card, three-circle toolbar, send arrow; "Good morning" card) | A magnified fragment of the *captured* UI: real icon, sender, time, sentence, cropped by the frame edge (brand.md section 3; layout.md R5.1) |
| N6 | Feature tour: card + caption x N, equal beats, caption at the same y every time | One proof, one object per frame; beats of unequal length that shorten then linger |
| N7 | Stat slide / stat wall: centred big number + small label; "12,000+"; "88%" | The number is the claim only inside a physical beat (a counter tied to the control that causes it, M9); otherwise cut the number and show the thing |
| N8 | Pinned element: a pill, dock or caption at identical coordinates through 3+ shots | A carrier that moves, scales or changes role at every seam; if it must sit, it sits for one beat |
| N10 | Technique showreel: a new effect per beat, no motif | One idea and only the effects it needs; a carried motif if the shape is a chain |
| N11 | Premium pastiche: near-black ground, ember/gold glow, vignette, lens flare | Flat shapes; a halo only at an event (K3); a ground that is the brand's real surface; light with a source |
| N12 | Serif-italic accent word inside a sans line ("in *your voice*", "*faster*") | One family; scale carries emphasis (T3, T9). A serif only if it is the brand's heading face, then used everywhere in that role (type.md section 1) |
| N13 | Tracked-caps tagline ("MOTION DESIGNER", "A NEW MODEL FROM...") | No tagline (E6, H5) |
| N14 | End card = logo + tagline + CTA pill + URL | The name on the voice or one hard slam, 0.6-1.4 s hold, mid-motion (close.md R2.0; E2-E6) |
| N15 | Giant single word as a slide ("WAITING", "Hope.", "EVERY FRAME") | Spend scale once and give the word a surface or a physical cause (type.md 3.3; layout.md R9.6) |
| N16 | 3D tilt / 3D chart / orbits around a flat card | A cropped, held-pose device (U11), a stepped 2D camera, or real 3D when the idea is physical |
| N17 | Invented proof / placeholder UI when real assets exist ("12,000+ creators") | Captured copy and screens; invented items declared in NOTE.md |
| N18 | Brand = hex + font only: the capture's photos, signature graphic and real UI unused (a v1 test film used 0 of 9) | Build the ground and the proof from the capture |
| N19 | Name-literal idea (a name that means fire gets an orange glow; a name that sounds like stars gets stars) | One true feature or user moment from the inventory (brand.md section 0.5; idea.md) |
| N20 | Ghost decoratives: giant words at 3-9% opacity, hairline rules, grid patterns, grain as "depth" | None. Texture only as a surface from the capture, or hard squares born in place (M12) |
| N21 | Label chips naming the scene ("Messages", "Mail", "Editor") | The UI shows which app it is (real icon, layout), no caption |
| N25 | Metronome sound + self-certification: a flat loop on a printed BPM; a README that says "VERIFIED"; a lint that says CLEAN on an empty film | One to three hand-synced hits and designed silence; a mandatory NOTE.md that quotes the script numbers |

### Topic tables: the deciding numbers

Full rows with evidence IDs: `slop-topic-tables.md`. What follows is the rule each topic
turns on.

- **Sound (S1-S5).** Sections shaped around the edit; the arrangement changes at the turn;
  music pulled down 6-10 dB while the viewer reads. One to three hand-picked hits (the
  click, the name, the turn), never a hit on every cut and word. The first big sound is
  tied to something visible, with 8-15 dB cleared before the biggest move. The score covers
  the whole cut with no silent tail. A swell over a real result is optional; silence is a
  valid, decided choice for muted social.
- **Type (T1-T12).** Whole words land on one frame, from a 0.03-0.24 H offset with 3-6 px
  blur clearing in 4-8 f, 2-5 f apart on the speech rhythm; never an opacity fade, never
  letter-by-letter typing with a caret (T2/N9: a narrative reason is not an exception, and
  a justified exception is still a fail; typing belongs only in the product's own input
  field). Weight 400-550, bold only on a wordmark (<= 600) or one headline word; tracking
  -1.5% to -5% em; charcoal ink (#383837, #575756), pure black only on the hero figure or
  wordmark; one family, the brand's own. Headlines >= 7% H, hero figures 22-29% H, thesis
  word 33% H. The phrase drifts ~7% W over 1.1 s and accelerates 2x in the last 2 f before
  a cut; survivors never re-centre. Key words act out their meaning; highlights are
  hard-cut selection boxes (4-5 f) or a hand-drawn loop on a 12 fps clock, never both. A hero
  number arrives once, decelerating from oversize (0.33 H, 0.91 W) with blur 0 -> 18 px.
- **Motion (M1-M13).** A curve per role, never one global ease: entrances `softLand` /
  `snapSettle` (60-72% of travel in the first 4-5 f, then a 0.4-0.6 s tail), exits `accelExit`
  over 6-13 f, counters stepped per frame, typing stepped, drift `cruise`. No overshoot
  except small late `popOver` leans and one visible spring payoff per film (+4-6%). Scale
  in place (0 -> 1.12 -> 1.0, one frame apart) instead of flying in from off-screen. Uneven
  stagger gaps (3,2,2,2,2,2), never uniform 0.1 s (M4/N22). No dead frame: one living thing
  on every held frame (drift 1.1-1.5 px/f, dot grid 0.02 W over 2.9 s, shimmer, scrubber
  creep); true holds only after a payoff, 0.5-1.0 s; a designed breath (0.6-1.5 s, stated
  reason) before a payoff is fine (M5/N23). One blur grammar per film: crisp-step OR smear
  along the travel vector on frames 0-1 only (3 -> 65 px). Each object is its own body with
  its own path; states change by a one-frame hard switch into ~90%, then a 3-10% ease-out
  settle over 7-14 f. Count-ups step one value per frame, decaying toward ~0.07; a logo
  scales DOWN from oversize (0.28 -> 0.10 W) or is built from parts; the last word or event
  slows for emphasis. Exits are new, faster motion overlapping the next entrance by ~2 f.
- **Camera (C1-C6).** One-frame snap (ratio 0.56-0.77) plus a 9-18 f tail, not a smooth
  ease-out zoom; scale changes are hard cuts in one frame, paired with a content jump.
  Crop one UI object at 1.4-4.4x; the window is the camera; reveal by pull-back. The camera
  never settles: parallax 2-2.4x between layers, two-phase pans. Backdrop blur 4 px readable,
  7-15 px for non-hero panels, capped ~11 px behind a headline, headline unblurred. One
  camera group; type is never zoomed on its own track.
- **Transitions (X1-X8).** Hard cut, mid-motion, with a matched object; no opacity
  crossfade between scenes (X1/N24) and no white flash or black dip — instead a growing
  object (0.04 W bead -> disk), a 4-frame flat-grey dip carrying the action, or a feathered
  wipe (0.31-0.42 of the axis, 0.56-0.6 s) in the next ground. The next scene's first frame
  is already moving (105-280 px on frame 1, blurred, mid-zoom) along the previous vector.
  Carry one object, pose, string, ground or caret across (same position within ~0.03). The
  new object rises and occludes (62% of travel in 4 f) instead of the old one fading out.
  Ground colour changes by one continuous track (0.5-0.7 s, timed to the leaving object) or
  by hard plateaus of 0.3-0.4 s with a 1-frame gap. Cut on a constant beat (10 f = 0.333 s)
  or on peak velocity.
- **UI and cursor (U1-U12).** A custom cursor, one family per film, arrow-only or pose-swap
  (1 frame), never mixed; it enters 1.5-5x oversized, scaling about the tip, ~60% in frame
  1, over 0.5-0.9 s; its path curves, arcs dipping 0.23 H, 2-frame steps decaying x0.72.
  It parks 2-15 f, the zoom finishes, then it presses: 2 f to 0.71-0.9, the target squashes
  0.63-0.81 one frame later, a hard colour step, no ripple ring. Typing has an authored
  cadence with pauses after spaces and a solid caret; rate by viewer task (21-24 vs
  84 chars/s). A toggle is two frames: knob, pale frame, colour. A cascade is 2-3 f per
  item, uneven gaps, <= 0.6 s total. No spinner and "Loading...": per-word blur-in status,
  two shimmer passes, wipe, a check drawn on. The newest card is inserted at the top blank,
  then filled. A phone is cropped in six held poses with visible thickness, headline behind,
  sparkle in front — never tilted 15 deg with a drop shadow. The cursor lives on its own
  top layer at its own scale (1.5x when the UI is 2.33x).
- **Colour (K1-K6).** One hue, one meaning ("machine acting" or "arriving"), plus at most
  one signal colour (green = done); never both on one object. Arrival tints decay to ink
  within 1-6 f (24 fps) or 0.28 s. No glows, nebulae, particles or gradient cards as
  wallpaper; a halo only at an event (peak 35 px @40%, decays ~0.3 s). Light with a physical
  source belongs to the world (world.md). Dark-to-light flips happen by a growing object, a
  hard cut at an act boundary, or a hard plateau sequence (white, teal, cyan, white at
  0.3-0.4 s each). A surface per act, flipping at act boundaries by a carried object or hard
  cut; surface greys stay neutral; flat colour only for a flood under 1 s. Monochrome until
  the payoff; colour used once as an event.
- **Endings (E1-E6).** Cut mid-motion; the last 0.2 s accelerates and the last frame is
  visible and moving — never a fade to black. The logo is built from parts, shrinks
  continuously, or slams from 3.5x; the resolved hold is 0.6-1.4 s with something alive
  (sway +-1% W). No tagline under the logo; the mark begins at 1.5-1.9x and settles over
  2.5 s. End at maximum compression / before the release, 0.11 s after arrival, or on a
  one-frame new element the next shot inherits.
- **Timing (Tm1-Tm5).** Beats shorten, then the last lingers (1.3 / 1.07 / 0.70 / 0.43 s,
  then a 0.6 s title). Word onsets land on spoken words, gaps 3-5 f accelerating or
  5,5,3,3; a 4-word phrase assembles in 0.7 s then holds 0.5 s (~1.2 s per ~20 characters).
  One clock per moment: 12 fps for drawn items under a 24 fps camera, or 2-frame holds
  across everything. Reading hold 0.5-1.2 s; payoff hold 0.8-1.0 s; single number 0.5-1.2 s;
  a designed breath 0.6-1.5 s before a payoff; nothing else holds. After a click or send:
  3 empty frames, then the next element sweeps in along the same vector.

---

## Part 1b. Works when: the conditions behind the "tells"

Taste is conditional. Nearly everything above that generic AI films overuse was also used well
somewhere, under a condition (judgment.md has the full argument). Where a row says "never",
there is no condition.

| Usually a tell | Works when |
|---|---|
| Typewriter text with a caret | The product *is* something you type into and the typing is inside its own input field, or the caret becomes something (a divider, the logo's letter, the UI). Never a film headline (type.md section 0.4), never as the reveal style of every line |
| Centred still end card | It follows sustained motion, echoes the opening, and the logo arrived by cause rather than by fade; held 0.6-1.4 s |
| Soft gradient / glow orb | It is the brand's own material, a named object with a job, or one light source that changes with the mood; never wallpaper under every scene |
| Serif in a sans film | It is the brand's own heading face (then use it everywhere in that role), or a deliberate second voice used rarely and large, or it quotes a partner's real typography; never a lone italic accent word |
| Dissolve / blur transition; "almost nothing fades" | The blur copies a real gesture (focus pull, scroll, whip) with a direction; the dissolve *is* the meaning (privacy, forgetting); the brand voice is calm and reassuring; a single object fades (one headline line, the last phrase). Never as the join between every scene |
| Hard colour flips | The colour change is the story beat and one element carries across the cut; the grounds are surfaces, not swatches (N4) |
| Slide grammar (centred line, flat field, cuts) | It is paced to a voice at speech rate, the type never moves position, and a second visual voice adds wit (a cursor, an object). Never as a page: no label, counter, sub-line or kicker |
| Mostly empty frame, tiny text | There is exactly one subject, something leads the eye (a cursor, a voice, eyes), the emptiness does a job (a breath before a payoff, isolation after a matched cut), it lasts under about 1.5 s, and it is not at phone size |
| A number counting up | The number is the real offer, its size is the point, and it is tied to the control that causes it (type.md section 8); a proof-texture number appears whole, with no count-up |
| Ending in motion (and "never a calm end") | Default for energetic brands. About 22 of 51 human films end calmly: a quiet brand, after sustained motion, with the mark already arrived |
| Template moves | Deliberate quotation (satire), where bland visuals against loaded copy is the joke |
| Low frame rate, no blur | Used consistently as a chosen texture (an on-twos film) |
| Monospace headline | It is doing a job (reads like a bill or a log) and gives way to the brand font when the product arrives |
| A giant cropped word or a giant first word | The idea wants that word to be huge, it arrives once with a cause (a camera pan across it, a surface), and scale is not spent again; not as an opening in every film |
| A dot that becomes the logo; a lockup built from the motif; a transformation chain | It *is* this brand's idea (its own mark really is that shape) and each link is true; otherwise the logo arrives by cause |
| A held frame ("no dead frame") | A designed breath of 0.6-1.5 s with a stated reason, immediately before a payoff or after a matched cut, with one living thing on it |
| A carrier object | The film shape is a chain of handoffs; it moves, scales or changes role at every seam |
| 3D / tilted flat UI | The idea is physical (an object that has mass, catches light, or that the brand makes), or a cropped held-pose device; never a tilted card as "depth" |
| Page chrome (labels, counters, timecodes, headers, footers, kickers) | **Never.** There is no condition (gate G5) |

---

## Part 2. Frame-review checklist: look honestly, then run the gates

### How to see (do this first, before any checklist)

1. **Is there actually a film in this file?** (G0.) Non-blank, the picture moves, the length
   is what you planned, audio is present if planned. The script prints the numbers; read them.
2. **Is there one frame worth a screenshot?** If you cannot point to it, the hero moment
   (director.md section 4 item 9) is missing.
3. **Describe every sheet frame in one sentence** (what is on screen, what is the hero, and
   would it pass as a slide or a web page?). Write the sentences down; they go in NOTE.md.
   A frame you cannot describe in one sentence has no hero; a sentence that starts "a card
   on a flat colour" is a deck frame.
4. **Four looks at the same footage.** *Thumbnail:* the sheet at thumbnail size — can you
   read the claim? *Cover:* cover the logo (is it another brand's film?), then cover the
   text (does each frame still show a picture?). *Mid-change:* `mid.jpg` and `strips.jpg` —
   two half-states blended? A blank frame? A beat that settled before the cut? *Real speed:*
   watch it once at speed — reading time, the hold before the payoff, where the film
   breathes and where it drags.
5. **Fix in this order:** anything untrue or broken; the idea and what the viewer must
   understand; the connections between beats; hierarchy and scale; timing; surface and
   finish; sound polish. Do not tune easing curves while the idea is unclear.
6. **Never certify your own film as good.** NOTE.md lists what you checked and quotes the
   script numbers; it does not say "verified".

### 0. Gates G0-G5 (run first; each is a pass/fail, a FAIL is fixed, never JUSTIFIED away)

`look.py` prints G0, G2 and G3 in its GATES block (also `look/gates.json`; `--strict` exits 3
on any FAIL); `lint.mjs` prints G5; G1 and G4 have no script, so judge them on the sheet and
stills and say so in NOTE.md; never estimate a number. Same table in SKILL.md and `tools.md`.

| Gate | Pass when | Computed by | Where to look / fix |
|---|---|---|---|
| **G0** Render exists | The file is non-blank, the picture moves, its length matches the plan, audio is present when planned (and the score covers the whole cut: no silent tail) | `look.py --expect S --expect-audio` (GATES block + audio audit) | If it fails there is no film to review: fix the render first |
| **G1** Proof readable | The one readable UI object has text >= 0.04 H and the fragment fills >= 0.55 W (or is deliberately cropped by the frame edge), lit and sitting in a world, magnified by the camera. A small card (~0.3 W, text ~0.03 H) floating in an empty ground FAILS unless it is a deliberate wide establishing shot under 1 s before a push-in | By eye on `look/sheet.jpg` and the stills, with your own numbers (measure the card width and the height of the smallest line you need); no script computes it | The proof beat's stills at thumbnail size: can you read the text? Fix: push in with the camera, crop to the frame edge, or cut the text. Never answer "it is brand-true to the capture" |
| **G2** No empty frame | Every frame has content; the only allowed blank is <= 3 frames inside a dive or zoom-through | `look.py` (empty-frame check) | `mid.jpg`, `strips.jpg`, stills at cut-3..cut+3 and after every dive: ~0.2 s of plain ground between a dive and the next scene FAILS. Fix: put the next scene's first object on screen before the dive ends; overlap entrance and exit by ~2 f |
| **G3** End card short | End hold (the picture unchanged at the end, lockup landed -> last frame) <= 1.4 s, i.e. a resolved hold of 0.6-1.4 s (under 0.6 s is a NOTE: it ends mid-motion, fine when intended); CTA beat <= 25 % of the film | `look.py` (G3 line: end hold against `--hold-warn 1.4`; final shot = last cut to end, as the CTA share) | Cut the hold; if the film is too short add a proof beat, never logo time. A slow contraction does not make a long hold acceptable |
| **G4** One hero per frame | Two panels in one frame only if one is >= 2x the other's area or the camera moves between them; otherwise one object per frame | By eye on the sheet (count the panels in every proof frame and compare areas); no script computes it | Cut or move the camera between the objects; shrink the second to a supporting texture |
| **G5** No page chrome | No corner or edge labels (C1), tracked-caps labels (C2), "0N /" counters (C3), timecodes/metadata (C4), header/footer bars (C6), kicker above a headline (C7), left-aligned headline block at x < 0.2 with right-side media (D1), progress bars (P1), letter-typed headlines (T1), vibe-coded UI cards (V1-V5); C5, V3 and V4 are warnings (layout.md section 0) | `lint.mjs <index.html>` (`GATE G5: FAIL` = exit 1; text inside UI surfaces is exempt from the chrome rules) | The report lists each hit with time and selector. Delete the element; never "justify" it. Also check the outer 12% band of every sheet frame by eye: the lint cannot see text baked into images or canvas |

### 0b. Notice-it checks on the picture (questions, not gates; answer each in a sentence)

Full W1-W9 table: `slop-checklist.md`. In short: W1 is it a slide (text covered, every frame
still a picture; at most 3 flat grounds); W2 the ground is made of something (each act's
ground names its source); W3 the proof has identity (real icon, sender, time, sentence);
W4 the capture is used (all unused is a FAIL of the capture); W5 it could not be another
brand's film (swap the logo and colours: the film stops working); W6 one screenshot-worthy
frame is named; W7 each Part 0 item is absent or justified in one sentence; W8 emptiness
does a job (a breath before a payoff or isolation after a matched cut, under ~1.5 s); W9
the film breathes (`look.py` motion note: mean luma motion near the human band, median 6.8,
IQR 4.4-9.8; above ~10, is there a breath anywhere? below ~3, does the film exist?).

### The checks (A-J)

Work them top to bottom, marking each PASS / FAIL / JUSTIFIED. Full pass conditions, where
to look and fixes: `slop-checklist.md`.

- **A. Cuts and transitions (A1-A7):** no crossfade; cuts land mid-motion (>= 0.01 W);
  the first frame after a cut already moves (>= 0.02 W or blurred); beats share an object
  or pose across the cut; no white flash or black dip; <= 3 empty frames at a cut; the
  ground changes by a timed track or a hard plateau.
- **B. Motion and stillness (B1-B7):** no still stretch > 18 f outside a payoff hold or a
  designed breath; at most one visible spring per film; entrances decelerate, exits
  accelerate; at least four distinct curve roles; staggers uneven, largest gap before the
  key word; one blur/smear grammar; one step rate per moment.
- **C. Type (C1-C8):** weight <= 550 (<= 650 on one headline word, wordmark <= 600); no
  letter-typed headlines; no opacity-only entrances; headlines >= 7% H (UI text >= 4% H,
  annotation >= 1.3% H); survivors never re-centre; display tracking -1.5% to -5% em;
  charcoal ink; the key word acts out its meaning.
- **D. Colour (D1-D4):** at most one accent hue plus one signal; arrival tints decay to ink
  within 1-6 f; no glow/particles/gradient cards except one halo per event; dark/light
  changes by hard cut, growing object or hard plateaus.
- **E. Camera, density, UI (E1-E6):** no window chrome; largest UI object <= 0.76 W,
  readable one >= 0.55 W; <= 3 focal groups per frame; one camera group; backdrop blur
  <= 11 px behind a headline; frame 0 already populated or moving; the camera drifts on
  every non-payoff frame.
- **F. Cursor and click (F1-F7):** no ripple ring; oversized entry about the tip; curved,
  varying-speed path; a 2-15 f park before the press; one cursor family; cursor on its own
  top layer; authored typing cadence with a solid caret.
- **Cn. Counters and numbers (Cn1-Cn2):** hand-listed values, steps shrinking toward the
  end, product fields ending un-round; a number holds <= 1.2 s, then dissolves or whips.
- **H. Logos and endings (H1-H5):** the first visible logo frame is full opacity and either
  >= 1.5x shrinking or built from parts; the last frame has content and is still moving;
  anything held > 0.6 s has a living element; the film ends at maximum compression or
  before the release; no tagline unless it is the sentence the film is about.
- **I. Rhythm (I1-I3):** beat lengths vary, the last lingers; ~20 characters on screen
  >= 1.2 s in total (assembly plus a hold of at least 0.45 s); a new element every >= 0.3 s
  on average, a major event at most every ~0.8 s.
- **J. Sound (J1-J3):** the score covers the whole cut with no silent tail; the first big
  sound or silence is tied to a named visible event; one to three hand-picked hits, not a
  hit on every cut.

---

## Part 3. The six fixes that matter most

The six gates (Part 2, section 0) come first: the render exists, the proof is big enough to
read, no empty frame, end card 0.6-1.4 s and CTA <= 25 %, one object per frame, no page
chrome. Then, ordered by judged impact on the feel (practice, not measured), do these in order.

**0. Remove the page.** No chrome, no counters, no left headline block, no kicker, no flat
swatch as the picture, no pinned dock, no stat slide, no footer ending. This is what the
user rejected hardest and it is not in the motion data; the corpus films have none of it
(see Never ship). Run `scripts/lint.mjs` (gate G5), then look at the outer 12% of every
sheet frame by eye.

**1. Replace every fade and crossfade with a hard cut on a moving frame, with a carried
object, unless a Part 1b condition holds.** Every film in the study cuts hard (fades appear
only on single objects: the last phrase to black, one line of a headline; calm brands and
meaningful dissolves are the exceptions). Make the last frame of beat N and the first of
beat N+1 share a position, a string, a ground, a caret or a card, and make both frames
mid-motion (object displaced, scaled, or blurred). Check A1-A4. (M914-M974)

**2. Give each role its own curve, and stop overshooting.** One global ease is the loudest
AI signature. Entrances do 60-72% of travel in the first 4-5 f then a 0.4-0.6 s tail; exits
accelerate over 6-13 f (`accelExit`); counters step per frame; typing is stepped; drift is
linear (`cruise`); one visible spring per film (+4-6%). Camera moves are a one-frame snap
plus a tail, not one tween. Check B2-B4, E3. (M913, M914, M929, M920, M948)

**3. Kill every dead frame, and end in motion or on a designed stillness.** A hold is only
allowed after a payoff and only 0.5-1.0 s (the resolved end card 0.6-1.4 s, gate G3), or as
a designed breath of 0.6-1.5 s with a stated reason; everywhere else add drift, shrink,
shimmer, scrubber creep. The film never fades to black by default: the last 0.2 s accelerates
(or a calm brand settles by Part 1b) and the last frame is visible. Check B1, H2, H3, E6.
(M913, M916, M932, M936, M944)

**4. Make type behave like a director set it.** Words arrive whole on the speech rhythm
(3-5 f gaps, a longer gap before the stinger), from an offset with blur clearing, not by
opacity and not letter by letter; the brand's own face at regular weight (400-550) with
tight tracking; hierarchy by scale (7-11% H headlines, 22-29% H figures) not bold; the key
word acts out its meaning; survivors never re-centre; highlights are hard-cut boxes or a
hand-drawn loop. Check C1-C8. (M921, M929, M930, M936, M964, M967)

**5. Spend colour and effects once, and show UI as a fragment with identity and a believable
pointer.** One hue for "arriving/acting", one signal for "done", no glow as wallpaper; UI
cropped to one object under one camera group, built from the capture's real screen, backdrop
blur 4-11 px, a custom oversized cursor that parks then presses, the target squashes
0.63-0.81 one frame later, no ripple. Check D1-D3, E1-E2, F1-F7, W3.
(M913, M914, M919, M931, M956, M959)

---

## Detail Files

- `references/slop-patterns.md` — the full N1-N25 lookup: each pattern with its sheet/source
  test and its pro alternative. Open with `muse.read` when a pattern needs its test.
- `references/slop-topic-tables.md` — the full Part 1 topic tables (Sound S1-S5, Type T1-T12,
  Motion M1-M13, Camera C1-C6, Transitions X1-X8, UI and cursor U1-U12, Colour K1-K6,
  Endings E1-E6, Timing Tm1-Tm5) with evidence IDs. Open with `muse.read` when a topic
  needs its exact numbers.
- `references/slop-checklist.md` — the full Part 2 review inputs, W1-W9 notice-it checks,
  how-to-see steps, and the A-J check tables (cuts, motion, type, colour, camera, cursor,
  counters, logos, rhythm, sound) with pass conditions, where to look, and fixes. Open
  with `muse.read` when running a render review.
