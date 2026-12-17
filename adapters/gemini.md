# Adapter: Gemini CLI and Antigravity

Gemini CLI loads skills from `~/.gemini/skills/` or the alias `~/.agents/skills/` (user), and `.gemini/skills/` or `.agents/skills/` (workspace). Source: Gemini CLI skills documentation, checked 2026-12-16.
The Gemini CLI documentation states that, for unpaid-tier and Google One users, Gemini CLI was replaced by Antigravity CLI on 2026-06-18. I could not confirm from its documentation where Antigravity CLI reads skills, AGENTS.md or GEMINI.md. Check that before you install. If Antigravity CLI does not read these paths, paste `dist/cairward-full.md` as the first message.

## Test status
Tested on 2026-12-17 with Gemini CLI 0.74.0, key from the environment, model `gemini-flash-latest`, no browsing. Antigravity CLI was not installed on the test machine and needs a Google sign-in, so it was not tested.
- The CLI found the skill in `~/.agents/skills/cairward` without being named.
- In headless mode (`-p`) its file tool refused to read the skill files: "Path not in workspace". The model then answered without the rules: it used its own thresholds (equity share, collateral cover, interest rates), a different format and no evidence labels. Version 0.1.12 failed this way. Version 0.1.13 puts the hard rules in `SKILL.md` itself. This was not re-tested on the CLI: the free daily quota ended after the first runs.
- Not tested: `--include-directories <path to cairward>`, and a pointer in `GEMINI.md` with the text of `core/short.md`. Both should let the CLI read the rules. Try them and check that the answer starts with a VERDICT line.
- Earlier, through the Gemini API with `dist/cairward-full.md` pasted as the first message (model `gemini-flash-latest`, 2026-12-16), the format held. Faults seen there were fixed in 0.1.12. `gemini-pro-latest` returned an error 429: the free-tier quota for that model was 0.
- Free-tier limits: error 503 (high demand) and a daily quota error appeared in the CLI runs. The results depend on the quota of the day.

## Install (user level)
```bash
mkdir -p ~/.agents/skills && cp -R /path/to/cairward ~/.agents/skills/cairward
```
The same folder serves Codex and Gemini CLI because both read `~/.agents/skills/`.

## Alternative: GEMINI.md pointer
Add to `GEMINI.md`: `For business or investment questions, follow /path/to/cairward/SKILL.md.`
