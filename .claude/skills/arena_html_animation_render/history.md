# Arena HTML Animation Render History

One job behind the rules in SKILL.md, 2026-12-22. The full log, probe script and render script live in ~/workspace/RicksClips/stickman-arena/WORKLOG.md.

## The Stickman job (2026-12-22)

- Alyy asked for test renders of both arena.ai stickman animations so he could pick one. One "Stickman" battle chat held both versions side by side, not two chats as first described.
- Sign-in to arena.ai completed about 19:22 PKT through Continue with Google. The first browser stalled on a Google number-match prompt, which was misread as an authenticator code, and Alyy completed verification himself in a second browser with a direct Google login.
- Kaggle GPU was first agreed for the render and then corrected in the same turn, because it does not speed headless Chrome frame capture, so both renders ran locally.
- Full Max, "The Gravity Flip", 30 seconds, 900 frames, astronaut. Luna Max, "THE LAST DROP", 24 seconds, 720 frames, frog Pip. Both codes copied verbatim, no patches. Arena syntax highlighting inserted spacing around tokens, re-joined to normal form.
- HyperFrames CLI failed on Full Max with COMPOSITION_ZERO_DURATION: no data-composition-id, no data-duration, no GSAP timeline, no autoplay, animation only after a Play click. Luna was not attempted through the CLI for the same structural cause.
- HyperFrames browser setup failed until `chmod go-w /home/hatch ~/.cache` as root, because HyperFrames refuses group writable paths.
- Probe in headless Chrome at 1080 by 1920: Full Max threw nothing and renderAtFrame worked at every frame. Luna Max threw on load and on every frame, because no element with id camera exists and line 597 calls setTransform on it, so everything after that line never ran.
- Render: window.renderAtFrame for every frame, screenshot of the #art SVG at deviceScaleFactor 2.5, ffmpeg libx264 CRF 16, yuv420p, 30fps, faststart. Full Max took 246.5 seconds for 900 frames with zero throws. Luna took 279.6 seconds for 720 frames with a throw on every frame, caught per frame. Element screenshots came out 1075 by 1918, padded to 1080 by 1920 with the SVG's own background colour #111a31.
- Frame QC at full resolution: Full Max animates fully with one defect, the console screen reads "GRAVITY: ERROR / INVERTER OFFLINE" in every frame including the final "Problem solved." frame, because setAttr sets an attribute literally named textContent at lines 121/321-322. Luna Max is broken: Pip never moves, the drop never leaves the pipe, the flower blooms with no cause. A tight-crop md5 check proved it: the Pip torso crop is byte-identical at frames 0/480/690, while the Full Max astronaut crop differs at every sample.
- Delivered about 19:50 PKT as visual-only test MP4s, Full Max 4,331,298 bytes and Luna Max 1,387,657 bytes, with the verdict that Full Max wins after a one-line label fix and Luna needs its camera fix plus a fresh render and re-QC. Alyy's pick was still pending when the tests were delivered.
