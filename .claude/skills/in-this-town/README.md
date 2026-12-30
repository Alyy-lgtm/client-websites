# "In This Town" skill, version 2

Version 1 had a broken installer. Delete it and use this one.

## You need
- A Mac or Windows computer. It does not work on a phone or in the claude.ai chat, because it has to run Blender.
- Claude Code: the Code tab in the Claude desktop app, or the terminal version
- Blender 4.2 or newer, free: https://www.blender.org/download/
- Python 3.8 or newer: https://www.python.org/downloads/ (many Macs already have it)
- About 4 GB of free space

## Install
1. Unzip `in-this-town.zip`.
2. Put the `in-this-town` folder in your skills folder:
   - Mac: press Cmd+Shift+G in Finder and paste `~/.claude/skills`
   - Windows: paste `%USERPROFILE%\.claude\skills` in the Explorer address bar
   - If the `skills` folder doesn't exist, create it.
3. Check that this file exists: `skills/in-this-town/SKILL.md`. If you see `in-this-town/in-this-town`, move the inner folder up.
4. Restart Claude Code.

## First run
Tell Claude:

> Use the in-this-town skill. Run the setup, then make the test episode.

It downloads about 700 MB once, then makes a 9-second test video. When that works, give it your own idea:

> Make an In This Town video: in this town, your shadow does your homework.

## Stuck?
Copy the exact error and paste it to Claude.
