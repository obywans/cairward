# Adapter: Codex

Codex scans `.agents/skills` from the working directory up to the repository root, and `$HOME/.agents/skills` for the user. A skill is a folder with `SKILL.md`.

## Install (user level)
```bash
mkdir -p ~/.agents/skills && cp -R /path/to/cairward ~/.agents/skills/cairward
```

## Alternative: AGENTS.md pointer
Add to the `AGENTS.md` of a project:
```
For business or investment questions, follow /path/to/cairward/SKILL.md and read the files it names in core/.
```
Source of these paths: Codex skills documentation, checked 2026-12-16.
