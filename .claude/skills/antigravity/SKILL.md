# Antigravity

## Check the quota before every run

- Run `~/workspace/tools/antigravity-cli/agy usage` first and read the weekly Starter quota remaining before any review or implementation run.

- Treat a single high effort full site review as able to consume the whole weekly quota, because one such review on 2026-12-14 took it from full to 0 percent.

- Run nothing while the remaining quota is 0 percent, and wait for the reset date the usage output names.

- Never offer a paid upgrade to restore quota, because the user works under a zero cost rule.

- Prefer small scoped runs over whole site reviews when the question is narrow, because each run spends from the same weekly budget.

## Install from the tarball only

- Skip the Google APT repository and the dl.antigravity.google download route, because the repository returns 404 and the download host returns empty replies.

- Download the official Linux x64 tarball, version 2.40.0 as verified on 2026-12-14, from https://storage.googleapis.com/antigravity-public/antigravity-hub/2.40.0-5902526466359296/linux-x64/Antigravity.tar.gz and extract it under ~/workspace/tools/antigravity/ so it survives VM restarts.

- Find the agy binary in the directory the installer was given, because it does not land in ~/.local/bin as the installer claims.

- Launch the IDE under Xvfb with --no-sandbox, because the headless VM has no X server.

- Install into the home directory and never through apt, because apt installs are wiped by VM restarts.

## Sign in through the browser flow

- Start `agy login --no-browser` in a background session and open the URL it prints in the browser for the user to sign in with the Google account they name.

- Paste the authorization code into the waiting session stdin with process.write when the browser returns it, and never show the code in a visible reply.

- Start a fresh login when the code exchange times out with "context deadline exceeded", because each code is single use and a timed out code cannot be reused.

- Check the network to Google first on a retry, so the same timeout does not burn a second code.

- Verify the sign in with `agy login --status` and one small test prompt before any real work.

## Run reviews read only on a staging copy

- Run reviews with `agy --print` in plan mode against a staging or publish copy of the site, never against the source, and save the report to a file.

- Tell the agent the locked items first, so it does not report locked fonts, colours, prices or layouts as problems.

- Expect headless mode to fail with zero output when a tool needs the command permission, because headless mode cannot prompt for it and auto denies the request.

- Re-run with --dangerously-skip-permissions only for the approved scope, because that flag auto approves every tool.

- Know that --mode auto is unavailable on this VM, because AppArmor blocks unprivileged user namespaces and agy falls back to the default mode.

- Verify every finding in the code and in a screenshot yourself before reporting it, because the review can raise a false alarm, as it did for a desktop hero overlap that measurement had already fixed.

- Keep the report as the review only, and run no edits and no publish step until the user approves from stills.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Implement by hand from a written edit map when the quota is gone, because the hand route shipped the same fixes with the same stills approval gate.

- Ask the user to choose between hand implementation now and waiting for the quota reset, and never choose for them.
