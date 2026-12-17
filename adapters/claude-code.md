# Adapter: Claude Code

Claude Code reads skills from `~/.claude/skills/<name>/SKILL.md` (user) or `.claude/skills/<name>/SKILL.md` (project). The folder name must equal the `name` field.

## Install (user level)
```bash
git clone https://github.com/obywans/cairward.git ~/.claude/skills/cairward
```
Or copy the folder:
```bash
mkdir -p ~/.claude/skills && cp -R /path/to/cairward ~/.claude/skills/cairward
```

## Use
Start a new session and ask: "Use Cairward to evaluate this idea: ...". Browsing tools of Claude Code give the research capability. Without them, Cairward must say so.
