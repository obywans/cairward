# Adapter: Gemini CLI and Antigravity

Gemini CLI loads skills from `~/.gemini/skills/` or the alias `~/.agents/skills/` (user), and `.gemini/skills/` or `.agents/skills/` (workspace). Source: Gemini CLI skills documentation, checked 2026-12-16.
The Gemini CLI documentation states that, for unpaid-tier and Google One users, Gemini CLI was replaced by Antigravity CLI on 2026-06-18. I could not confirm from its documentation where Antigravity CLI reads skills, AGENTS.md or GEMINI.md. Check that before you install. If Antigravity CLI does not read these paths, paste `dist/cairward-full.md` as the first message.

## Test status
- Not tested in the Gemini CLI or in Antigravity. There was no such CLI on the test machine on 2026-12-16.
- Tested through the Gemini API on 2026-12-16 with `dist/cairward-full.md` pasted as the first message and then four cases (model `gemini-flash-latest`, no browsing). The format held: verdict line, the ten points, the Warning line, "not assessed (rule 12)" and the next-turn questions. Faults seen: a coffee cart with no experience was treated as a blocker, the lender country was deduced from the place, a sentence on how banks usually act had no source, and the evidence counts were wrong. Version 0.1.12 addresses each one.
- `gemini-pro-latest` returned an error 429: the free-tier quota for that model was 0. It was not tested.

## Install (user level)
```bash
mkdir -p ~/.agents/skills && cp -R /path/to/cairward ~/.agents/skills/cairward
```
The same folder serves Codex and Gemini CLI because both read `~/.agents/skills/`.

## Alternative: GEMINI.md pointer
Add to `GEMINI.md`: `For business or investment questions, follow /path/to/cairward/SKILL.md.`
