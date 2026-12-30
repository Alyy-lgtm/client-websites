# RicksClips Vertical Shorts

## Plan the short around the locked formula

- Build a vertical 1080 by 1920 short from an approved script and keep the script locked once the user approves it.

- Open with a short punchy third person hook that puts the hero in an insane action first, then reveal the real mechanism late in the story.

- Keep every scene moving with a clear subject, a clear action and sound that supports the action.

- Deliver visuals only when the user will add the voiceover later, and deliver the script broken into timed segments for that recording.

## Approve the look and lock the timing before you render

- Check what character looks the engine can actually produce before you promise a style to the user.

- Build stills of the closest match to the reference style and show them to the user first.

- Start the full render only after the user approves the look in the stills.

- Write a timed shot sheet from the locked script before you render, with expression and camera and effect and sound cues tied to word times.

- Give every line a visible action and keep every character moving, because a character who stands still reads as a failed video.

- Build every prop and set fully with texture and detail, and never use a flat plane or a half built prop as an environment.

## Render in segments and stitch

- Render a long video in small segments instead of one full length render, and keep each finished segment on disk before you start the next one.

- Check the scene file named in a render brief against the scene that produced the approved stills before launching, because the Never Blink local brief named scene_full.py, the unfixed original, while the approved stills came from scene_fix.py, and rendering the unfixed file would have reproduced the three QC rejected stills across all 735 frames. Diff the two files when unsure which one is fixed.

- Resume after an interruption from the next unfinished segment, and never restart a segment that already completed cleanly.

- Stitch the finished segments only after every segment exists, then run quality checks on the stitched file.

- Run final renders one at a time in queue order, while light preparation for another video may run in parallel in a separate folder.

- Pass an explicit color and seed to textured materials, because a textured material without a color can crash the bundle.

- Treat a still taken at a given time as the frame at that exact second, because a camera change a fraction of a second later is not yet active.

## Render on Kaggle GPU and keep the local backup honest

- Render a 3D short on Kaggle GPU when the local machine has no GPU, because local CPU rendered the One Big Question short at about 15 seconds per frame and a 37 second short at 1107 frames takes about 10 hours.

- Expect about 5 to 8 seconds per frame on a Kaggle T4 x2, which took about 2 hours 10 minutes for the 37 second One Big Question Zeck short, not the 1 to 3 seconds per frame first estimated.

- Give a Kaggle GPU time estimate from the measured per-frame rate of a completed segment, with the worst case bound worked out from that same rate alongside it, because the One Big Question estimates moved from 30 to 60 minutes to 1 to 1.5 hours to about 03:00 and then to 04:00 to 04:30 before the video landed at 03:58.

- Keep render logs and frames in the workspace, never in /tmp, because a VM restart wipes /tmp and kills a running render, while frames already on disk in the workspace survive.

- Reinstall the kaggle CLI after a VM restart, because the restart wipes pip installed tools while the token file in the home directory survives, and a remote Kaggle kernel keeps running through the restart.

- Treat a Kaggle 403 as transient until a live check proves otherwise, because the 403s on every kernel endpoint cleared on a live re-check about 5 minutes later with the same token unchanged since Dec 21. Re-run a kernel status call and a competitions list call on the same token before asking the user for a new token.

- Remember Kaggle allows 2 concurrent GPU sessions, so a queued spare kernel occupies a slot and blocks a segment push. Never cancel a spare kernel the user ordered kept without his explicit override, because the Never Blink stills kernel held a slot for 17 hours while seg3 could not be submitted.

- Start the next segment as soon as the previous one finishes, and check for an idle gap, because the local backup sat idle after the mystery segment finished and the proof segment had never started.

- Watch a stuck Kaggle queue with a recurring 5 minute cron, not a one-shot poller, because the V6 and V7 pollers each stopped after one poll and the queue went unwatched between checks, while the durable 5 minute cron kept polling.

- Measure the local pace on one frame of the actual scene before quoting a local ETA, because the Never Blink scene measured 7 minutes 7 seconds per frame at 64 samples, 735 frames about 87 hours, while the One Big Question local figure was about 15 seconds per frame and does not transfer to a new scene.

## Render on Colab GPU when Kaggle is stuck

- Treat Colab GPU as a fallback at the user order only, never as the standing route, because Kaggle GPU is the standing route and Colab was a one-off fallback for Never Blink when the Kaggle queue sat dead for a day and the local render was stopped on the user order.

- Never quote a Colab segment time before a segment completes, because the Never Blink seg1 estimate of 45 to 60 minutes proved wrong at 3 hours 20 minutes, about 49 seconds per frame of wall clock including the Blender and asset download, and all three segments run about 10 to 11 hours when clean. Give a Colab time estimate only from the measured rate of a completed segment, with the worst case bound alongside it.

- Sign in to Colab as alyy.cest@gmail.com only, because Google defaults to the disabled ytfine0@gmail.com account with a "Verify it is you" prompt and that account must never be used. A retry sign-in can ask for a code emailed to alyy.cest@gmail.com, and Gmail is not connected, so the user sends the code himself.

- Never trust a script print that says a file was saved to Drive, because the Never Blink seg1 script printed "SAVED TO DRIVE" while os.makedirs on an unmounted Drive path had silently made a local look-alike folder, so the frames were lost when the runtime ended and no copy existed in Drive. Copy to Drive only when os.path.ismount("/content/drive") is true, and verify the copied size before claiming the copy exists.

- Split each segment zip into chunks of about 100 MB with a SHA-256 for each chunk, and download each segment's chunks right after that segment finishes and before the next segment starts, because the single 559 MB seg1 zip stalled at about 95 percent over 35 minutes, the runtime was then terminated, and all 245 rendered frames were lost.

- Stop on a Colab GPU usage limit error and never promise when it resets, because the limit was still on about 5 hours after the first session ended, checked Dec 26 at 01:55 PKT, and no segment ran in the retry. Paid Colab compute units are not an option, so the next attempt waits for the user say-so after the limit lifts.

## Lightning AI Studios as a third free GPU route (unproven, Dec 26)

- Treat Lightning AI Studios as a third free GPU route only after the user says yes, because it was researched on Dec 26 after the Kaggle queue sat dead and the Colab free GPU limit was exhausted, and no Blender render has run on it yet, so the first segment is the proof, not a repeat of a proven route.

- Remember the free plan costs $0 with no card, only a phone number verification at signup, and the T4 GPU costs $0.55 per hour, because the live pricing page on Dec 26 showed 40 free credits per month while other guides say 5 at signup or 15 per month, so the dashboard after signup shows the exact grant and the 40 figure is not a promise.

- Carry the planning math of about 10 to 11 hours and about $6 of T4 credits from the measured Colab seg1 pace of 3 hours 20 minutes, and give no Lightning time estimate of its own before a Lightning segment completes, because the estimate discipline for a new route is the same as for Colab.

- Start only after Alyy creates the account himself at lightning.ai with Google as alyy.cest@gmail.com plus phone verification and no card, because the signup needs his Google account and his phone number and Iggy cannot do it for him.

- Use the adapted segment scripts at ~/workspace/new-niche/never-blink/lightning/ (seg1, seg2 and seg3_lightning.py with README.md), because they reuse the Colab drivers with the same fixed scene and the same frame checkpointing, with the Drive copy replaced by Studio-home chunks plus a .done marker, and they are syntax-checked and diff-verified against the approved stills scene but not render-tested.

- Expect a free machine to be reclaimed mid-run and resume from the checkpointed frames instead of restarting the segment, because the scripts keep already-rendered frames in the Studio home and re-running a segment renders only the missing frames.

- Do not re-pitch the dead ends checked the same day, because SageMaker Studio Lab closed to new users on 2026-07-30, Modal needs a card, Paperspace free GPU is a slow 2015 M4000 with public projects, ZeroGPU gives 5 minutes per day and JANCTION gives 1 still per day, so Lightning AI was the only real option found.

## Caption locally without a large download

- Derive caption timing from the locked script text and local audio analysis when the script and the voice track are known.

- Do not download a large speech model from a remote host to time captions, and do not retry a download that spawns approval cards.

- Keep the build local only when a remote step would need an approval the agent cannot give, and tell the user plainly when that step is blocked.

- Use the transcribe recordings skill when a transcript is truly needed, and follow its local chunked method instead of fetching a new model.

## Check scenes and report honest progress

- Probe a stills fix at low resolution before the full-res re-render, because the Never Blink fixes were judged at 540 by 960 and 16 samples per pixel first and 2 of the 6 probe stills needed changes, which saved full-res time. Render the full-res set only after the probe passes.

- Check a still from every scene before the final render for framing, blocking, a missing subject and an empty shot.

- Fix a blocked camera, a subject out of frame or a missing hero before you render, because those faults survive into the finished video.

- Reject a still where a prohibition overlay hides the prop it marks. The Never Blink hair-dryer still failed because a full-frame red X left only a pink sliver and a nozzle tip visible, so the X alone could not prove "do not grab a hair dryer". Size the overlay to the prop, centred over the prop in the hand, so the prop stays readable through it. The Never Blink fix shrinks the red cross from scale 0.75 to 0.38, proven by a 13 of 13 pass at full resolution.

- Reject a still where a blur effect leaves no readable shape. The Never Blink blurry still failed as a total out-of-focus colour gradient with no grandpa and no lamp, because focus distance 0.5 with the subject at 2.8 m and f-stop 0.25 put everything out of focus. Set the focus distance just behind the subject, about 2.3 m when the subject is at 2.8 m, and use a larger f-stop, about 1.5, so shapes stay readable through a soft blur. Focus at the subject distance itself makes the subject sharp and kills the blurry gag, so it is the wrong value here.

- Reject an embrace still where the arms wrap a prop instead of the person, where a prop hides the face, or where the person is half out of frame. The Never Blink hug still failed on all three: Max hugged the lamp pole, the lampshade hid his face completely, and grandpa stood half out of frame at the far edge. Move the person next to the character at hug distance, yaw the character about 75 degrees toward the person so the arms wrap the person, move the prop out of the face line, and widen the camera so both people are fully in frame.

- Reject a prop built from repeated identical tubes, because it reads as ribbing or tape instead of the object. Grandpa's moustache was six parallel white tubes stacked into a ribbed band covering his whole mouth and read as white tape. Build it as two tapered halves, inner radius about 0.0045 tapering to about 0.0028 at the outer end, with a centre parting, following the upper lip only, with the mouth visible below.

- Do not patch a hair mesh gap with a floating cap, because the Never Blink crown patch floated about 14 mm above the crown like a brown disc while the hole stayed visible, which reads worse than the hole. Leave the gap and disclose it as a parting instead of re-attempting the patch.

- Whiten grey hair by setting the base colour directly, about 0.85, 0.85, 0.82, on the hair and the eyebrows, because a multiply tint cannot lighten the hair. The Never Blink grandpa read old with a smooth white cap after the direct set, though the strand texture was lost.

- Re-check a shifted floating element at full resolution to confirm it clears every face, because the first Never Blink still 13 shift fixed a clipped Z and left the smallest Z overlapping a painted eye, which needed a second lift of 0.05 in z and minus 0.01 in x before both eyes read clear.

- Check the finished video for black or frozen frames, caption timing, audio sync and loudness before delivery.

- Verify the finished video against the timed shot sheet, and check that each expression and effect and sound lands at its locked word time.

- View every frame of a finished video yourself before you send it, and never send a video you know is flawed. Fix the flaws first and send only after your own verification passes, because the user gives the verdict and never does the quality check.

- Turn denoising on for GPU renders and verify zero grain at full resolution, because Alyy ordered grain free frames and the stills showed noise on skin and wall before denoising.

- Loop a single frame image when burning a caption onto a video with ffmpeg, because a fade on a single frame PNG evaluates at PTS 0 and stays invisible, which fails silently.

- Check that every locked caption line exists in the caption source files before the render, because the end card subline was missing from its caption file and the 46pt spec would have clipped it at 1080 wide.

- Check that the upload pack describes the video actually delivered, because the flat version upload pack described the long form three proofs while the 37 second Short covered only one.

- Say a render has started only after the render session is actually open and frames exist on disk. A plan to render is not a render, and a pack ready to upload is not a render in progress.

- Deliver a fixed video under a new filename, because reusing the old filename can make the app serve the cached old file and the user will conclude nothing changed.

- Ground every status update in completed segments, file growth or a live process check, and never invent a percentage or a finish time.

- Say when a time estimate is uncertain.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a render into more segments when restarts are frequent, because a shorter segment bounds the work a restart can lose.

- Ask the user for the voice track or the locked script before you start a render that depends on either one.

- Offer a timed segment script for the user to record against when no voice track exists, instead of delaying the visuals.

## References

- [~/memory/topics/one-big-question.md](~/memory/topics/one-big-question.md) for the full One Big Question arc, the Kaggle GPU render log and the final delivery. Open it with `muse.read` when a render rule's reason is unclear or a new render repeats an old failure.

- [~/workspace/new-niche/never-blink/logs/qc-report.md](~/workspace/new-niche/never-blink/logs/qc-report.md) for the Never Blink stills QC, with the exact failure frames, the focus and f-stop values, and the prescribed fixes. Open it with `muse.read` when a stills rule's reason is unclear or a new still repeats an old defect.

- [~/workspace/new-niche/never-blink/logs/qc-report2.md](~/workspace/new-niche/never-blink/logs/qc-report2.md) for the Never Blink re-render QC, with the proven fix values, the probe-first round, the failed crown patch and the Z-over-eye re-check. Open it with `muse.read` when a proven fix value is in question.

- [~/workspace/new-niche/never-blink/logs/WORKLOG.md](~/workspace/new-niche/never-blink/logs/WORKLOG.md) for the Never Blink render arc, with the local launch on the fixed scene, the measured 7:07 per frame pace, the Colab seg1 render and loss, the GPU limit retry stop and the watcher. Open it with `muse.read` when a render-route rule's reason is unclear or a new render repeats the Colab failure.

- [~/workspace/new-niche/never-blink/lightning/README.md](~/workspace/new-niche/never-blink/lightning/README.md) for the Lightning AI route, with the free-plan terms, the cost math, the setup steps and the dead ends checked Dec 26. Open it with `muse.read` when a Lightning run is ordered or a new free GPU route is proposed.
