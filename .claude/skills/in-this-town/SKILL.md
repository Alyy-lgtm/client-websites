---
name: in-this-town
description: Make "In this town" blocky 3D story reels (Roblox-style look) on the user's own computer with Blender and bundled scripts, from script and voiceover to captions and final vertical video. Use when the user asks for an "In this town" video, a Roblox-style story reel or a twist-ending blocky 3D short.
---

# In This Town reels

A vertical story reel. A narrator says "In this town, [some everyday rule is reversed]…" over blocky, toy-like 3D shots. The story builds to a twist, and every word pops up as a big one-word caption.

Everything is built locally with free tools. The voice, render, caption and mix scripts are **already in this skill's `scripts/` folder: run them, don't rewrite them.** Claude writes only the story and the shots. The user approves the story and the voice before anything is rendered.

## Format (keep it locked)
- 1080×1920, 30 fps, 80–90 s, mastered to -14 LUFS (Instagram/TikTok/Shorts loudness).
- Blocky 3D look built in Blender from primitives: square heads, cylinder or box limbs, flat bright colours, simple faces. It's an **original** blocky style. Don't copy real Roblox logos, UI, avatars or game assets.
- STABLE cameras: locked off or a slow drift/push (8% framing change at most). No zooms, whip pans or fast orbits. The thing the caption names must be clearly on screen.
- One-word captions: bold white with a black outline, and key words in yellow. Captions sit at about 60% of the frame height.
- Narrator: one deep, calm male TTS voice (Kokoro `am_fenrir` by default), at its natural pitch. Text messages and machines in the story get a robot voice.
- Music: one dark, tense loop under the first half. It cuts dead on the mid-story hit, and after that the reel runs on sound design only.

## Setup (once per machine)
**Needs Claude Code on a computer with Blender.** In claude.ai chat or on a phone there is no Blender, so say that plainly, offer to write the script and shot list only, and point the user to Claude Code. Don't try to imitate the video another way.

`SKILL_DIR` below is the folder holding this file. Always quote paths. On Windows use `py` instead of `python3`.

1. Install Blender 4.2 or newer from blender.org if it's missing (Claude asks first).
2. Tell the user this downloads about 700 MB in total into `~/.in-this-town`, then run:
```bash
python3 "SKILL_DIR/scripts/setup.py"
```
It works with any Python 3.8+, brings its own Python 3.12 and ffmpeg, and ends with `READY`. If it stops, it says what to fix. Don't install `kokoro`, `spacy` or Homebrew ffmpeg instead; those are what break.

3. First time only, prove it works with the bundled 9-second example:
```bash
cp -R "SKILL_DIR/example" ./test-episode
python3 "SKILL_DIR/scripts/make.py" ./test-episode all --draft
```
Show the user the video. Only then start their own episode.

**Each episode** starts as a copy of `example/`, with:
- `vo_lines.txt`: the narration;
- `episode.json`: title, voice, shots, sounds, yellow words, music;
- `shots.py`: one block of Blender code per shot;
- `build/`: made by the scripts.

Music is optional: put a royalty-free or self-owned file in the episode folder and set `"music": "loop.mp3"`.

## Budget rules (finish in about 2 hours, don't burn the usage limit)
1. **Lock the voiceover before any Blender render.** Shot lengths come from the VO, so re-rendering after a VO change wastes most of the effort.
2. **Two gates:** the script is approved, then the VO is approved, then you build. No previews in between, apart from one optional half-res cut.
3. **Use the bundled scripts, not reasoning.** Keep tool output short (`tail`, `grep`, one summary line per step). Never print big files or JSON.
4. **Render in one background run:** write every shot first, then `make.py <episode> render`. Finished shots are skipped, so a rerun only redoes what changed. Editing `shots.py` re-renders every shot, so batch the fixes.
5. **Look at images sparingly:** the contact sheet of the `--draft` run (`build/contact.jpg`), then the final one. No per-shot screenshots.
6. **Fix voice lines by rewording** the line or changing its speed, then rerun `vo`. It takes seconds.
7. **Disk:** check `df -h` first; you need 4 GB or more. Run one Blender at a time.

| Step | Time |
|---|---|
| Script | 15 min |
| VO and review | 15 min |
| Shot list and timing | 10 min |
| Blender (about 40 shots) | 60 min |
| Captions, mix, export, review | 20 min |

## 1. Script (story first: it does the heavy lifting)
Start from the user's idea. Pitch **2–3 hook/premise options** first, and write the full script only for the one they pick. Write `script.md` in the episode folder, about 250 words (about 88 s), in 8 beats:

| Beat | What happens |
|---|---|
| **Rule** | "In this town, [everyday thing reversed]", plus a visible rule element (a counter, clock or screen) |
| **World** | 3 funny but logical ways people adapted |
| **Hero** | The one exception, with a nickname |
| **Plant** | A harmless detail that later wins the day |
| **Incident** | "Until one night…": the music turns dark here |
| **Escalation** | Bigger stakes and a bigger plan ("until every screen on Earth…") |
| **Twist** | The rule is used against itself (a loophole), or reality turns out to be fake |
| **Sting** | A slow, creepy last line (robot voice), then a hard cut to black |

Genres that work best: creepy, or reality-twisting, with a twist that blows up at the end.

- **Suspense order, never linear.** Show the effect first (the mystery). Let characters miss the connection, then have the hero dig in and find it. Escalate, and reveal the cause or villain last. The villain looks innocent until the reveal. Keep the cast small (about 3 named roles).
- **The first line is the hook.** "In this town…" must grab on its first words and raise a question; each line then raises the next one.
- **Airtight logic.** Add a "viewer asks / story answers" table under the script. Every line needs an obvious reason to exist.
- **Show, don't say, at key moments.** Use a silent beat (e.g. the clock flipping) instead of narrating it.
- **The ending is slow:** a short false relief, then the shock.

**Writing for TTS (learned the hard way):**
- Use short sentences.
- Don't start a line with "A …" or "And …"; TTS swallows them, so join them to the previous sentence.
- No lone, abrupt one-word lines; they sound broken.
- Short names blur ("Mia" turns into "me"). Use roles in key lines ("my sister").
- Write numbers as words ("nine fifty-nine", "ten P M").
- Mark text messages and machine voices as `ROBOT|` lines.

Show the script with its logic table, and get approval.

## 2. Voiceover
1. Write `vo_lines.txt`, one line per row: `pause_after|text|speed` or `pause_after|ROBOT|text|speed`. Pauses are 0.15–0.45 s normally, about 2 s for a silent visual beat, and 0.4–0.7 s at the end. Speed 1.0–1.1 for narration, 0.95 for robot lines.
2. Run `python3 "SKILL_DIR/scripts/make.py" <episode> vo`.
3. Read the `word check` line. It prints what speech recognition heard; reword any narrator line that came out wrong. Robot lines are often misheard, which is fine: captions always use the script's words.
4. Send the user `build/vo.wav`, and get approval.

## 3. Shot list
- Plan 35–45 shots for 90 s (fewer is faster): shot, the exact words, the visual, the camera move, the sound.
- **Everything is pinned to word numbers**, counting every word in `vo_lines.txt` from 0. After the `vo` step, `build/words.json` lists them in order; use a one-line script to print the numbers instead of counting by hand.
- In `episode.json`, each shot has the word it starts on, and the first is always 0. Shots run until the next one starts.
- `sfx` sounds are `boom`, `glitch`, `drone` or any audio file in the episode folder, with `word`, optional `offset` (seconds) and `db`.
- `music_cut_word` is where the music stops dead (the mid-story hit).
- Keep faces in the top 55% of the frame, clear of the captions.

## 4. Blender
Write one `if/elif SHOT == "..."` block per shot in `shots.py`, following the example's blocks. `N` is the shot's frame count and `at(word)` is the frame a word is spoken on, so use those, never fixed numbers. Keep the top of the file and the last two lines as they are.

`scripts/lib.py` has `character`, `street`, `text`, `box`, `walk`, `idle`, `linear`, `camera`, `area`, `sun` and `world`. Characters face -Y; with `rot_z=PI` they face a camera on +Y, with the houses behind them. Build new sets (bedroom, classroom, shop) from `box` as functions in `shots.py`.

Check with `make.py <episode> render --draft` (half size), then `make.py <episode> edit --draft`, and look at `build/contact.jpg`. Then run `render` and `edit` without `--draft`. `--only s3,s4` renders just those shots. If a shot fails, the script prints Blender's error.

**Shot rules:**
- Wide by default, with an establishing shot for every new location. Use close-ups only for faces and reactions.
- One subject per frame, lit brighter than the background and facing the camera. No dark blobs in the foreground, and nothing clipping into walls.
- Objects read instantly and stay in true scale (a desk at hip height, a door 1.2× a character's height, the camera at chest height).
- Hands that hold something always show full arms connected to the body. Prefer a medium shot to a hands-only close-up.
- Villains look like villains: V-brows, a smirk, under or side light with a red rim.
- Show the exact action the VO names (sucked in, thumping, bursting, vanishing), in one readable wide shot.
- Speaking characters move their mouths. A TV must read as a TV: a bezel, a stand, a room around it, and the person filling the screen.
- Creepy scenes get a dark palette with one cold accent colour.
- Things coming out of a screen use a portal mask, a 3/4 camera angle and a glow where they touch.
- **Story:** every twist needs a stated cause, and every subplot pays off.

**Quality bar, raised each video:** motivated key light from screens or windows, rim lights, bloom, volumetric haze at night, and warm/cool contrast. Add texture (wood grain, fabric, worn plastic) instead of flat grey.

## 5. Export
`make.py <episode> edit` joins the shots, draws the captions, mixes the sound, masters to about -14 LUFS and writes `<title>.mp4` in the episode folder. Check `build/contact.jpg` once, then hand the file over.

**Caption for posting:** just the title plus 5 hashtags (#roblox, #inthistown, and 3 that fit the episode's topic). No long text.

## 6. Cleanup (only when the user says "final")
Delete the episode's `build/` folder. Keep the mp4, `script.md`, `vo_lines.txt`, `episode.json` and `shots.py`.

## What the user provides
1. The premise (one or two lines is enough).
2. Quick approvals at the two gates (script, then VO), with all notes in one message per gate.
3. Optionally one dark music loop (royalty-free), plus 4 GB of free disk, and heavy apps closed during the render.
