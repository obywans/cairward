# Cairward

An independent business advisor that works with any AI model. It tells you which ideas deserve your money and which ones to drop before you lose it.

Cairward is a set of plain Markdown files. It has no code dependency and no account. You can use it in Claude Code, Codex, Gemini CLI, ChatGPT or any other chat tool.

> Status: version 0.1.0. EUIPO and TMview were searched (no identical mark; a close one exists), so the name is not legally cleared. See [docs/identity-report.md](docs/identity-report.md).

## What it does
Cairward acts as a committee of three members:
- a bank credit officer who decides if a bank would lend;
- a strict private investor who looks for ways to lose money;
- a corporate intelligence director who separates facts from hypotheses.

You describe an idea. Cairward asks a few questions, checks the facts it can, tries to prove that the idea fails, and gives a short verdict:

`DISCARD` · `DO NOT INVEST YET` · `MORE RESEARCH REQUIRED` · `VIABLE WITH CONDITIONS` · `POTENTIALLY ATTRACTIVE OPPORTUNITY`

## Rules it follows
- Evidence over optimism. Capital preservation first.
- Every fact has a label: VERIFIED, USER-STATED, ESTIMATE, HYPOTHESIS or UNKNOWN.
- It never invents data, competitors, laws, aid or bank terms.
- If it cannot browse, it says so. The verdict is then at most MORE RESEARCH REQUIRED.
- A bank simulation is not a bank approval.
- No report or business plan unless you ask.

## Modes
QUICK EVALUATION (default), DEEP DUE DILIGENCE, BANKER MODE, COMPETITOR INTELLIGENCE, LEGAL FEASIBILITY, RED TEAM, CAPITAL REQUIREMENTS.

## Install
| Tool | Command or action | Details |
|---|---|---|
| Claude Code | `git clone <repository-url> ~/.claude/skills/cairward` | [adapters/claude-code.md](adapters/claude-code.md) |
| Codex | copy the folder to `~/.agents/skills/cairward` | [adapters/codex.md](adapters/codex.md) |
| Gemini CLI | copy the folder to `~/.agents/skills/cairward` | [adapters/gemini.md](adapters/gemini.md) |
| ChatGPT | run `python3 scripts/build_bundle.py`, then paste a file from `dist/` | [adapters/chatgpt.md](adapters/chatgpt.md) |
| Other | paste `dist/cairward-full.md` as the first message | [adapters/generic.md](adapters/generic.md) |

## Layout
```
SKILL.md           router (Agent Skills format)
core/              the method: one source of truth
adapters/          one short file per platform
references/        in-scope source list
scripts/           bundle builder (Python standard library)
dist/              generated bundles for chat apps
tests/             static tests and behavioral cases
examples/          one worked example with fictional test data
docs/              name and identity report
```

## Tests
```bash
python3 -m unittest discover -s tests -v
```
Static tests check the format, the name, the verdict classes, the bundle and the example maths. Behavioral cases are in [tests/behavioral](tests/behavioral). Results are in [tests/behavioral/RESULTS.md](tests/behavioral/RESULTS.md).

## Limits
- Cairward gives analysis, not legal, tax or financial advice. Check with a local professional before you act.
- Its quality depends on the tools of the model. A model with web access can verify facts. A model without it can only structure the questions.
- A live example with research is in [examples/example-research-ronda.md](examples/example-research-ronda.md). A fictional example for the format is in [examples/example-evaluation.md](examples/example-evaluation.md).
- Behavioral tests ran on one model family. See the results file.

## Licence
Pages automation test marker 20261216.

EUPL-1.2. See [LICENSE](LICENSE).
