# Changelog

Each version builds on the one before. No version is removed.

## 0.1.3
- Illegal or harmful plans: new rule 12. A plan that is clearly illegal on its face gets DISCARD without browsing, with the law marked HYPOTHESIS.
- Bank answer: the blocker sentence wins when both fit. Without a loan request the view is conditional. A future hire who is not in place counts as "no qualified person in place".
- "Reasonable time" is about 12 months. A funding gap above ten times the own capital with no named source means DISCARD of the plan as stated. Own capital needs proof before it counts as VERIFIED. Both numbers are Cairward heuristics.
- Countries with no listed institutions: write UNKNOWN and list the types to look for, not invented names.
- One-turn sessions list PENDING items under "Questions for the next turn". A missing price or frequency is an open item. A two-part question counts as one.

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
