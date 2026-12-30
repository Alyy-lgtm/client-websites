# Watermark Removal History

Five watermark jobs behind the rules in SKILL.md. All five videos were made by the user's cousin, who added each watermark as a joke, and the user asked for it removed perfectly.

## PEPERANKER (2026-12-19)

- Source `sharpness-cousin-v1.mp4`, 720 by 1280, 30.57 seconds, "Ranking Uncanny Sharpness Moments", 6 levels. The watermark was small white text fixed at the bottom centre.
- The brief estimated the text at 0.86 to 0.88 of frame height. Measured from the frames, the glyph core was x 291 to 431, y 1054 to 1068, about 0.82 to 0.84 of height. The mask came from a temporal median of 62 frames.
- Method: ring sanitise, Telea inpaint at radius 3, detail transfer with sigma 1.2 and a 22 px donor shift (10 px for frames 290 to 311, the white-dot lattice stretch, where 22 px misaligned the dots), matched grain at sigma 2.0. Encoded libx264 CRF 16, preset slow, bt709. Audio stream-copied bit-identically, MD5 verified.
- Verified at 2x zoom on 7 backgrounds with zero trace of "PEPERANKER". The red Chinese Douyin text was never touched. Honest notes: a faint tonal step on skin at about t 5 and a slightly softer band centre at about t 20 and t 29, visible only at 2x zoom in a still.
- Delivered as `ranking-sharpness-clean-v1.mp4`, duration identical to the source.
- Correction (2026-12-21): Alyy saw burn and shadow marks on his phone, so this delivery was not clean despite the 2x check above. The faint step and softer band disclosed at delivery were the marks he saw. This is why LaMa was tested on the same video, and why semi-transparent text now uses LaMa instead of Telea.

## MrPurifiedWater (2026-12-20)

- Source `strength-cousin-v1.mp4`, 720 by 1280, 39.44 seconds, "Ranking Best Of Uncanny Strength", 6 levels. The watermark was semi-transparent grey and white text with a dark outline, fixed at the bottom centre.
- The brief's rough box (x 165 to 550, y 1180 to 1230) was wrong on both axes. Measured glyphs were x 166 to 556, y 1156 to 1206. The mask came from a 118 frame temporal median.
- A glyph-hugging mask left interior holes, and unmasked dark outline pixels inside the holes seeded Telea into a solid black blob at t 14. Fixed with a solid-block mask (7 by 7 close plus global hole-fill, 0 holes remaining). The donor shift was dy 60 to clear the 60 px tall band, with the W crossfade centred at y 1178 to 1184.
- The first encode used -shortest, which trimmed the audio to 39.32 seconds. Re-encoded without it, and the audio MD5 matched the source exactly.
- Verified at 2x zoom on 10 contact sheets covering all 40 seconds with zero trace of "MrPurifiedWater". The "2x2 with oil" and "5 wooden bats" captions were never touched. Honest note: the filled band reads slightly smoother than native texture at t 8 to 9 in white water spray, visible only at 2x zoom in a still.
- Delivered as `ranking-strength-clean-v1.mp4`, duration identical to the source.

## Snowball (2026-12-21)

- Source `23324081209d834fd7f28b0c8099f5d080e61aa2fa58857338b853bdfabcdf02.mp4`, 720 by 1280, 36.91 seconds, "Ranking Best Of Snowball Fight", 6 levels. The watermark was semi-transparent "MrPurifiedWater" text fixed at the bottom centre, the same watermark as the Strength job.
- Alyy asked whether he should install a GitHub tool so the watermark could be removed perfectly, because the first Sharpness removal had left burn and shadow marks on his phone. Iggy told him no install was needed on his phone and tested LaMa, a free open-source AI inpainting tool, on the Sharpness video first.
- Measured from a temporal median, the glyph core was x 124 to 555, y 1168 to 1205. The first LaMa mask (core plus 6px) left a visible ghost of "MrPurifiedWater" on dark backgrounds, worst at frame 780, where the ghost text was plainly readable at 2x. Cause: the semi-transparent text's soft fringe, up to about 7px beyond the glyph core, stayed unmasked, and LaMa completed those fringe fragments into letter shapes. The mask was dilated 8px more, final mask x 120 to 568, y 1146 to 1226, about plus 14px past the core in total, and the ghost was gone on all 3 worst frames. The full video was re-run with the wider mask.
- Method: big-lama through lama-cleaner on the CPU, about 1.6 seconds per frame on a 568 by 160 crop. A dtype trap was caught in testing: a bool mask fed to the model divides to about 0.004 and silently returns the input unchanged, so masks must be uint8 with values 0 and 255. No ProPainter or E2FGVI was needed. Audio stream-copied, MD5 bit-identical to the source.
- Verified at 2x zoom on 7 backgrounds (porch deck, night snow, soldiers and camo, night snow, near-black, bright selfie, playground) with zero trace of "MrPurifiedWater", no ghost, no blurry shadow, no tonal step and no softer band. The earlier flawed v1 encode was never delivered and was replaced.
- Delivered as `ranking-snowball-clean-v1.mp4`, 36.906621 seconds, identical to the source. LaMa is now the proven method for semi-transparent watermarks. Telea stays the method for opaque text, which needed only plus 2px of dilation.

## Dad Strength (2026-12-22)

- Source `1368c54907dcdf731cf72251749b44d761cc99d9df2611c52cde1f55a0f47481.mp4`, 720 by 1280, 38.28 seconds, "Ranking Best Of Dad Strength", 6 levels. The watermark was the same semi-transparent "MrPurifiedWater" text fixed at the bottom centre as the Strength and Snowball jobs.
- Method: LaMa with the mask dilated about 14px past the glyph core, the same method proven on Snowball. Audio stream-copied, MD5 bit-identical to the source. Delivered as `ranking-dad-strength-clean-v1.mp4`, 38.167 seconds.
- Verified at 2x zoom on 12 watermark-band crops with zero trace claimed. Alyy's phone verdict is still pending, so the removal is not yet confirmed where it matters.
- The reorder built on this clean video needed its own label erase on the bats frames, which Telea could not do cleanly on the near-uniform wall. That fix is the vertical shift fill recorded in the private ranking skill, not a watermark method.

## Uncanny Strength (cousin) (2026-12-23/24)

- Source `source.mp4`, 720 by 1280, 33.08 seconds, "Ranking Best Of Uncanny Strength", 6 levels. The watermark was the same semi-transparent "MrPurifiedWater" text fixed at the bottom centre as the Strength, Snowball and Dad Strength jobs. Alyy sent it on 2026-12-23 and asked for the watermark removed properly with no shadow showing.
- The temporal-spread method for finding the core failed here, because the backgrounds in the watermark band are often static, so spread stays low everywhere. The core was measured from an 80 frame temporal median instead, with bright pixels above 175 and dark-outline components agreeing on x 207 to 513, y 1048 to 1085. The mask was a solid block at x 193 to 527, y 1034 to 1099, about plus 14px past the core.
- Method: LaMa through lama-cleaner on the CPU, 989 frames in 1265 seconds, about 1.3 seconds per frame on a 540 by 130 crop. Audio stream-copied, MD5 bit-identical to the source (8315cc741575ba31b539d7b21e65a10e). Delivered as `ranking-uncanny-strength-clean-v1.mp4`, 33.075 seconds.
- Verified at 2x zoom on 12 watermark-band crops with zero trace on every background (bright paving, dark arcade, white wall, wood table, skin, can-crush motion blur). The softness at t 15 was compared against the source band and is the source's own motion blur, not a LaMa smear. Alyy's phone verdict is still pending, so the removal is not yet confirmed where it matters, and the delivery said so plainly instead of calling it clean.
- The reorder built on this clean video needed its own label erase, and the Dad Strength pipeline failed on it: Telea with a vertical shift fill left visible flat rectangles on the LEGO frames, and a narrow-crop LaMa left a faint ghost at 3x. That fix is the per-row LaMa recorded in the private ranking skill, not a watermark method.
