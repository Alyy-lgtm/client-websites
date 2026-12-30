# Render Arena HTML Animations to Video

## Fetch the code verbatim from arena.ai

- Sign in to arena.ai with the user's arena account through Continue with Google and open the chat the user names.

- Check the account chat history for one battle chat before assuming two chats exist, because one arena battle chat can hold two model responses side by side.

- Copy every HTML code block verbatim and save each version in its own folder with the chat prompt in an instructions file, and change nothing in the code.

- Re-join tokens to their normal form when arena syntax highlighting inserts spacing around them, and keep every identifier, number, string and value as shown in the chat.

- Use each code block's Copy code button in the arena chat for the exact file when the read back looks uncertain.

- Treat a Google number match prompt as a number on the browser screen, never as an authenticator code, and open the live browser so the user can see the number or start a fresh browser window with a direct Google login when the first browser stalls on verification.

## Probe for console errors before you render

- Load each page as is in headless Chrome at a 1080 by 1920 viewport and capture console and page errors on load and on `window.renderAtFrame` calls at several frames.

- Confirm the page exports `window.renderAtFrame`, `window.TOTAL_FRAMES` and `window.FPS`, and confirm every element id the frame code touches exists in the file.

- Treat a fatal error on load as a broken animation, because a render without the probe silently produces a frozen video while only the parts before the throw animate.

- Read the probe result before you start the full render, because the probe decides whether the video is a complete animation with a defect or a story that never runs.

## Render with renderAtFrame, not the HyperFrames CLI

- Do not run the HyperFrames CLI on a standalone player, because it fails with COMPOSITION_ZERO_DURATION when there is no data-composition-id, no data-duration, no GSAP timeline and no autoplay, and the page only animates after a Play click.

- Do not add a data-duration attribute to make the CLI work, because that edits the deliverable the task forbids changing.

- Do not attempt the CLI on a second version when the first fails for the same structural cause, because the same failure is guaranteed.

- Render locally instead of on Kaggle GPU, because Kaggle does not speed headless Chrome frame capture, and say so plainly when the user asks for Kaggle.

- Set `TMPDIR` to `~/workspace/.hf-tmp`, `HYPERFRAMES_CACHE_DIR` to `~/workspace/.hf-cache` and `CHROME_PATH` to `~/workspace/tools/chrome/chrome-nosandbox.sh` before you run the browser.

- Restore a missing browser with `chmod go-w /home/hatch ~/.cache` as root when HyperFrames reports the browser is not available on group writable paths, because it refuses to install or run code from those paths.

- Call the page's public API `window.renderAtFrame(n)` for every frame from 0 to the total minus one, catch a throw per frame and keep the faithful partial state the frame actually shows.

- Screenshot only the animation SVG at deviceScaleFactor 2.5, because a whole viewport capture shows a small centered player stage with controls below it instead of the animation full bleed.

- Confirm the animation SVG id in a new page before you screenshot it, because `#art` is the id in the two proven pages and a new page may use another one.

- Pad element screenshots to 1080 by 1920 with the SVG's own background colour at encode, because sub-pixel clip rounding can leave them a few pixels short, and never crop or stretch them.

- Encode the PNG sequence with ffmpeg libx264 CRF 16, yuv420p, 30fps and faststart.

- Deliver the MP4 as visual only and state that in the delivery, because the Web Audio sound plays only in live browser playback and never goes into a frame capture MP4, and sound is added after the user picks the winning version.

## Check frames and report defects exactly

- View frames at full resolution across the video at the start, the middle, the payoff and the end, and never call a render finished from the command exit alone.

- Compare a tight crop of the character across samples with md5, because identical hashes prove the character never moves a pixel.

- Report each defect with its visible effect and its cause, and name the fix only when the code shows it.

- Watch for a label that never changes even though the story says it should, because `setAttr` with textContent sets an attribute literally named textContent instead of the SVG text content, so the visible text stays wrong while the attribute reads right.

- Watch for a missing element id in a `setTransform` call, because it throws on every frame with no null guard, everything after the throw in `renderAtFrame` never runs, and the live playback loop dies after the first throw so the timeline freezes at frame 0.

- Deliver both test versions when the user asked to compare them, give a verdict per version with its defect named, and offer the pick as a choice.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [arena.ai](https://arena.ai/) for the battle chats that hold the HTML codes. Carry the chat URL and the user's arena account into `browser.browse` and verify the sign in lands on the named chat with both model responses visible before copying anything.

## Alternatives for better results

- Ask the user to pick the winning version before adding sound, because sound is mixed after the pick and a losing version never needs it.

- Fix a one line defect and re-render with a fresh frame QC when the user picks that version, instead of assuming the fix works.

- Use the HyperFrames CLI only for pages built as HyperFrames compositions with a data-composition-id and a duration, because the CLI route works there and the renderAtFrame route is the fallback for standalone players.

## References

- [history.md](history.md) for the Dec 22 stickman job behind these rules: the two versions, the probe results, the render numbers and the two bug forms. Open it with `muse.read` when a rule's evidence is unclear or a new arena code shows a new failure form.

- [~/workspace/RicksClips/stickman-arena/WORKLOG.md](~/workspace/RicksClips/stickman-arena/WORKLOG.md) for the full job log, the probe script, the render script, the HyperFrames CLI failure log and the frame QC notes. Open it with `muse.read` when you need the exact commands or the full frame QC.
