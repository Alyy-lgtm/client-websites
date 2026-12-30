# Skills with executable code — Anthropic best practices (detail)

Detail for `anthropic-best-practices.md`. Open only when the Skill includes executable scripts. Markdown-only Skills skip this file. For how agents access Skills and scripts at runtime, see `anthropic-progressive-disclosure.md`.

## Solve, don't punt

When writing scripts for Skills, handle error conditions rather than punting to the agent.

Good — handle errors explicitly:

```python
def process_file(path):
    """Process a file, creating it if it doesn't exist."""
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError:
        # Create file with default content instead of failing
        print(f"File {path} not found, creating default")
        with open(path, 'w') as f:
            f.write('')
        return ''
    except PermissionError:
        # Provide alternative instead of failing
        print(f"Cannot access {path}, using default")
        return ''
```

Bad — punt to the agent:

```python
def process_file(path):
    # Just fail and let the agent figure it out
    return open(path).read()
```

## Justify constants

Configuration parameters should be justified and documented to avoid "voodoo constants" (Ousterhout's law). If you don't know the right value, how will the agent determine it?

Good — self-documenting:

```python
# HTTP requests typically complete within 30 seconds
# Longer timeout accounts for slow connections
REQUEST_TIMEOUT = 30

# Three retries balances reliability vs speed
# Most intermittent failures resolve by the second retry
MAX_RETRIES = 3
```

Bad — magic numbers:

```python
TIMEOUT = 47  # Why 47?
RETRIES = 5   # Why 5?
```

## Provide utility scripts

Even if the agent could write a script, pre-made scripts are more reliable than generated code, save tokens (no need to include code in context), save time (no code generation required), and ensure consistency across uses.

Make clear in the instructions whether the agent should execute the script (most common: "Run `analyze_form.py` to extract fields") or read it as reference (for complex logic: "See `analyze_form.py` for the field extraction algorithm"). For most utility scripts, execution is preferred because it is more reliable and efficient.

Example:

````markdown
## Utility scripts

**analyze_form.py**: Extract all form fields from PDF

```bash
python scripts/analyze_form.py input.pdf > fields.json
```

Output format:
```json
{
  "field_name": {"type": "text", "x": 100, "y": 200},
  "signature": {"type": "sig", "x": 150, "y": 500}
}
```

**validate_boxes.py**: Check for overlapping bounding boxes

```bash
python scripts/validate_boxes.py fields.json
# Returns: "OK" or lists conflicts
```

**fill_form.py**: Apply field values to PDF

```bash
python scripts/fill_form.py input.pdf fields.json output.pdf
```
````

## Use visual analysis

When inputs can be rendered as images, have the agent analyse them; vision helps understand layouts and structures:

````markdown
## Form layout analysis

1. Convert PDF to images:
   ```bash
   python scripts/pdf_to_images.py form.pdf
   ```

2. Analyze each page image to identify form fields
3. The agent can see field locations and types visually
````

## Create verifiable intermediate outputs

For complex, open-ended tasks, use the plan-validate-execute pattern: the agent first creates a plan in a structured format, then validates that plan with a script before executing it.

Example: updating 50 form fields in a PDF from a spreadsheet. Without validation it might reference non-existent fields, create conflicting values, miss required fields, or apply updates incorrectly. Solution: use the PDF form-filling workflow, but add an intermediate `changes.json` file validated before applying changes. The workflow becomes: analyze → create plan file → validate plan → execute → verify.

Why it works: catches errors early, machine-verifiable, reversible planning (the agent iterates on the plan without touching originals), clear debugging (error messages point to specific problems). Use it for batch operations, destructive changes, complex validation rules, and high-stakes operations.

Make validation scripts verbose with specific error messages, for example: "Field 'signature_date' not found. Available fields: customer_name, order_total, signature_date_signed".

## Package dependencies

Skills run in the code-execution environment with platform-specific limitations, as stated in the source:

- **claude.ai**: can install packages from npm and PyPI and pull from GitHub repositories.
- **Anthropic API**: has no network access and no runtime package installation.

Verify this against the current [code execution tool documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) before relying on it. List required packages in SKILL.md and verify they are available there.

## MCP tool references

If the Skill uses MCP (Model Context Protocol) tools, always use fully qualified tool names to avoid "tool not found" errors. Format: `ServerName:tool_name`.

```markdown
Use the BigQuery:bigquery_schema tool to retrieve table schemas.
Use the GitHub:create_issue tool to create issues.
```

`BigQuery` and `GitHub` are MCP server names; `bigquery_schema` and `create_issue` are the tool names within those servers. Without the server prefix, agents may fail to locate the tool, especially when multiple MCP servers are available.

## Avoid assuming tools are installed

Don't assume packages are available.

Bad — assumes installation: "Use the pdf library to process the file."

Good — explicit about dependencies:

````markdown
Install required package: `pip install pypdf`

Then use it:
```python
from pypdf import PdfReader
reader = PdfReader("file.pdf")
```
````
