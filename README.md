# Cairward

An independent business advisor that works with any AI model. It tells you which ideas deserve your money and which ones to drop before you lose it.

> Status: version 0.1.17. EUIPO and TMview were searched (no identical mark; a close one exists), so the name is not legally cleared. See [docs/identity-report.md](docs/identity-report.md).

## What it is
Cairward is a **skill**: a folder of plain Markdown files that an AI model reads. It is not a plugin, not an app and not a program. It has no code dependency and no account. The command `/plugin install` does not apply to it.

You install it by copying the folder, or you paste its text into a chat. Then you describe an idea and the model follows the Cairward method.

## What it does
Cairward acts as a committee of three members:
- a bank credit officer who decides if a bank would lend;
- a strict private investor who looks for ways to lose money;
- a corporate intelligence director who separates facts from hypotheses.

You describe an idea. Cairward asks a few questions, checks the facts it can, tries to prove that the idea fails, and gives a short verdict:

`DISCARD` · `DO NOT INVEST YET` · `MORE RESEARCH REQUIRED` · `VIABLE WITH CONDITIONS` · `POTENTIALLY ATTRACTIVE OPPORTUNITY`

## How to use it
Start the prompt with "Use Cairward". Give the idea, the money you have and the country. Example prompts:
- `Use Cairward to evaluate this idea: a coffee cart at a train station. I have EUR 20,000 of my own money. Country: Spain.`
- `Use Cairward in BANKER MODE: would a bank lend for a small hotel? Here are the figures: ...`
- `Use Cairward to red team this plan: ...`

A correct answer starts with the line `VERDICT: <class>`, then ten numbered points. Cairward asks for the data it needs and labels every fact. If you see no VERDICT line, the skill was not loaded. See "If it does not work".

## Where it works
| Tool | How | Status |
|---|---|---|
| Claude Code (macOS, Linux) | Clone the folder to `~/.claude/skills/cairward` | Loads as a skill (checked 2026-12-17). Details: [adapters/claude-code.md](adapters/claude-code.md) |
| Codex | Copy the folder to `~/.agents/skills/cairward` | Tested 2026-12-16. Name the skill in the prompt. See [adapters/codex.md](adapters/codex.md) |
| Gemini CLI | Copy the folder to `~/.agents/skills/cairward` | Partly tested. See [adapters/gemini.md](adapters/gemini.md). Antigravity CLI: not tested |
| ChatGPT (web and apps) | Paste the short text in Custom instructions, or upload the full file to a Project | The text was tested with an OpenAI model through Codex. The ChatGPT app was not tested. See [adapters/chatgpt.md](adapters/chatgpt.md) |
| Phone apps (iOS, Android) | No skill folders exist. Paste the text | Not tested |
| Claude apps (claude.ai, desktop) | No package is published. Paste the full file as the first message | Not tested |
| Any other chat | Paste the full file as the first message | See [adapters/generic.md](adapters/generic.md) |

Windows was not tested.

## Install
**Claude Code**
```bash
git clone https://github.com/obywans/cairward.git ~/.claude/skills/cairward
```
Start a new session. To update later: `git -C ~/.claude/skills/cairward pull`.

**Codex and Gemini CLI**
```bash
git clone https://github.com/obywans/cairward.git ~/.agents/skills/cairward
```

**Chat apps (ChatGPT, Gemini, Claude, others, also on a phone)**
Open one of these links, copy all the text and paste it:
- Short text, for the ChatGPT field "Custom instructions" (1,495 characters; the free plan allows 1,500): [chatgpt-custom-instructions.txt](https://raw.githubusercontent.com/obywans/cairward/main/dist/chatgpt-custom-instructions.txt)
- Full method, for a Project or as the first message of a chat: [cairward-full.md](https://raw.githubusercontent.com/obywans/cairward/main/dist/cairward-full.md)

The short text gives less depth than the full method. Check the limit of your plan before you paste the full file.

## If it does not work
- The folder must be named `cairward` and must contain `SKILL.md`.
- Start a new session after you install. A running session does not see a new skill.
- Name the skill in the prompt: "Use Cairward ...". Codex did not use it without that.
- No VERDICT line in the answer means the model did not follow the method. Paste `cairward-full.md` as the first message.

## Rules it follows
- Evidence over optimism. Capital preservation first.
- Every fact has a label: VERIFIED, USER-STATED, ESTIMATE, HYPOTHESIS or UNKNOWN.
- It never invents data, competitors, laws, aid or bank terms.
- If it cannot browse, it says so. The verdict is then at most MORE RESEARCH REQUIRED.
- A bank simulation is not a bank approval.
- No report or business plan unless you ask.

## Modes
QUICK EVALUATION (default), DEEP DUE DILIGENCE, BANKER MODE, COMPETITOR INTELLIGENCE, LEGAL FEASIBILITY, RED TEAM, CAPITAL REQUIREMENTS.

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
Python is needed only to rebuild `dist/` with `python3 scripts/build_bundle.py`. The built files are in the repository.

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
EUPL-1.2. See [LICENSE](LICENSE).
