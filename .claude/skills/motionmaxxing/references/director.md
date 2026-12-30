# Director: how a motion designer thinks before animating

See also: judgment.md (what good is, and when each default is right), idea.md (finding the idea; PAGE; metaphor bank), world.md (ground, light, depth, texture, 3D, finish), brand.md (inventory and system decisions from a URL), layout.md, type.md, motion.md, transitions.md, ui-demo.md, close.md (mechanics per topic), sound-sync.md (voice-led timing), slop.md (Part 0 on the plan, Part 2 on the render), tools.md (which script computes which gate).

Read this before opening any editor or writing any code. A film is a short chain of beats. Each beat has a job, the jobs are ordered, and the seams between beats are planned before the beats are. The evidence is the 53 reference moments M913–M974; IDs in brackets point at them. Rules are written WHEN situation, DO decision with numbers, *because* what it buys the viewer. Numbers: frames at 30 fps with seconds in brackets (0.1 s = 3 f); positions as frame fractions (x right, y down); type as % of frame height H, widths as % of W. Source clips run at 24/25/29.97/30/60 fps; all numbers here are converted to 30 fps. Where the reference films disagree, the section names the condition that decides.

**Order of thinking.** The idea comes first (idea.md), then the world and the time (sections 3a, 4), then the beats and seams (sections 1, 2, 5), then the measured numbers (motion.md, type.md, layout.md). The 53 moments are a corpus of short SaaS moments, so every skeleton below is *one* film shape among several (section 3a). Judgment decides WHAT the film is; measured craft decides HOW each beat moves.

---

## 0. Start here: PAGE, script cues, importance budget

Write these three things at the top of `STORYBOARD.md` before any beat. They take about fifteen lines and decide most of what follows.

**PAGE** (one line each):
- **P**roblem: what is true and annoying about the viewer's life that this product changes? (a situation, not a feature)
- **A**udience: who watches, where (muted feed, a launch page, a talk), how long they will give it.
- **G**oal: the one thing the viewer should do, think or repeat afterwards.
- **E**motion: what they should feel at the end that they did not at the start. The emotional change is the payload; the features are the vehicle.

Lock decisions in this order: story, then frames, then style, then copy, then motion. A film styled before its story is a template.

**Script cues.** Read the script (or the claim list) once and mark every number, abstract noun, name and contrast word ("not", "instead", "before / after"). Each marked word gets a visual of its own: a number becomes a physical quantity, an abstract noun becomes an object (idea.md metaphor bank), a name becomes the real mark, a contrast becomes a before/after cut or a swap in place. Not every word goes on screen: the screen shows the one or two words that matter and the picture carries the rest. Test: mute the film and read the picture alone; does it tell the same story?

**Importance budget.** Give every beat (and every line inside it) an importance of 1, 2 or 3. **At most 25% of beats are importance 3.** Importance 3 gets the scale, the camera move, the sound and the hardest work; importance 1 is small and quick. Animating every line as if it were important is the most common AI tell, because then nothing arrives. When two elements fight for attention, delete one before you restyle either. A line with a number: the number is the hero, at least 2x the line's scale.

---

## 1. The four beat roles

The 53 moments split 13 hook, 9 turn, 25 proof, 6 cta. Proof beats are about half of all runtime; that is the point of the film. The full list of all 53 moments, with the mechanic each one uses, is in `director-moments.md`.

| Role | The viewer must come to believe | Length seen (30 f = 1 s) | Typical content | Typical mechanics | Examples |
|---|---|---|---|---|---|
| **hook** | A specific, concrete promise was just made, and the people who made it are competent. | 3.1–6.3 s (93–189 f), median 5.0 s; one 1.05 s identity sting (M973) | 3–6 words assembled one at a time, or one oversized thesis word; a credentials object; a drafting-diagram flash; a scene already in motion at frame 0 | stagger 12/13, text_morph 5, typewriter 5, layout_motion 4 | M921, M930, M936, M937, M947, M953, M962, M964, M967 |
| **turn** | The problem, question or claim just seen has an answer, and its name is this. | 3.5–5.6 s (106–169 f), median 4.6 s | A question or pile of material resolving into a mark and name; a ground flip; a mode switch inside the product; a metaphor beat | stagger 5/9, mask_reveal 4, layout_motion 4, camera_push 3, logo_reveal 2 | M916, M926, M934, M938, M954, M957, M965, M966, M968 |
| **proof** | The claim is operable: a person types, clicks, drags, and the result appears in real-looking UI. | 3.2–7.5 s (95–225 f), median 5.0 s | A cropped UI fragment, a typed request, a cursor, a state change that visibly causes a second change, a number moving, a result | ui_transition 15/25, camera_push 15, layout_motion 12, stagger 7, typewriter 5, cursor_click 4 | M913, M919, M922, M923, M931, M935, M939, M943, M944, M956, M974 |
| **cta** | The next action belongs to me, and this brand is where it ends. | 2.2–6.4 s (65–193 f), median 4.9 s; the two shortest end on the action itself (M949, M959) | A two-phrase offer, an icon, a lockup, a button about to be pressed, a prompt about to be sent | mask_reveal 4/6, stagger 3, logo_reveal 2, typewriter 2, lockup 1 | M920, M929, M932, M946, M949, M959 |

**WHEN** choosing a role for a beat **DO** write the belief sentence first and cut anything on screen that does not serve it **because** the viewer has ~5 s per beat and keeps one idea per beat; the film is a stack of single beliefs (all).

**WHEN** a beat could be either hook or proof (a typed prompt at the start) **DO** call it by what it must make believable: a claim made by type is a hook, a claim made by operation is a proof **because** the role decides the budget: hooks spend on type rhythm, proofs on cause and effect (M914 proof vs M921 hook).

---

## 2. "What does this beat buy?"

**WHEN** about to design any beat **DO** write one sentence in the form *"Buys X: the viewer ..."* before touching layout, and keep it in the storyboard row **because** a beat with no purchase is decoration, and decoration is what makes a film read as a deck of animated slides. Test: delete the beat; if the viewer loses no belief, delete it for real. If the sentence needs the word "and", split the beat or drop one half.

A good sentence names a **viewer state change**, not an effect. Bad: "buys visual interest", "buys a smooth transition". Good: "buys the belief that ..." / "buys the moment where the viewer ...". The reference "why" lines, rewritten generically:

1. **Claim as speech (hook).** Buys reading attention: the viewer parses a claim as it is being assembled, each landing a stated fact (M921, M930, M964, M967).
2. **Perceived labour (proof).** Buys trust: the machine does named, checkable steps one after another, so an instant result feels earned (M913).
3. **Thesis breath (proof between demos).** Buys a graphics-only pause that restates what was just shown and sets the next mechanism (M914).
4. **Second, closer read of evidence (proof).** Buys credibility with zero new copy: magnification of something already accepted proves it is genuinely live (M917).
5. **Authority as a cascade (hook).** Buys the belief that one admin action reaches every item below it: shown as a wave, not stated (M933).
6. **Scale as a countable quantity (turn/proof).** Buys "everyone" or a large count as a lattice or ring the viewer has already counted, not a figure to trust (M934, M956).
7. **Safety as a ledger (proof).** Buys autonomy as a governed log: every change itemised with an undo attached (M940).
8. **Selection as a traceable state change (proof).** Buys no explanation of "what got picked": one continuous object carries the choice from the browse layer back into the form (M943).
9. **Arrival instead of a cut (proof).** Buys the product reveal as something that comes in: a carried object keeps identity across black, and the scale-in stages dense UI before it is read (M944).
10. **Claim ends as a symbol (proof/turn).** Buys a sentence that dissolves into icons the viewer carries away as one object (M958).
11. **Action handed to the viewer (cta).** Buys the click as theirs: the button is lit, the cursor arrives, the film cuts before release (M959, M949).
12. **Craft as a receipt (hook).** Buys "engineered, not decorated" before any word: a two-frame drafting flash registers subliminally (M962).

**WHEN** two beats have the same sentence **DO** merge them or change one's purchase (escalate: a URL becomes a full brief, M919) **because** repetition without escalation reads as padding.

---

## 3. Film architecture

The source films share one skeleton in different clothes: **claim in type, hard cut, the product performing the claim**, then one resolving brand close. Treat **claim -> cut -> proof -> cta as ONE film shape** (the one the corpus happens to contain), not as the structure of every film: section 3a lists the others, and the shape is chosen in idea.md before any beat exists.

Observed patterns:

| Pattern | Shape | Evidence |
|---|---|---|
| Chapters | a claim in type (1.5–3.0 s) then a product phase of equal or longer length; hard cut; the break is a ground change plus a carried object. **Never a number, index, label or counter on screen** (layout.md, Page chrome is never part of the film). The frame holds the claim, the product and the logo once. | M953–M959 |
| Problem, turn, proof, close | promise, diagnosis, accumulation to a brand bumper, then two proofs | M936–M940 |
| Noun, proof, viewer action | name the thing, demonstrate it, hand over the prompt | M947–M949 |
| One data thread | the same trade carried through four clips; the proofs are different views of one object | M921–M924 |
| Ident then system | brand sting then one object demonstrating every parameter | M962–M963 |
| Act structure inside a clip | act one in smaller type, hard cut, act two bigger and in the accent | M967 |

**WHEN** building a film **DO** open on motion at frame 0 (a card already mid-open, a word already half-risen, a log already scrolling) and never open on a logo or an empty frame **because** the first beat should already be carrying momentum (M933, M938, M939).

**WHEN** the hook is type only (a claim, no product yet) **DO** let it run 2–3 s (60–90 f) **because** the voice finishes in about 1.6 s and a longer type-only hold is the emptiest stretch of the film (a test film's 2.8 s type-only hook worked; the stretch with one small word alone on screen was its emptiest). Hooks with product motion keep 3–6 s, which is the range in section 1.

**WHEN** setting beat lengths **DO** keep every beat at 3–7 s (90–210 f) and add beats rather than stretching them for longer films **because** the corpus never holds a beat longer than 7.5 s; the hold lives at the end of a beat, not across it.

### 3a. Film shapes (choose one on purpose, in idea.md)

Write the first idea you have, then find at least two more of *different kinds* from this table. Pick the one that could only be this brand and that you can make well. Cover the logo: if the film could advertise a competitor, it is not an idea yet.

| Shape | What the film is | Works when | Watch out |
|---|---|---|---|
| **Claim -> cut -> proof -> cta** | the corpus skeleton (sections 1–3): claim in type, product performs it, brand lands | the product has one operable action and a sentence that names it | the default; if it is the only shape you considered, you reached for it |
| **Held shot** | one continuous shot (a camera move over one scene) that slowly changes; no cuts | the product is a place or an object with a lot to see | needs a world (world.md); one idea, no tour |
| **Joke with a character** | a small comic situation with a character, the product as the punchline | the brand voice is dry or playful and the joke is specific to its users | the product must still be literal and visible; no puns on the name |
| **UI documentary of one real task** | one real task from start to finish in the real UI, filmed by a camera | the product is operable and the task has stakes (ui-demo.md, case section) | recipes are mechanics, not the film; no feature tour |
| **Typographic essay** | the words are the picture, set in the brand's own voice and type, acting out their meaning (type.md section 0) | the brand is a voice (editorial, tools for writers, finance with a point of view) | a big claim on an empty flat field is the failure mode; the words must do something |
| **Montage of real output** | many real outputs (the things the product makes) in a built rhythm | the product's output is beautiful or varied and real material exists | needs the real material from the capture; never invented thumbnails |
| **Stillness that breaks** | a calm held world, then one event breaks it, then it settles smaller | the brand promise is calm, and the product removes a disturbance | the held part is a designed breath (law 8), not an empty frame |
| **Transformation chain** | X becomes Y becomes Z becomes the logo | rarely: the product is itself a transformation and each link is true | **the most over-used shape.** A chain of "dot becomes the logo's dot" is a house style (slop.md Part 0) |

Whichever shape wins, the beat table, handoffs, importance budget and honest look (sections 2, 5, 7) still apply. A shape with no cuts (held shot) has handoffs inside the shot: each change is caused by the last. **Know when to stop**: one ending; if the film already felt like the end, it is.

### Recommended skeletons

(Timings for the claim -> cut -> proof -> cta shape; other shapes borrow the lengths, not the roles. The full table is in `director-skeletons.md`.) Every beat stays 3–7 s; longer films add beats and chapters, never longer beats. A 10 s film is hook 3.0 s / proof 4.5 s / cta 2.5 s (one proof, cta = 25%). A 15 s film adds a second proof. A 16–18 s film is hook 3.0 s / proof A 4.5–5.0 s / proof B 4.5–5.0 s / cta 2.5–3.5 s (cta at most 25%: 4.0 s of 16, 4.5 s of 18; the cta is the lockup slam ~0.7 s + one supporting line + a resolved hold of 0.6–1.4 s). A 20–30 s film is hook 4.5 s / turn 4.5 s / proof 5.0 s x2–3 / cta 4.5–5 s. A 45–60 s film is 2–3 chapters of (hook or turn) 4 s + 2 proofs of 5 s, chapter breaks are turns, one cta of 5 s — *practice, not from the corpus* (the longest source film is about 31–35 s), extrapolated by repeating the 20–30 s chapter, not by lengthening beats. Example at 16 s (480 f): hook 0–90, proof A 90–240, proof B 240–390, cta 390–480 (90 f = 19%).

**WHEN** deciding how many proofs **DO** use about one proof per 8–10 s of film, never zero, and no more than three in a row unless one object (a trade, a prompt, a card) runs through them **because** proofs make up about half the runtime of the corpus, but a run of unconnected demos reads as a feature list (M921–M924 works because one value is carried; *practice* for the 8–10 s ratio).

**WHEN** the film needs a problem **DO** spend it in the hook or a short hook-turn pair and let the brand arrive at the **turn**, near the middle of the energy curve **because** the brand name lands as the payoff of the problem act (M938, M965, M968).

---

## 4. Film-level SYSTEM decisions (made once, before any beat)

Write these into the top of the storyboard. Each is one decision held for the whole film; mixing them is the strongest AI-made tell. Decisions 4 and 8 are about what each frame is *made of* (world.md), and decision 6 is optional.

**1. One clock.** *Pick a frame rhythm and keep every layer on it:* **smooth** (24–30 fps interpolation, stepped only for counters and glitches; product explainer, UI-heavy, premium — M913, M939–M940, M964–M966); **on twos** (every pose held 2 frames, 15 fps look; indie/technical, hand-posed or typographic — M947–M949, M967–M969, M945); **split** (drawn/posed items on 12 fps, camera and type on 24 fps; one film wants both mechanical and hand-drawn — M933–M934); **60 fps smooth** (brand morphs and extreme zooms where smear would show — M921–M924, M973–M974). Mixed step rates inside one moment read as a bug, not a style (M962–M974).

**2. One motion grammar.** *Smear/blur on fast moves, crisp hard steps, or camera shutter blur: one of the three per film, never mixed.* Smear film: directional smear along the travel vector for 1–6 f (3 to 65 px) on every fast move (M916–M920, M926, M929, M931, M937). Crisp film: flat vector, no motion blur, camera snaps in one frame then a 0.3–0.6 s tail (M913, M914, M921, M934, M939, M962–M969). Smear film IDs and the implementation are in motion.md R4.1, R4.2. Condition that decides: a hand-made, fast, energetic film wants smear; a dense UI film that must stay legible wants crisp steps. The third option is **shutter blur**: render with `scripts/render.mjs --shutter 180 --subframes 8` so every moving thing gets real motion blur from the camera model (smooth, continuous films only; it replaces per-element smear, motion.md R4.8, and is wrong for a stepped on-twos film).

**3. One type family and a role scale.** Follow the brand's own type (the face its site loads, in `brand/fonts/`); when the brand has none, a neo-grotesk at weights 400–550 (600 on the wordmark, 650 on one word) is the measured default (the corpus is all Inter-class). Sentence case, tracking −1.5 to −5% em at display sizes. Bold only on a wordmark or one numeral. Scale is the hierarchy, not weight (M921–M974; the full table with weights and tracking is layout.md section 4): annotation / unreadable UI texture 1.3–1.9% H; menu, UI card text, UI prompt 2.2–5%; supporting phrase 5–7%; headline / statement line 7–11% (9 typical); act-two / emphasis word 16% (after 11 in act one); hero figure 22–29% (opening thesis word 33%); wordmark 9–14% H (ink 0.22–0.38 W).

If the brand's own heading face is a serif, it is the film's voice in that role everywhere (a serif used only as one accent word in a sans line is a 2023 reel habit, slop.md N12). A serif against a sans UI as a deliberate second voice is acceptable for one emotional line per film (M933–M935).

**4. Ground strategy: a surface per act, not a swatch per scene.** A ground is made of something (a plate from the capture, a product screen, a material, a light with a source, a gradient that is the brand's own) and is lit and textured unless the brand is genuinely flat. A flat single-colour ground per scene is a slop pattern (a deck of swatches: slop.md N4); a flat colour is allowed for a flood or a dive under about 1 s. Between acts: light to dark to light (M921–M924), dark bookends around a light middle (M930–M932), or light world / claim colour / near-black sign-off (M925–M929). The ground only changes at a hard cut or by a growing object; never by a flash or crossfade (M922 bead to disc, M924 sweeping band). Where a ground must change inside a scene, ramp one straight colour track over 0.5–0.7 s (15–21 f) timed to what leaves (M926). Light is as premium as dark: pick the ground the brand's own surface is, not the one that feels expensive.

**5. One accent, one meaning.** Greys plus one hue spent only where that meaning is true: "the AI is acting" (typing, scan, sweep, shimmer, halo — M913, M914, M916–M920); "this is arriving" (a new word tints, then decays to ink in 6 f to 0.3 s — M966, M967, M973, M974); "ON" (switches), with a second hue for "result/authorised" (M933–M935); "the argument noun" (M936–M938); "event marker" (a drag, a drop, one word — M930–M932); "done" in green, separate from the acting hue (M916–M920); "gain" in green, semantic only (M921–M924). Never two meanings in one hue; never the accent on more than one element per scene (M930–M938).

**6. A recurring carrier object (optional).** One object that survives cuts — a dot (M962–M963), a disc (M942–M944), a card (M930–M931), a caret (M948–M949), a headline string (M918–M919), a five-dot ring (M926–M927), a mascot marking the agent's position in the job (M916–M920), a bead (M922) — chosen at the system stage if the film shape is a chain of handoffs, so every seam has something to carry. It must move, scale or change role at every seam (never pinned at the same coordinates across shots: slop.md N8). **House-style warning:** a small dot that becomes the logo's dot, full stop or "o", and a lockup built from the carrier's motif, are the signature of one over-used generation of films (slop.md Part 0). Use them only when the idea is exactly that; otherwise the logo arrives by cause (a click, a result, a camera move), not by default.

**7. Cursor art.** One designed cursor per film, vector, never the OS arrow: custom arrowhead (M914), white glove on dark / black arrow on pale, switched by ground (M930–M933), paper-plane (M959), glossy 3D arrow (M956), flat arrow with name pill (M953). Decide hand vs arrow once: hand-swap-before-click suits playful hand-posed films (M928, M930, M931); a single persistent arrow, never a hand, suits product-demo films (M914, M942, M969).

**8. The world per act (ground, light, depth, texture, sound).** For each act (not each beat) write five words about what the frame is made of. This is the decision most AI films skip, and it is where "a small card on a void" comes from. Details and the hero-moment toolbox (real 3D, a generated surface plate, a physical sim, a dense composition) are in world.md.

| Act | Ground (a surface from the capture or a made one) | Light (one source, direction, falloff) | Depth (what is near / far, what is defocused) | Texture (grain, paper, glass, none on purpose) | Sound (bed, silence, the first big hit) |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |

Restraint means one focal point *inside* a built world, not an empty world: every frame is ground + light + depth/texture with one hero. A frame is empty only when the emptiness does a job (a breath before a payoff, isolation after a matched cut, about 1.5 s at most).

**9. The hero moment.** Name the one frame someone would screenshot and send to a friend, and the beat it lives in (the strongest frame of the energy curve, section 6). It gets the hardest work in the film. If you cannot name it, the film has no centre; go back to idea.md.

---

## 5. Continuity: the last frame of beat N is the first frame of beat N+1

**WHEN** two beats meet **DO** plan the seam as its own task: pick the carried element, write its state at the last frame of A (position, size, velocity, blur, ground colour, text), and make frame 0 of B equal that state **because** the cut then disappears and separately-made beats read as one take (M921–M922, M923–M924, M925–M926, M939–M940, M942–M943, M945–M946, M957–M958).

Seven devices, in order of strength:

| Device | How | Evidence |
|---|---|---|
| Carried object | same object at same screen position; heavy blur on both sides if the rest changes | M930 to M931 card; M944 disc; M948 to M949 caret |
| Same pose and velocity | B opens on the pose A was still easing toward, drifting the same way | M939 to M940 card (0.43 to 0.42 of H); M942 to M943 |
| Same layout geometry | identical lattice or column positions, only content changes | M933 to M934; M934 to M935 (columns 0.18/0.39/0.62/0.83) |
| Transition starts in A, finishes in B | a wipe, smear or colour ramp that began in A completes in the first 2–3 frames of B | M925 to M926 smear; M930 to M931 white wipe |
| Blur-matched cut | exit ends at 18 px blur, entrance starts at 80 px | M937 |
| Running voice-over | one sentence across cuts, so on-screen text carries only the next fragment | M936–M938, M939 |
| Effect becomes environment | a burst's colour becomes the next scene's ground | M943 to M944 |

### Handoff planning step (do this for every seam)

1. Name the carried element and the device from the table.
2. Write the **exit state of A** at its last 1–3 frames: x,y, size (% H), velocity (px/frame or %/frame), blur px, ground hex, on-screen text.
3. Write the **entry state of B**: frame 0 equals step 2 for the carried element; at least one other object is already moving at frame 0 and keeps moving.
4. If A and B differ in ground, say which growing object or band makes the flip (not a flash).
5. Cut at maximum velocity or just before a hold, never after a settle (M948 mid-swell, M959 on the biggest shrink step, M954 after a stepped scan fade).
6. If a voice line spans the seam, mark the word that falls on the cut.

**WHEN** a chapter or act changes **DO** make the break a ground change plus a carried object (transitions.md T1 + T15), never a title, number or label **because** a numbered chapter is page furniture (layout.md, Page chrome is never part of the film). If the logo is the last frame it should arrive by cause, not by default (optional carrier, section 4 item 6).

**WHEN** a beat must end **DO** end it mid-motion (a line still sliding, a lockup still contracting, a cursor still arriving) **because** the next beat inherits the momentum and the cut becomes a beat, not a pause (M913, M914, M916, M920, M929, M932, M936, M944). The exception is a brand close with a living hold: lingering 0.6–1.4 s (gate G3) with something alive (flame sway of +/−1% W, a sweep every 0.7 s) (M920, M946). Calm endings are also valid for calm brands (about 22 of 51 human films end quietly): the condition table is in slop.md Part 1b.

---

## 6. Energy and attention curve

Plan the curve as a line over the whole film, then place one peak.

**WHEN** designing the curve **DO** put the single strongest frame at about 60–75% of the way through the film, the brand slam or the biggest push, and make everything before it rise: beats shorten, entrances travel less, cadences tighten (M947 beats 1.3, 1.07, 0.70, 0.43 s; M929 scenes 1.7, 1.5, 0.8, 1.44 s; M936 word gaps 5,5,3,3 f) **because** acceleration reads as arrival.

**WHEN** a held frame is needed **DO** hold only after the payoff, for the length of the read: a list 0.8 s (24 f) (M939), a number 0.47 s (14 f) (M945), a lockup 0.67 s (20 f) (M968, M969), a pile of shapes 0.8–1.0 s (M938), one measured outlier, a 3.7 s brand hold with a living mark (M946; it is not licence to pass the 1.4 s end-hold gate). Everywhere else keep micro-drift: 1–2 px/frame line drift, 0.4% shrink steps, counters ticking, dot-grid drift 0.02 W over 3 s (M913, M914, M929, M955, M966) **because** a perfectly static frame reads as a slide. The rule is **no dead frame**, not constant motion: a held frame keeps one living thing on it, and a *designed breath* (0.6–1.5 s, with a reason you can state, before a payoff) is wanted. The 99%-of-frames figure in motion.md was measured on 3–7 s moments; it is not a target for a whole film.

**WHEN** placing the strongest frame inside a beat **DO** use these positions from the corpus: hook at the first full assembled line or the cut into the product (M921, M930 at 71%); turn at the brand pop (M926 at 30%, M968 at the mosaic); proof at the cause-effect frame (M913 snap at 57%, M919 click at 42%, M924 cut at 57%, M922 disc flip at 85%); cta at the sign-off slam (M929 at 74%, M932 at 68%) or the cut before release (M959 at 34% of the beat, then a 3 s lingering icon) **because** a beat needs one frame the eye is waiting for.

**WHEN** spending scale **DO** spend it once: one or two moments per film where something is bigger than the frame, and everything else small (most type under a quarter of the frame height); the ending usually gets *smaller* than the climax **because** scale is intonation, and a film shouted at one volume has no emphasis (law 7 is about how big things arrive, decelerating; it is not a recipe for a giant cropped first word).

**WHEN** spending overshoot **DO** allow at most one visible springy payoff in the whole film, a few percent to 12% on one object (M948 dock 0.06 H; M914 button 1.055; M918 tiles 1.12; M973 badge 4%; M963 bullet 4.7%), and decelerate everything else with no overshoot beyond the small late `popOver` leans of motion.md R1.10 **because** bounce spent everywhere is bounce spent nowhere. Most films use none or exactly one.

**WHEN** the film nears the end **DO** make the final beat the *shortest transition and the longest lingering object*: scenes get shorter, then the closing lockup lingers (M929 4.0 s of scenes then a 1.4 s wordmark; your end hold stays within 0.6–1.4 s, gate G3) **because** the sign-off then feels thrown at the viewer and then left with them.

---

## 7. Storyboard worksheet (fill before writing code)

Fill the header once, then one row per beat. A row left blank is a decision not yet made.

**Film header**

| Field | Decision |
|---|---|
| PAGE (problem / audience / goal / emotion) | |
| The one true thing | |
| Film shape and the two shapes rejected (and why) | |
| Length (frames @30 / s) | |
| Clock | smooth / on twos / split / 60 |
| Motion grammar | smear / crisp / shutter |
| Type family + weights + role scale (% H) | |
| World per act: ground (surface and its source file), light, depth, texture, sound (section 4 item 8) | |
| Importance budget (beats at importance 3, max 25%) | |
| Accent hex and its ONE meaning | |
| Second signal colour (if any) and meaning | |
| Carrier object | |
| Cursor art | |
| Hero moment: the screenshot-worthy frame (frame no., beat) and how it is made | |
| Overshoot spent on | |

**Beats**

| # | Role | Importance (1–3) | Buys: the viewer ... | Picture with the text covered | On-screen copy | VO line | What moves | Enters how | Exits how | Transition into next | Carried object (if any) | Frames (start–end, len) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hook | | | | | | | | | | | 0–120 (120) |
| 2 | proof | | | | | | | | | | | 120–255 (135) |
| 3 | proof | | | | | | | | | | | 255–360 (105) |
| 4 | cta | | | | | | | | | | | 360–450 (90) |

"Picture with the text covered" is what you would see with the words removed. "A flat colour", "a card on a flat colour" and "a block of text" are rejected answers: the beat has no picture yet.

Example of a filled row (generic): `2 | proof | 2 | Buys the belief that typing is enough: the viewer watches one real sentence typed and sent | a lit prompt field with a caret, cropped by the frame edge, over the product's real photographic ground | (prompt, 40 chars) | "Just type what you want." | prompt box, cursor, send button | card cut in at 1.6x already moving 105 px/frame | cursor accelerates off bottom right; card rises | hard cut mid-motion; new beat opens on empty card, same border and radius | the empty prompt card | 120–255 (135)`.

Checks after filling:
1. Beat lengths sum to the target; every length is between 90 and 210 f (a type-only hook may be 60–90 f; a cta that ends on the action itself may run 2–3 s). **Hard gate: the cta beat is <= 25 % of the film and its resolved end hold is 0.6–1.4 s** (close.md R2.0); if the sum is short, add a proof beat, never logo time.
2. Every row has a Buys sentence without "and".
3. Every seam has a carried object and a state at both ends (section 5).
4. Each beat introduces one new thing; the accent appears on at most one element per scene.
5. **Hard gate (proof beats): each proof names its readable object, one per frame, at >= 0.55 W with text >= 0.04 H, and sitting in a world** (layout.md R5.1b, R3.5; world.md): magnify with the camera, not by resizing the UI. If a proof needs two objects (code, then result), write them as two shots or one camera move, not two panels.
6. The strongest frame sits at 60–75% of the film; the last beat lingers; no beat ends on a settle unless the lockup is alive.
7. VO lines are one running sentence across seams where possible; copy on screen carries the next fragment only (see sound-sync.md).
8. **Chrome audit.** List every on-screen text that is not the claim, the product's own UI words, or the logo. Delete the list (layout.md, Page chrome is never part of the film; `scripts/lint.mjs`, gate G5).
9. **Picture audit.** For each beat, write what the frame shows with the text covered. If the answer is a flat colour, a card on a flat colour, or a block of text, redesign the beat.
10. **Carrier audit** (only if the film has a carrier): its position, scale or role differs at every seam.
11. **Decided or reached for?** For the film shape, the ground, the type, the ending, the sound and the transitions, say in one sentence why this brand and this idea chose it. Anything you cannot justify is a default (slop.md Part 0).
12. **Could this be another brand's film?** Swap the logo and colours. If the film still works unchanged for a competitor, the idea came from the category (idea.md, cover-the-logo).
13. **Importance budget:** at most 25% of beats are importance 3; the hero moment is one of them.

The per-topic slop tells for this document's rules live in slop.md (Part 0 on the plan, Part 1 on the render); every row of that table is one of the rules above restated as a default to avoid, and the checks that catch them are the thirteen above.

## Detail Files

- `references/director-moments.md` — all 53 reference moments (M913–M974) by role, with each moment's length and mechanic. Open with `muse.read` when you need a precedent for a specific beat or want the evidence behind a role's summary in section 1; not needed while planning a film.
- `references/director-skeletons.md` — the recommended skeletons table (10 s, 15 s, 16–18 s, 20–30 s, 45–60 s) with the evidence and practice labels behind each row. Open with `muse.read` when you are sizing a film of a specific length; the summary in section 3 covers the usual cases.
