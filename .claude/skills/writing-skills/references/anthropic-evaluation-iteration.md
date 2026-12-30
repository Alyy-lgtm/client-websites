# Evaluation and iteration — Anthropic best practices (detail)

Detail for `anthropic-best-practices.md`. Open when creating or improving a Skill and needing the evaluation-first process, the Agent A / Agent B loop, or an evaluation format.

## Evaluation structure

```json
{
  "skills": ["pdf-processing"],
  "query": "Extract all text from this PDF file and save it to output.txt",
  "files": ["test-files/document.pdf"],
  "expected_behavior": [
    "Successfully reads the PDF file using an appropriate PDF processing library or command-line tool",
    "Extracts text content from all pages in the document without missing any pages",
    "Saves the extracted text to a file named output.txt in a clear, readable format"
  ]
}
```

Anthropic's source states it does not currently provide a built-in way to run these evaluations; users create their own evaluation system. That statement is from the source and was not independently verified here. Evaluations are the source of truth for measuring Skill effectiveness.

## Develop Skills iteratively with the agent

Work with one instance ("Agent A") to create a Skill that other instances ("Agent B") will use. Agent A helps design and refine instructions; Agent B tests them in real tasks. This works because the underlying models understand both how to write effective agent instructions and what information agents need.

### Creating a new Skill

1. **Complete a task without a Skill**: work through a problem with Agent A using normal prompting. As you work, you naturally provide context, explain preferences, and share procedural knowledge. Notice what information you repeatedly provide.
2. **Identify the reusable pattern**: after completing the task, identify what context you provided that would be useful for similar future tasks. Example: after a BigQuery analysis, you might have provided table names, field definitions, filtering rules (like "always exclude test accounts"), and common query patterns.
3. **Ask Agent A to create a Skill**: "Create a Skill that captures this BigQuery analysis pattern we just used. Include the table schemas, naming conventions, and the rule about filtering test accounts." Modern agents understand the Skill format and structure natively. You don't need a special system prompt or a "writing skills" skill to get help creating Skills; simply ask the agent to create one and it will generate properly structured SKILL.md content with frontmatter and body.
4. **Review for conciseness**: check that Agent A hasn't added unnecessary explanations. Ask: "Remove the explanation about what win rate means — the agent already knows that."
5. **Improve information architecture**: ask Agent A to organise the content more effectively. For example: "Organize this so the table schema is in a separate reference file. We might add more tables later."
6. **Test on similar tasks**: use the Skill with Agent B (a fresh instance with the Skill loaded) on related use cases. Observe whether Agent B finds the right information, applies rules correctly, and handles the task successfully.
7. **Iterate based on observation**: if Agent B struggles or misses something, return to Agent A with specifics: "When the agent used this Skill, it forgot to filter by date for Q4. Should we add a section about date filtering patterns?"

### Iterating on existing Skills

Alternate between Agent A (the expert who helps refine the Skill) and Agent B (the agent using the Skill to perform real work):

1. **Use the Skill in real workflows**: give Agent B (with the Skill loaded) actual tasks, not test scenarios.
2. **Observe Agent B's behavior**: note where it struggles, succeeds, or makes unexpected choices. Example: "When I asked Agent B for a regional sales report, it wrote the query but forgot to filter out test accounts, even though the Skill mentions this rule."
3. **Return to Agent A for improvements**: share the current SKILL.md and describe what you observed. Ask: "I noticed Agent B forgot to filter test accounts when I asked for a regional report. The Skill mentions filtering, but maybe it's not prominent enough?"
4. **Review Agent A's suggestions**: Agent A might suggest reorganising to make rules more prominent, using stronger language like "MUST filter" instead of "always filter", or restructuring the workflow section.
5. **Apply and test changes**: update the Skill with Agent A's refinements, then test again with Agent B on similar requests.
6. **Repeat based on usage**: continue this observe-refine-test cycle as you encounter new scenarios. Each iteration improves the Skill based on real agent behavior, not assumptions.
