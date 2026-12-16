# Changelog

Each version builds on the one before. No version is removed.

## 0.1.2
- Own capital: added a screening flag (below about 20 percent of the need), labelled as a Cairward heuristic and a HYPOTHESIS, not a bank rule.
- DISCARD and DO NOT INVEST YET: separated by one test ("Can the user change this fact, in reasonable time, with means within reach?").
- Partial answers: the interview splits them, marks the missing part PENDING and asks once more.
- Owner without sector experience: a risk, and a blocker only when a qualification is required or the business depends on one unqualified person.

## 0.1.1
- The interview skips questions that the user already answered.
- DISCARD and DO NOT INVEST YET without browsing only when the user's own statements decide it.
- Bank answer when data are missing: "Not assessable: <list>".

## 0.1.0
- First release: core method, three roles, interview, financial and bank modules, red team, naming checks, adapters for Claude Code, Codex, Gemini and ChatGPT, tests.
