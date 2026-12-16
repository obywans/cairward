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

## Test result (codex-cli 0.177.3, 2026-12-16)
- The skill was installed in `~/.agents/skills/cairward` and in `~/.codex/skills/cairward`.
- Without a mention, Codex did not use it. It answered from its own reasoning and wrote figures with no source (a DSCR and a loan term).
- With the sentence "Use the cairward skill." at the start of the prompt, Codex used it. It stated "Using cairward v0.1.10" and gave the ten-point verdict.
- So name the skill in the prompt. The AGENTS.md pointer below was not tested. The reason for the missing automatic use was not investigated.
