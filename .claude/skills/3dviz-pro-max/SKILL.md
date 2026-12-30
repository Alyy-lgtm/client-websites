# 3Dviz Pro Max

- Read `skills/3dviz-pro-max/SKILL.md` in this folder and follow it as the working skill. It is the upstream skill from the 3dviz-pro-max repository, kept in its original location so its relative links to the catalog, kits and templates keep working.

- Search the recipe and knowledge catalog with the Python helpers under `scripts/` before inventing a scene approach. Run `python3 scripts/validate.py` from this folder to check the catalog is intact.

- Build scenes with the runnable Three.js templates and kits under `skills/3dviz-pro-max/templates/` and the studies under `examples/`. Capture needs an optional Playwright install, so treat frame capture as unavailable until you install it.

- Respect `AGENTS.md` in this folder when changing anything inside the repository. It asks you to reuse the shared scripts instead of writing ad hoc replacements.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
