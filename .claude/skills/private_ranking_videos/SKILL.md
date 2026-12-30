# Private Ranking Videos

## Keep every ranking video private

- Build a ranking video from other creators clips only when the user has said it is for private viewing only and will not be posted anywhere.

- Never post a ranking video or help post one, and never mix this lane with a posted lane.

- Tell the user plainly in the delivery message that the video is private only.

## Build the countdown format

- Build a vertical 1080 by 1920 countdown of the moments the user supplies, normally five from 5 to 1, about 20 seconds long unless the user sets a longer cap, up to 32 seconds for a five-rank countdown, with hard cuts between moments and no dead air.

- Make the opening rank the eye-catching hook, with its surprise landing in the first 2 seconds, because Alyy ordered the opening rank to grab at once and a weak warm-up loses the viewer. Keep rank 1 the strongest payoff at the end.

- Build to the exact per-clip lengths the user orders, because the Pinterest v2 ran exactly 6, 8, 10 and 8 seconds to his order and totalled exactly 32 seconds.

- Play every main scene in full with no rushed cuts, because Alyy ordered the full payoff every time and a cut mid-scene breaks the moment. Fit the length cap by speeding clips up, never by cutting a payoff, and when full scenes at speed still exceed the cap, report the honest options instead of trimming payoffs in silence.

- Fetch browser clips with the yt-dlp venv at ~/workspace/RicksClips/ranking-pranks/.ytdlp-venv/, which the Pranks build installed for future clip fetches.

- Do NOT add a top heading bar or title. The user adds the upper heading himself, so deliver the video full-frame (clips plus rank labels only) and leave the top clear for his heading. His words: "upper heading mein lagaoonga, tum nahi lagana."

- Watch a supplied video before offering headings for it, and name only what it shows, because the first dog-video headings answered a sweet-dogs idea the video does not show and Alyy corrected it to dogs suddenly barking aggressively in ranking style.

- Show every rank number from the first frame in the dotted style, with a dot after each number, because Alyy ordered every number visible from the start on 2026-12-18. Keep each name blank until its clip starts, then reveal it.

- Hold every revealed rank at 70 percent opacity, because Alyy ordered the revealed rank at 70 percent on 2026-12-18. Use opacity only, never blur, because a stuck full-opacity list reads creepy to the user.

- Reveal the number 1 name only at the end of the video, because Alyy ordered the end reveal on 2026-12-18 and the four v3 videos that revealed it at the clip start had to be fixed. Keep it blank through its whole clip until the final second.

- Frame every clip full-frame, neither over-zoomed nor too far away, because Alyy ordered perfect full-frame framing on 2026-12-18. Re-crop the clip or swap it when the subject is cut at an edge or too small to read.

- When the source is a 16:9 compilation, a fixed 9:16 crop takes only a 607px-wide window from 1920px and scales it 1.78x. On close subjects that reads as badly over-zoomed (Luck v1, 2026-12-20: gym kids' heads and skydivers' faces filled the frame edge-to-edge, the skier drifted out of the fixed crop, Alyy: "video zada zoomin karhaye hoo"). Prefer 9:16 vertical originals of the same moments, which fill the frame with no zoom. When forced to crop 16:9, pan the crop window to follow the action so the subject stays centred and fully in frame, and never let a face or body fill the frame edge-to-edge.

- Alyy's "door karoo" standard (Luck v2, 2026-12-20): a pan-crop is NOT enough. The WHOLE scene must be visible throughout the whole segment, not just at the payoff. A segment whose opening beats are a close-up (car front / face filling the frame) fails even if its payoff is wide, and the final reveal must land on a wide shot, not a tight reaction close-up. When a source slice opens close and only goes wide later, re-trim to the wide portion only (slow the tempo if needed) or swap the moment for a wide-shot one. Wide shots in the source (subject small in frame) read fine at 9:16. Close shots do not.

- Open every clip with a 0.35 second black fade-in, which is how the 1.1x fade Alyy ordered was built, and play the transition sound exactly at the fade start, because Alyy ordered the fade and the sound together in real time on 2026-12-18. Fade each segment before joining them, because fading after the join once left a whole video black until 16.6 seconds.

- Use the trimmed 0.29 second 1084 Hz beep sample at ~/workspace/RicksClips/ranking-catdog/beep-sample.wav as the lane-standard transition sound, because the original 0.5 second sample hid its onset 0.21 seconds in and every pip landed late. Verify each pip with a band-energy measurement at its fade start.

- Use the lane-standard beep unless Alyy supplies a different transition sound for that batch, and then use his file at every transition instead. Play a one-off sound he supplies only once, at the exact moment he names, and never use a sound he cancelled.

- When the transition sound is Alyy's core SFX (~/workspace/user/files/core-sound-effect_0_udtp.mp3), TRIM its ~50.4 ms of leading digital silence first (first non-zero sample 2419 @48k). The untrimmed file puts every hit ~55 ms late, which a 50 ms band-energy window reads as a miss. The Luck and Speed builds trimmed it. Reflexes v2 did not and had to be rebuilt as v3. Verify each hit with a band-energy measurement in the first 50 ms after its fade start.

- Confirm a core SFX hit that a 50 ms band-energy window flags as missing with a 0.3 second window at 40 to 60 Hz before rebuilding, because the 50 ms window false flagged hits in the Dad Strength build while the 0.3 second window passed them.

- Build the cousin style as 6 levels, weakest first, with labels only "Level 1" through "Level 6" and no descriptive names.

- Never use "[Level N]" with square brackets in a video Iggy builds in the cousin style. Reflexes v2 used brackets by mistake and had to be rebuilt as v3. Luck v1 and Speed v1 both use the plain form.

- Colour the six cousin-style numbers 1 red, 2 orange, 3 yellow, 4 pale green, 5 blue and 6 white, because the Luck, Speed and Reflexes builds verified that mapping.

- Cap a cousin-style video at 34 seconds and play "Damn!" once, at the Level 6 payoff.

- Colour the rank numbers of a five-rank countdown 1 red, 2 orange, 3 blue, 4 pale green and 5 white, with white label text and a black outline.

- Use real footage only. Alyy set this rule on 2026-12-17: every clip must be real footage of a real moment. Reject AI-trend templates and anything with AI tells such as warped hands or faces, over-smooth motion, or impossible physics. Swap an AI clip found in research for a real one, and reject weak or boring moments, because every clip has to be genuinely funny and engaging enough to earn its rank. The one exception is the Chicken Screams number 1 soda-kick clip, which is AI-generated trend footage but is the exact clip in the reference reel and was picked by Alyy himself before this rule, so it stays.

- Use an AI clip only when Alyy explicitly approves AI clips for that batch, because his standing rule is AI clips only when he says so for that batch. The Pinterest cartoon batch was built only under his explicit approval on 2026-12-19.

- Stop and ask him before building when the clips he supplied fail the real-footage rule, because the Pinterest research worker held the build and asked first instead of building and disclosing after.

## Clean burned in lists with matched inpaint

- Remove a source clip's burned-in ranking list from every frame before drawing your own list, because a panel that hides the old list also hides the video.

- Never hide burned in text behind a solid black panel, and never ship a version where old labels leak past the new list.

- Hide old label fragments left by a crop by re-cropping past where the old text ends, never by adding a black panel, because Alyy rejected the black number plates in Uncanny Strength v2 and treats black panels as a trust issue since Coke v7. Measure where the old text ends from the source pixels before choosing the crop.

- Inpaint with OpenCV Telea at radius 5 on a mask restricted to the fixed list rows and dilated by 4 pixels, then add matched grain to the filled pixels only.

- Never fill with a Gaussian blur, because the fill reads as a soft smudge against grainy phone footage.

- When inpainting leaves shadows or smudges the user can still see, stop inpainting and find each clip's original video instead, then rebuild from the clean originals, because no inpaint means no shadows.

- Verify inpainted clips on full frames, never on narrow crops that share the mask geometry, because Cooking v1 passed its narrow-crop check while the creator caption survived in the render, and the mask bands had been measured from a wrong timestamp.

- Do not use curl-based Google Lens to find originals, because it returns only a JavaScript shell and never returns results, and Bing upload and Yandex return the same dead ends. When the user asks for Google Lens by name, say plainly that Lens returns no results and the search runs by web search instead, rather than agreeing to use Lens.

- Find originals with a web search on the clip's distinctive details, such as the trend name, the creator handle or the exact visual moment, and search Instagram, Facebook and YouTube directly.

- Reject Navier-Stokes inpaint when it leaves vertical streaks and reject solid row rectangles when they leave hard horizontal blur bands.

- Wipe-phase glyphs (a list fading or sliding in over the first ~0.5 s of a segment) sit at ~30% opacity, only ~10 gray levels off the wall. Every threshold detector misses them, and Telea amplifies their faint edge into a readable ghost letter.

- Fix a wipe-phase ghost by copying real wall texture from ~70 px above the glyph band (same column), protecting any hair or face that intrudes into the band, feathering the band edges, and skipping Telea for that band. Also disable any pole or vertical restore for frames where the pole is off-frame, or it smears vertical streaks over the subject.

- Erase a burned in label on a near uniform wall with a vertical shift fill instead of Telea, because Telea leaves a lighter smudge and a dark wedge where the wall is smooth. Copy the actual wall pixels from the strip directly above the band, use a mask dilated by 4 pixels, a tight feather and no grain, and keep Telea with detail and grain for textured donors such as a road, where the donor strip above the band matches the background behind the label. Use this for a solid label on a smooth wall, not for a wipe-phase ghost.

- Erase a burned in label over a textured or busy background with per-row LaMa, when the donor strip above the band does not match the background behind the label, because Telea with a vertical shift fill fails there. On the Uncanny Strength reorder the plus 4px dilated mask bridged the letter gaps into a near-solid block and the donor strip above (bowl, finger, wood) did not match the band, so Telea with a vertical shift left visible flat rectangles at 1x on the LEGO frames and a tonal patch with a seam at 3x on the bats frames.

- Run the per-row LaMa erase one row per call, with a crop around that row only (x 40 to 300, y row plus or minus 70) and a solid-block mask over the glyph row (x 100 to 228, y row plus or minus 12), on a 720 wide frame. A narrow-crop LaMa over all rows at once leaves a faint ghost of the letters at 3x because its context is too small, and a full-frame LaMa is clean at 3x but runs about 14 seconds per frame. Per-row ran about 0.9 seconds per row and verified clean at 3x on the worst rows (finger edge, bowl, shirt and skin boundary).

## Reorder the clips of a supplied video

- Reorder the clips of a supplied levels video only when the user asks for a new order, and move every clip so no clip stays in its original slot, because Alyy ordered a full derangement for Snowball.

- Build the reorder on the cleaned video, never on the watermarked source, and keep each segment's own duration with its audio moving with it.

- Rebuild the burned-in labels per slot in the supplied video's own label style, because the labels follow the slot and not the clip. The cousin's own videos use "[Level N]" with brackets, which is different from the plain "Level N" form used in the videos Iggy builds in the cousin style, so match the video in front of you.

- Match the original video's reveal timing for the number 1 label, because Snowball reordered v1 revealed "[Level 6]" only in the last second while the original reveals it at the final segment start, and it had to be rebuilt as v2.

- Verify the derangement and every rebuilt label on settled frames at each segment start before delivery.

## Check the clip to label mapping by viewing

- Verify every label against its clip by viewing the segment start, because source filenames can mislead and a swapped clip ships under the wrong label.

- Verify the build used the right source file by frame-diffing a known frame, because the Luck v2 fix coordinator first rebuilt from the wrong compilation and only a frame-diff caught it, with a 20 road sign in place of the quarry rock.

- Never report that a moment does not exist in a reference from a sparse scan. A 1fps grid missed the Chicken Screams Level 1 soda near-miss and the claim was corrected by the user a minute later, so re-search the disputed segment at 10fps before reporting an absence.

- Write the verified clip order into the build script so a rebuild cannot swap two clips again.

- Check header and footer strips on each source clip and crop them out before assembly, because a surviving caption or white strip reads as a defect.

- Treat a bright strip at the frame edge that stays constant across the whole trim as a surviving caption fragment, not as the source clip's own border, because the Parking v1 white strip was called the source border and was a caption pill edge that survived the top crop. Check the source clip's caption geometry before calling any edge strip the source's own.

## Give every video its own original sound

- Use the sound that is originally in the video, as it is. Never swap sounds between videos: whichever video's sound it is, it stays in that video. His words: "sound jo video mein apna originally hai wahe ho, bass aggay peechay nah karna."

- Check that every payoff moment sits inside its trim before building, because a trim that cuts off the impact breaks the sound sync. In Chicken v5 the re-trim had cut off the iron-bar fall, so the bed's clang played over the wrong frame.

- After any clip swap or re-trim, measure the payoff audio at each payoff's new timestamp, because the bed's impact sounds are timed to the reference layout and do not follow a moved clip. When the bed has no sound at the new moment, layer the reference's own moment-authentic slice at that timestamp, such as the soda-kick scream at 20.00s right after the kick at 19.87s in Chicken v7.

- The Pranks reference's own audio happens to be the same trending QkThr sound as the Coke reference's (different slices), so a Pranks video with its original audio can still sound like Coke's. Say so plainly if the user raises it, instead of swapping the track on your own.

- Keep short meme sound effects timed to the payoffs and sitting clearly above the music bed.

- Never pass a shared sound file as an ffmpeg output path, and verify the shared Damn! file is unchanged after the build, because the Luck v2 coordinator dropped the -i flag and truncated the shared Damn! mp3 to zero, and it had to be restored from the Pinterest copy with its MD5 verified.

## Audit every settled frame before delivery

- Extract a settled full resolution frame from every segment of the rendered file and look at each one before claiming the video was checked.

- Take 2x zoom crops of every inpainted edge and of the exact frame the user flagged before, and inspect them before delivery.

- Fix every defect the audit finds and recheck the fixed beats, and never ship a version that failed your own quality check.

- Read the coordinator's quality report before sending a video workers built, because Parking v1 was sent as checked while the workers had already failed it on the same white strip. Your own spot check does not replace the build's own quality verdict.

- Deliver every fix under a new filename so a cached older video is never mistaken for the new one.

- Report which frames were checked and what still awaits the user verdict, and keep this lane separate from other video lanes.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [YouTube](https://www.youtube.com/) for the reference Short the user links, to read its ranking order, labels, timing and sound before building. Carry the URL into `browser.browse` and verify the list and the number 1 treatment there.

- [Instagram](https://www.instagram.com/) for a reference reel the user links, to read its moments and title bar before building. Carry the URL into `browser.browse` and verify the moments there.

## Alternatives for better results

- Offer a small set of topics for the user to pick from when the topic is uncertain, because one approved topic beats several rendered guesses.

- Build the same countdown from license-free clips when the user wants a ranking video that can be posted, because lifted clips can never go up.

## References

- [history.md](history.md) for the version history behind each rule, with what failed in Coke v5 to v9, Pranks v1 to v5 and Chicken v1 to v7 and what fixed it, and the v3 rules, Uncanny Strength, the Pinterest batch, the cousin-style batch, the Luck v2 and v3 framing fixes, the Snowball reorder, the Dad Strength clean and reorder, the Uncanny Strength (cousin) clean and reorder, and the Aggressive Dog Barks heading. Open it with `muse.read` when a rule's reason is unclear or a new version repeats an old defect.

- [~/memory/topics/private-rankings.md](~/memory/topics/private-rankings.md) for the full chronology, sources and judgment calls. Open it with `muse.read` when the history file does not settle a question.
