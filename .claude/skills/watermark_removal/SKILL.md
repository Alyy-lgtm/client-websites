# Watermark Removal

## Measure the watermark from the frames

- Remove a fixed watermark only from a video the user owns or had made for them, and only at their request.

- Measure the watermark box from the frames themselves, because rough estimates were wrong on both axes in the first two jobs. The PEPERANKER estimate put the text at 0.86 to 0.88 of frame height while the glyphs sat at 0.82 to 0.84, and the MrPurifiedWater rough box missed the true edges.

- Derive the mask from a temporal median of many frames, because the fixed text pops out cleanly against the moving background. PEPERANKER used a 62 frame median and MrPurifiedWater used a 118 frame median.

- When the backgrounds in the band are often static, temporal spread stays low everywhere and fails to find the text, because nothing moves to separate the fixed text from the background. Measure the core from the median by thresholding instead, with bright pixels and dark-outline components agreeing on the same box. Uncanny Strength used an 80 frame median and found its core at x 207 to 513, y 1048 to 1085 this way.

- Verify the mask covers every glyph with overlays on the median and on real frames at several timestamps before any fill runs.

## Build the mask and fill it

- Run the OpenCV steps per frame in an OpenCV venv with cv2, such as ~/workspace/RicksClips/ranking-coke/.v9venv, which holds cv2 5.1.0.

- Build a solid-block mask by closing with a 7 by 7 kernel and filling every hole globally, because a glyph-hugging mask left interior holes and unmasked dark outline pixels seeded Telea into a solid black blob at one timestamp.

- Ring sanitise before Telea inpainting by replacing the ring around the glyphs with a two-scale clean-pixel mean, so Telea inpaints from a watermark-free boundary and leaves no ghost-letter outline.

- Inpaint opaque text with OpenCV Telea at radius 3 on the tight mask, and never use delogo, a blur fill or a black panel.

- Fill semi-transparent text with LaMa instead of Telea, because Telea left burn and shadow marks on the first Sharpness removal that Alyy saw on his phone. Use big-lama through lama-cleaner on the CPU, about 1.3 to 1.6 seconds per frame on the watermark crop.

- Dilate the mask well past the visible glyph core for semi-transparent text, because its soft fringe extends beyond the core. A core plus 6px mask left a readable ghost on dark backgrounds, and plus 8px more, about plus 14px in total, cleared it. Opaque text needed only plus 2px.

- Keep every mask as uint8 with values 0 and 255, because a bool mask fed to the model divides to about 0.004 and silently returns the input unchanged.

- After Telea, transfer high-pass detail from the strips directly above and below the band into the band, with adaptive gain and a top and bottom crossfade, because plain Telea leaves a smooth smear.

- Choose the Telea donor shift to clear the band height, because a 22 px shift copied the watermark back into a 60 px tall band while a 60 px shift kept the donors watermark-free.

- Add matched grain at sigma 2.0 to the Telea-filled pixels only.

## Keep the audio and the rest of the frame untouched

- Encode with libx264 at CRF 16, preset slow, bt709.

- Stream-copy the audio bit-identically and verify its MD5 matches the source, because re-encoding the audio is never needed when only pixels changed.

- Never pass -shortest to the encoder, because it trimmed the MrPurifiedWater audio to 39.32 seconds against a 39.44 second source and forced a second encode.

- Write only pixels inside the mask, so the heading, the rank list and source captions stay untouched. Leave source content alone even when it looks like a watermark, such as the red Chinese Douyin text and the "2x2 with oil" and "5 wooden bats" captions.

- Deliver the cleaned video under a new filename and leave the source file untouched.

## Verify at 2x zoom before delivery

- Extract 2x zoom crops of the watermark band on many different backgrounds and view each one yourself, because a fill that looks clean on wood can leave a ghost on skin. Include dark backgrounds, because a semi-transparent ghost reads plainly on dark while staying invisible on bright.

- Check full frames at several timestamps to confirm the heading, the list and every caption are intact.

- Tell the user plainly about any faint tonal step or softer band visible only at 2x zoom in a still, and say it is invisible at 1x in motion when that is what you saw.

- Never call a removal clean from your own zoom check alone, because the first Sharpness removal passed the 2x check and Alyy still saw burn and shadow marks on his phone. His phone view is the verdict.

- Keep the method script, the mask files and the QC crops beside the work, so a second watermark on the same video reuses the proven pipeline instead of starting over.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the person who added the watermark for a clean copy first when one exists, because a clean source beats any fill.

- Rebuild from the original clips when the watermark sits over a face or fast motion that inpaint cannot carry, because a fill over a moving face leaves ghosts.

## References

- [Private Ranking Videos](../private_ranking_videos/SKILL.md) for the Telea plus grain lineage and the settled frame audit this method extends.

- [history.md](history.md) for the five watermark jobs behind each rule, with the measured boxes, the mask bug, the audio trim and the LaMa proof. Open it with `muse.read` when a rule's reason is unclear.
