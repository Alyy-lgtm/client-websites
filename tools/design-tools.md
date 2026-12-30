# Design tools — the 5 tools

> Installed and verified 2026-12-24, $0 spent, no accounts created. The
> tools themselves (npm packages, MCP connectors) live on the build machine
> and in Muse's connectors — this file documents them so any Claude working
> from this repo knows what they are and how to use them. The skills that use
> them (`hairline-create`, `hairline-adopt`, `unslop`, `hallmark`) are in
> `.claude/skills/`.

## 1. Astryx — the design system

- **What it is:** Meta's open-source React design system (MIT, beta 0.7.x).
  180 accessible components, 7 themes, page templates. Built on React 19 +
  StyleX. Docs: https://astryx.atmeta.com. Source:
  https://github.com/meta/astryx.
- **How to use it:** Search the component catalog (MCP or CLI), read the
  props, themes, and templates — then rebuild the look in the site's own
  HTML and CSS. Do NOT drop React components into a plain-HTML site
  directly; use Astryx as the design reference.
- **Limits:** Beta — APIs can change across 0.x. React 19+ required to use
  the components in a real app. Charts still canary.

## 2. Hairline — the line figures

- **What it is:** 33 isometric SVG line figures that react to the pointer
  (Terrain, Keyboard, Vault, Riffle, and more). MIT-licensed, ESM-only, zero
  runtime dependencies. Site: https://hairline.lucasmarkes.com. Source:
  https://github.com/lucasmarkes/hairline.
- **How to use it:** `import { terrain } from "@lucasmarkes/hairline"`, then
  `terrain(element, { intensity: 0.8 })`. Or follow the `hairline-create`
  skill to draw a brand-new figure, or `hairline-adopt` to turn an existing
  SVG into a Hairline figure.
- **Limits:** Figures fill their parent at a 5:4 aspect ratio. The default
  dark fill is #08090a — on any other dark background the slabs show.

## 3. Unslop — the de-slop playbook

- **What it is:** The playbook for turning AI-looking UI into a designed
  interface (CC-BY-4.0). Fixes spacing, color, icons, copy, type, layout,
  details, visuals, and motion — in that order.
- **How to use it:** Read the skill and run its audit-then-redline passes
  over the page files.
- **Limits:** A design process, not a component library. It never invents
  metrics or testimonials; real material must be supplied.

## 4. Hallmark — the design skill + checker

- **What it is:** A free MIT design skill for AI coding assistants. 50
  visual themes, 21 page shapes, and a hard floor of rules that bans AI
  defaults (purple-to-blue gradients, cards in cards, emoji icons, invented
  metrics). Includes `sloplint`, a checker that renders the page at eight
  widths. Source: https://github.com/nutlope/hallmark.
- **How to use it:** Follow the skill to build a new page, or run
  `sloplint.mjs <file-or-dir>` to lint an existing page (add `--json` for
  machine output). The skill never touches an existing design unless named
  (for example `/hallmark redesign <path>`).
- **Limits:** Full browser render checks (`--render`, screenshots at eight
  widths) need `puppeteer-core` plus Chrome. Static checks run without them.

## 5. 21st.dev — the component catalog

- **What it is:** The 21st Dev MCP server (formerly Magic MCP). Searches the
  catalog of UI components, themes, and templates and retrieves component
  code.
- **How to use it:** Search and retrieve a component, then build with a
  coding agent. Free tier: 2 component retrievals per day; AI generation is
  off (0 credits). Never retry generation on this plan.
