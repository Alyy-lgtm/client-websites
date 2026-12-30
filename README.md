# Client Websites — every skill, tool, and instruction, no compromises

A repo that collects **everything needed to build professional, classy,
fully-optimized websites for clients** — all 43 skills, the 5 design tools,
and the master instruction that Claude must follow **all** of them — so a
client website is never a compromise.

## The idea

"Make it look good" changes almost nothing, because it doesn't say what is
missing. The skills in this repo name exactly what is missing — design,
build, motion, verification, workflow — one skill at a time, each one a
switch you turn on. This repo gathers all of them in one place, with the
instruction that Claude must use **every applicable one**, according to each
website's own requirements.

## What's in here

| Folder / file | What it is |
|---|---|
| `CLAUDE.md` | **Read first.** The master instruction: use EVERY skill, no skipping, no compromise. Plus the hard rules (no audit button, no fake content, no AI slop). |
| `.claude/skills/` | 43 skills — website design, website building, video, and workflow skills. Claude Code reads `SKILL.md` files from here automatically and uses them by name. |
| `tools/design-tools.md` | The 5 design tools — what each one is, and how to use it. |
| `tools/website-design-skills.md` | 3 design skills + 2 tools from the video — Emil Kowalski, Impeccable, Taste (247), Figma MCP, Playwright. |

## The skills (43)

**Website design (7):** `ui-skills`, `ui-ux-pro-max`, `hallmark`,
`unslop`, `motionsites-web-builder`, `design_system_extraction`,
`rankio_website_verification`.

**Website build & motion:** `motionmaxxing`, `hyperframes`,
`stage-type-motion`, `orbital`, `3dviz-pro-max`, `arena_html_animation_render`.

**Video:** `make-the-film`, `earshot`, `brand_war_tweet_shorts`,
`rankio_reels`, `ricksclips_shorts`, `in-this-town`, `video-shotcraft`,
`private_ranking_videos`.

**Workflow & quality:** `writing-plans`, `executing-plans`,
`dispatching-parallel-agents`, `systematic-debugging`,
`verification-before-completion`, `test-driven-development`,
`using-superpowers`, `diagnosing-superpowers`, `brainstorming`,
`receiving-code-review`, `requesting-code-review`,
`finishing-a-development-branch`, `using-git-worktrees`,
`writing-skills`, `hairline-create`, `hairline-adopt`,
`mascot_cutout_repair`, `watermark_removal`, `lemo-opuscar`,
`antigravity`, `avatar_changes`.

## The design tools (5)

1. **Astryx** — Meta's open-source React design system (180 components, 7
   themes). Use as a design reference: read props, themes, templates, then
   rebuild the look in the site's own HTML/CSS.
2. **Hairline** — 33 isometric SVG line figures that react to the pointer.
   `hairline-create` draws a new figure; `hairline-adopt` turns an existing
   SVG into one.
3. **Unslop** — the playbook for turning AI-looking UI into a designed
   interface. Fixes spacing, color, icons, copy, type, layout, details,
   visuals, motion — in that order.
4. **Hallmark** — design skill with 50 visual themes, 21 page shapes, and a
   hard floor that bans AI defaults (purple-to-blue gradients, cards in
   cards, emoji icons, invented metrics). `sloplint` checks a page at eight
   widths.
5. **21st.dev** — UI component catalog: search themes and templates,
   retrieve component code, then build with it.

## From the video: 3 design skills + 2 tools

From "3 skills + 2 tools that make Claude build websites that look
pro-designed" (Peter Griffin AI) — full detail in
`tools/website-design-skills.md`:

- **Emil Kowalski's design skills** (ex-Vercel, ex-Linear) — the small
  details that make a website feel polished, like smooth animations.
- **Impeccable** — a real design vocabulary (layout, typography, color,
  polish) that flags the usual AI design tells.
- **Taste (247)** — built from a study of 247 real websites: pick an art
  direction, use real photos from open archives, check in a real browser.
- **Figma MCP** — Claude reads Figma designs and turns them into code.
- **Playwright** — Claude opens the site in a real browser and tests it.

Skills + tools = Claude designs, builds, AND checks its own work.

## How Claude uses it

1. Read `CLAUDE.md` first.
2. Read the client's brief — build to THAT website's requirements.
3. Read the design skills, then the build skills, then the workflow skills.
4. Build the website — design first, then build, then verify.
5. Check the finished website against every applicable skill: each one must
   have a visible effect. If one doesn't, the website is not finished.

## What this repo does NOT contain

- **No credentials.** No passwords, API keys, or tokens.
- **No fake content.** No invented clients, results, or reviews.
- **Nothing invented.** Every skill and tool in here is one Alyy had
  installed. Nothing added.

## Notes

- A skill is a method, not a machine: skills do not give Claude Code a GPU.
  Video rendering still needs a GPU machine.
- Big media files (videos, images, audio) and `.venv` / `.git` /
  `node_modules` folders were excluded to keep the repo clean. The skills'
  methods (SKILL.md + scripts + small references) are all here.
- Earshot's Python environment (`.venv`) is not included — the skill's docs
  and scripts are, but running Earshot tools needs its env installed.
