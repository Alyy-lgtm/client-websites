# HyperFrames

- Use the HyperFrames CLI through `npx hyperframes`. Version 0.10.6 is verified working on this machine and the package is already in the local npx cache, so no install step or repository clone is needed.

- Check the CLI before a render with `npx hyperframes --version` and `npx hyperframes --help`. State lives under `~/.hyperframes` and the download cache under `~/.cache/hyperframes`.

- Set `TMPDIR` to `~/workspace/.hf-tmp` for renders. The default `/tmp` here is a small tmpfs and fills up during a render, which killed earlier attempts before this setting was adopted.

- Write compositions as HTML, render to MP4 with the CLI, and inspect still frames from the output before calling a render finished. A completed render command alone is not proof the picture is right.

- Prefer tracked background `muse.exec` calls for long renders. Detached renders have been lost to runtime restarts on this machine, while tracked background renders completed reliably.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [HyperFrames on GitHub](https://github.com/heygen-com/hyperframes/) for the source, documentation and examples. The repository is Apache-2.0 and maintained by HeyGen, and the CLI from npm is the same project.
