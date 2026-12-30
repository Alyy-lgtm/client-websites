# Before/after evaluation history

All rounds use the same prompt in `evals/skill-behavior/before-after-2026-09/`, are n=1 per condition, and are self-graded. Scores keep the rubric of the round they were published under; historical scores are not re-scored against the revised prompts. The current checklist is the 30-item scale (17 anti-slop + 13 per-frame).

## Round 4 (current scale, 30 items)

Five artifacts from the same prompt, scored on the 30-item scale: baseline 21, round 1 19, round 2 23, round 3 23, round 4 **25**. Totals after the 2026-09-09 item-9 lightness floor; before it, 20/18/22/23/24.

Round 4 is the only run to pass anti-slop item 17 (its hero is the Blender-baked `timber-cottage-t3.glb`), recovers the viewport fit round 3 lost, and documents a tier and a blueprint per object class from `host-probe.py` and the quality brief. It is also the most expensive scene of the five: **7,242 draw calls and 882 k triangles per drawn frame at 2.3 fps** under SwiftShader, measured by the grader because the run wrote "not measured" while asserting 60 fps. Three of its seven named views are damaged by camera placement, one of which it does not notice. Scored frames are SwiftShader for comparability with runs 1–3; a labelled GPU set is published beside them and is not scored. Item 17 and the T3 tier were authored in the same week by the same author, so that margin is the least independent result in the set.

The capture usable-view check was calibrated on the five eval runs: it flags round 4's `lane`, `square`, and `cottage` views, and every overview is usable. Anti-slop item 9 gained an HSL lightness floor of 0.2, and the five runs were re-read under it: 21/19/23/23/25.

## Round 3 (29-item scale: 16 anti-slop + 13 per-frame)

Four artifacts from the same prompt: baseline, with-skill, with-skill after the render-loop fix, and with-skill after the kit steps. Totals 20 / 18 / 22 / 23. Round 3 is the only run to pass the detail-ladder and saturation items and the first with-skill run whose selection framing works; it also costs 4,773 draw calls per frame at 5 fps and regresses viewport fit. Software-rendered.

## Earlier rounds

Rounds 1 and 2 are the with-skill artifacts in the round 3 and round 4 totals above (19 and 23 on the 30-item scale after the item-9 floor; 18 and 22 before it). All four published before/after runs were re-scored on the 17 + 13 scale from their existing frames (20 / 18 / 22 / 23); item 17 fails in all four, because none ships a texture map or baked occlusion. Item 17 stands as a bar for the next run rather than a discriminator among these. Scores published against the 16 + 13 scale, and earlier against the 15 + 13 scale, are superseded.
