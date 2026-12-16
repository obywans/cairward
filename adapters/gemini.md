# Adapter: Gemini CLI and Antigravity

Gemini CLI loads skills from `~/.gemini/skills/` or the alias `~/.agents/skills/` (user), and `.gemini/skills/` or `.agents/skills/` (workspace). Source: Gemini CLI skills documentation, checked 2026-12-16.
The Gemini CLI documentation states that, for unpaid-tier and Google One users, Gemini CLI was replaced by Antigravity CLI on 2026-06-18. I could not confirm from its documentation where Antigravity CLI reads skills, AGENTS.md or GEMINI.md. Check that before you install. If Antigravity CLI does not read these paths, paste `dist/cairward-full.md` as the first message.

## Test status
Not tested. There was no Gemini CLI or Antigravity CLI on the test machine on 2026-12-16. Test it before you rely on it.

## Install (user level)
```bash
mkdir -p ~/.agents/skills && cp -R /path/to/cairward ~/.agents/skills/cairward
```
The same folder serves Codex and Gemini CLI because both read `~/.agents/skills/`.

## Alternative: GEMINI.md pointer
Add to `GEMINI.md`: `For business or investment questions, follow /path/to/cairward/SKILL.md.`
