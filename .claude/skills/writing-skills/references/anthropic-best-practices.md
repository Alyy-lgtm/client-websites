# Skill authoring best practices

Anthropic's official guidance on writing effective Skills that agents can discover and use. Good Skills are concise, well-structured, and tested with real usage.

Sources: [Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) (conceptual background, Skill structure, how Skills work), [context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows). The writing-skills SKILL.md points here as its official guidance. Local rules in `references/discovery.md` differ from Anthropic in one place — descriptions in this collection are when-only, never a workflow summary — see Descriptions below. Discovery.md also gives the local keyword, naming, and token-budget rules, and the SKILL.md TDD sections cover testing Skills with subagents.

## Concise is key

The context window is a public good, shared with the system prompt, conversation history, other Skills' metadata, and the request. At startup only the metadata (name and description) from all Skills is pre-loaded. Agents read SKILL.md only when the Skill becomes relevant, and read additional files only as needed. Once an agent loads SKILL.md, every token in it competes with conversation history and other context, so conciseness still matters.

Assume agents are already very smart. Only add context they don't already have. Challenge each piece of information: "Does the agent really need this explanation?", "Can I assume the agent knows this?", "Does this paragraph justify its token cost?"

````markdown
## Extract PDF text

Use pdfplumber for text extraction:

```python
import pdfplumber

with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```
````

That assumes the agent knows what PDFs are and how libraries work. A version that first explains PDFs, lists libraries, and walks through installation spends about three times the tokens to say the same thing.

## Frontmatter, naming, and descriptions

SKILL.md frontmatter requires two fields: `name` (64 characters maximum) and `description` (1024 characters maximum). For complete structure details, see the [Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#skill-structure).

### Naming

Use gerund form (verb + -ing) for Skill names: "Processing PDFs", "Analyzing spreadsheets", "Managing databases", "Testing code", "Writing documentation". Noun phrases ("PDF Processing", "Spreadsheet Analysis") and action-oriented names ("Process PDFs", "Analyze Spreadsheets") are acceptable alternatives. Locally, skill names use only letters, numbers, and hyphens. Avoid vague names ("Helper", "Utils", "Tools"), overly generic ones ("Documents", "Data", "Files"), and inconsistent patterns within one skill collection.

### Descriptions

The `description` field is what enables discovery, and there is exactly one of it. Include both what the Skill does and when to use it, with specific triggers and key terms, so an agent can choose the right Skill from potentially 100+ available Skills. The rest of SKILL.md holds the implementation details.

Always write the description in third person: it is injected into the system prompt, and inconsistent point of view can cause discovery problems. Good: "Processes Excel files and generates reports". Avoid: "I can help you process Excel files" and "You can use this to process Excel files".

```yaml
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

```yaml
description: Analyze Excel spreadsheets, create pivot tables, generate charts. Use when analyzing Excel files, spreadsheets, tabular data, or .xlsx files.
```

```yaml
description: Generate descriptive commit messages by analyzing git diffs. Use when the user asks for help writing commit messages or reviewing staged changes.
```

**Local rule overrides the what+when rule above.** In this collection, the description says only when to use the Skill — triggering conditions and symptoms, starting with "Use when..." — and never summarizes the Skill's workflow. `references/discovery.md` records testing where a workflow-summary description caused an agent to follow the description instead of reading the Skill. The Anthropic examples above are the general source; follow the when-only rule here, and keep the description under 500 characters if possible.

Avoid vague descriptions such as "Helps with documents", "Processes data", or "Does stuff with files".

## Degrees of freedom

Match the level of specificity to the task's fragility and variability.

| Freedom | Use when | Form |
|---|---|---|
| High | Multiple approaches are valid; decisions depend on context; heuristics guide the approach | Text instructions, e.g. a code-review process: analyse structure, check bugs and edge cases, suggest readability improvements, verify project conventions |
| Medium | A preferred pattern exists; some variation is acceptable; configuration affects behaviour | Pseudocode or scripts with parameters, e.g. `generate_report(data, format="markdown", include_charts=True)` |
| Low | Operations are fragile and error-prone; consistency is critical; a specific sequence must be followed | Exact scripts, e.g. `python scripts/migrate.py --verify --backup`, with "do not modify the command or add additional flags" |

Think of the agent as a robot on a path: a narrow bridge with cliffs on both sides needs exact instructions and guardrails (low freedom, e.g. database migrations in exact sequence); an open field with no hazards needs only general direction and trust (high freedom, e.g. code review).

## Structure and progressive disclosure

SKILL.md is an overview that points agents to detailed materials as needed, like a table of contents. Keep its body under 500 lines; split content into separate files when approaching that limit.

- A basic Skill is just SKILL.md. As it grows, bundle additional files — form guides, API references, examples, scripts — that agents load only when needed.
- Keep references one level deep from SKILL.md. Agents may preview files referenced from other referenced files with commands like `head -100`, and get incomplete information. Link every reference file directly from SKILL.md.
- For reference files longer than 100 lines, put a table of contents at the top, so a partial read still shows the full scope: authentication and setup, core methods, advanced features, error handling, code examples.

Full directory shapes and the three disclosure patterns (high-level guide with references, domain-specific organisation, conditional details), plus how the filesystem runtime makes this work, are in `anthropic-progressive-disclosure.md`.

## Workflows and feedback loops

Break complex operations into clear, sequential steps. For complex workflows, give a checklist the agent copies into its response and checks off as it progresses; clear steps prevent skipping critical validation.

Use the feedback-loop pattern for quality-critical work: run validator, fix errors, repeat. The validator can be a script (validate edited XML, fix, re-validate, only proceed when it passes, then rebuild) or a reference document (draft against STYLE_GUIDE.md, review against its checklist, revise, re-review, only proceed when all requirements are met).

Full worked workflows — a research-synthesis workflow, a PDF form-filling workflow, and both feedback loops — are in `anthropic-workflows-patterns.md`.

## Content guidelines

Don't include information that will become outdated. Put superseded information in an "Old patterns" section, so it gives historical context without cluttering the current method; see `anthropic-workflows-patterns.md` for the example.

Use one term throughout the Skill. Don't alternate between synonyms for the same thing: "API endpoint", "URL", "API route", and "path"; "field", "box", "element", and "control"; "extract", "pull", "get", and "retrieve".

## Common patterns

- **Template:** provide templates for output format and match strictness to the need — an exact template ("ALWAYS use this exact template structure") for strict requirements such as API responses, a sensible default the agent may adapt for flexible guidance.
- **Examples:** where output quality depends on seeing examples, give input/output pairs, as in regular prompting. They show the desired style and level of detail more clearly than descriptions.
- **Conditional workflow:** guide the agent through decision points ("Creating new content? Follow the creation workflow. Editing existing content? Follow the editing workflow."), and if a workflow gets large, push it into a separate file and tell the agent which file to read for the task.

The full template, commit-message, and conditional-workflow examples are in `anthropic-workflows-patterns.md`.

## Evaluation and iteration

Create evaluations **before** writing extensive documentation, so the Skill solves real problems rather than documenting imagined ones:

1. Identify gaps: run the agent on representative tasks without a Skill and document specific failures or missing context.
2. Create three scenarios that test those gaps.
3. Establish a baseline: measure performance without the Skill.
4. Write minimal instructions: just enough to address the gaps and pass the evaluations.
5. Iterate: run the evaluations, compare against the baseline, and refine.

Develop Skills iteratively with the agent: one instance ("Agent A") creates and refines the Skill, another fresh instance ("Agent B") tests it on real tasks. Work a task with Agent A without a Skill first, notice the context you repeatedly provide, ask Agent A to capture the reusable pattern, review it for conciseness, organise it, test it with Agent B, and iterate on what Agent B misses. Gather team feedback the same way: share the Skill and ask whether it activates when expected, whether instructions are clear, and what is missing.

As you iterate, watch how agents navigate the Skill: unexpected exploration paths, missed connections to important files, overreliance on one section (consider moving that content into SKILL.md), and content never accessed (it may be unnecessary or poorly signalled). Iterate on these observations, not on assumptions.

The evaluation JSON format and the full Agent A / Agent B creation and iteration steps are in `anthropic-evaluation-iteration.md`.

### Test with all models you plan to use

Skills are additions to models, so effectiveness depends on the underlying model. What works for Opus may need more detail for Haiku. Check each: Haiku (fast, economical) — does the Skill give enough guidance? Sonnet (balanced) — is it clear and efficient? Opus (powerful reasoning) — does it avoid over-explaining? Aim for instructions that work well across all of them.

## Anti-patterns

- **Windows-style paths:** always use forward slashes, even on Windows — `scripts/helper.py`, not `scripts\helper.py`. Unix-style paths work across all platforms; Windows-style paths cause errors on Unix systems.
- **Too many options:** don't list every alternative ("You can use pypdf, or pdfplumber, or PyMuPDF, or pdf2image, or..."). Provide a default with an escape hatch: "Use pdfplumber for text extraction" — and for scanned PDFs requiring OCR, use pdf2image with pytesseract instead.

## Skills with executable code

The detail in `anthropic-executable-code.md` applies only to Skills with executable scripts; markdown-only Skills skip it. In brief: scripts should solve problems rather than punt errors to the agent, with explicit error handling and every constant justified (no "voodoo constants"); pre-made utility scripts are more reliable than generated code, save tokens and time, and ensure consistency — state clearly whether the agent should execute a script or read it as reference; use visual analysis where inputs can be rendered as images; for batch, destructive, or high-stakes work, create a verifiable intermediate plan file and validate it before executing (plan-validate-execute); list required packages and verify them against the [code execution tool documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool); use fully qualified MCP tool names (`ServerName:tool_name`, e.g. `BigQuery:bigquery_schema`); and never assume a package is installed — name the install step.

## Checklist

Before sharing a Skill, run the full checklist in `anthropic-checklist.md`: core quality, code and scripts, and testing (at least three evaluations, tested with Haiku, Sonnet, and Opus, tested with real usage scenarios, team feedback incorporated).

## Further reading

- [Get started with Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart) — create your first Skill
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills) — create and manage Skills in Claude Code
- [Use Skills with the API](https://platform.claude.com/docs/en/build-with-claude/skills-guide) — upload and use Skills programmatically

## Detail Files

- `anthropic-progressive-disclosure.md` — Directory shapes, the three progressive-disclosure patterns, one-level-deep references, table of contents for long reference files, and the runtime environment (how agents access Skills and scripts). Open with `muse.read` when structuring a Skill with more than a short SKILL.md.
- `anthropic-workflows-patterns.md` — Full worked workflows (research synthesis, PDF form filling), both feedback loops, the "Old patterns" example, strict and flexible templates, commit-message input/output examples, and the conditional workflow pattern. Open with `muse.read` when writing a multi-step workflow, feedback loop, or output template.
- `anthropic-evaluation-iteration.md` — Evaluation JSON format, Anthropic's note that it provides no built-in evaluation runner, and the full Agent A / Agent B creation and iteration steps. Open with `muse.read` when creating or improving a Skill.
- `anthropic-executable-code.md` — Solving rather than punting in scripts, justified constants, utility scripts, visual analysis, verifiable intermediate outputs (plan-validate-execute), package dependencies, MCP tool names, and not assuming tools are installed. Open with `muse.read` only when the Skill includes executable scripts.
- `anthropic-checklist.md` — The full pre-sharing checklist (core quality, code and scripts, testing). Open with `muse.read` before sharing a Skill.
