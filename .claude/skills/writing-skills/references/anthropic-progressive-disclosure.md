# Progressive disclosure — Anthropic best practices (detail)

Detail for `anthropic-best-practices.md`. Open when structuring a Skill with more than a short SKILL.md, or when deciding how to split reference material.

## Directory shape

A Skill that grows bundles files the agent loads only when needed:

```
pdf/
├── SKILL.md              # Main instructions (loaded when triggered)
├── FORMS.md              # Form-filling guide (loaded as needed)
├── reference.md          # API reference (loaded as needed)
├── examples.md           # Usage examples (loaded as needed)
└── scripts/
    ├── analyze_form.py   # Utility script (executed, not loaded)
    ├── fill_form.py      # Form filling script
    └── validate.py       # Validation script
```

## Pattern 1: High-level guide with references

````markdown
---
name: PDF Processing
description: Extracts text and tables from PDF files, fills forms, and merges documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
---

# PDF Processing

## Quick start

Extract text with pdfplumber:
```python
import pdfplumber
with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

## Advanced features

**Form filling**: See [FORMS.md](FORMS.md) for complete guide
**API reference**: See [REFERENCE.md](REFERENCE.md) for all methods
**Examples**: See [EXAMPLES.md](EXAMPLES.md) for common patterns
````

Agents load FORMS.md, REFERENCE.md, or EXAMPLES.md only when needed.

(Anthropic's example description above uses what+when; locally, descriptions are when-only — see the main document.)

## Pattern 2: Domain-specific organisation

For Skills with multiple domains, organise by domain so the agent loads only the relevant schema. When a user asks about sales metrics, the agent reads sales-related schemas, not finance or marketing data.

```
bigquery-skill/
├── SKILL.md (overview and navigation)
└── reference/
    ├── finance.md (revenue, billing metrics)
    ├── sales.md (opportunities, pipeline)
    ├── product.md (API usage, features)
    └── marketing.md (campaigns, attribution)
```

````markdown
# BigQuery Data Analysis

## Available datasets

**Finance**: Revenue, ARR, billing → See [reference/finance.md](reference/finance.md)
**Sales**: Opportunities, pipeline, accounts → See [reference/sales.md](reference/sales.md)
**Product**: API usage, features, adoption → See [reference/product.md](reference/product.md)
**Marketing**: Campaigns, attribution, email → See [reference/marketing.md](reference/marketing.md)

## Quick search

Find specific metrics using grep:

```bash
grep -i "revenue" reference/finance.md
grep -i "pipeline" reference/sales.md
grep -i "api usage" reference/product.md
```
````

## Pattern 3: Conditional details

Show basic content, link to advanced content:

```markdown
# DOCX Processing

## Creating documents

Use docx-js for new documents. See [DOCX-JS.md](DOCX-JS.md).

## Editing documents

For simple edits, modify the XML directly.

**For tracked changes**: See [REDLINING.md](REDLINING.md)
**For OOXML details**: See [OOXML.md](OOXML.md)
```

Agents read REDLINING.md or OOXML.md only when the user needs those features.

## One level deep, and table of contents

Keep references one level deep from SKILL.md. Agents may preview files referenced from other referenced files with commands like `head -100`, and get incomplete information.

Bad — too deep:

```markdown
# SKILL.md
See [advanced.md](advanced.md)...

# advanced.md
See [details.md](details.md)...

# details.md
Here's the actual information...
```

Good — one level deep:

```markdown
# SKILL.md

**Basic usage**: [instructions in SKILL.md]
**Advanced features**: See [advanced.md](advanced.md)
**API reference**: See [reference.md](reference.md)
**Examples**: See [examples.md](examples.md)
```

For reference files longer than 100 lines, put a table of contents at the top so a partial read still shows the full scope:

```markdown
# API Reference

## Contents
- Authentication and setup
- Core methods (create, read, update, delete)
- Advanced features (batch operations, webhooks)
- Error handling patterns
- Code examples

## Authentication and setup
...
```

## Runtime environment: how agents access Skills

Skills run in a code-execution environment with filesystem access, bash commands, and code execution. How agents access them:

1. Metadata pre-loaded: at startup, the name and description from all Skills' YAML frontmatter are loaded into the system prompt.
2. Files read on-demand: agents use file-reading tools to access SKILL.md and other files from the filesystem when needed.
3. Scripts executed efficiently: utility scripts can be executed via bash without loading their full contents into context. Only the script's output consumes tokens.
4. No context penalty for large files: reference files, data, or documentation don't consume context tokens until actually read.

Authoring consequences:

- File paths matter: agents navigate the skill directory like a filesystem. Use forward slashes (`reference/guide.md`), not backslashes.
- Name files descriptively: `form_validation_rules.md`, not `doc2.md`.
- Organise for discovery: structure directories by domain or feature. Good: `reference/finance.md`, `reference/sales.md`. Bad: `docs/file1.md`, `docs/file2.md`.
- Bundle comprehensive resources: complete API docs, extensive examples, large datasets carry no context penalty until accessed.
- Prefer scripts for deterministic operations: write `validate_form.py` rather than asking the agent to generate validation code.
- Make execution intent clear: "Run `analyze_form.py` to extract fields" (execute) vs "See `analyze_form.py` for the extraction algorithm" (read as reference).
- Test file-access patterns: verify the agent can navigate the directory structure by testing with real requests.

Example: in the BigQuery Skill above, a question about revenue leads the agent to read SKILL.md, see the reference to `reference/finance.md`, and read just that file. The sales and product files remain on the filesystem, consuming zero context tokens until needed. This filesystem model is what enables progressive disclosure.

Sources: Anthropic, [Skills overview — how Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work) and [The Skills architecture](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#the-skills-architecture).
