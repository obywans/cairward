# Changelog

Each version builds on the one before. No version is removed.

## 0.1.17
- Added a GitHub Actions workflow that runs the static tests and checks that the bundle is up to date. The method (`core/`), the `SKILL.md` rules and `dist/` do not change beyond the version number.

## 0.1.16
- Corrected the README version status and made the static README test read the current version from `SKILL.md`. Version 0.1.15 changed the skill metadata and changelog but left the README and test at 0.1.14.

## 0.1.15
- Fix Pages generator line lengths. The method (`core/`), the `SKILL.md` rules and `dist/` do not change beyond the version number.

## 0.1.14
- README rewritten. It now says that Cairward is a skill and not a plugin, gives the real clone command, example prompts, a table of tools with what was tested, links to the paste files for chat apps and phones, and a short "If it does not work" list.
- `adapters/claude-code.md` has the real clone command. Before, it had the placeholder `<repository-url>`.
- No change to the method (`core/`), to the `SKILL.md` rules or to `dist/`.

## 0.1.13
- Gemini CLI test (0.74.0, 2026-12-17): the CLI found the skill, but in headless mode its file tool could not read the skill files, so the model ignored the rules and used thresholds of its own. `SKILL.md` now carries the hard rules itself ("Hard rules (apply even if you read no other file)").
- The Gemini adapter reports the CLI result, the two untested workarounds, the quota limits and that Antigravity was not tested.
- The ChatGPT adapter reports an approximation with the short instructions: four cases gave the right format and no invented thresholds. The app itself was not tested.

## 0.1.12
- Gemini test (the bundle as the first message, via the Gemini API, model gemini-flash-latest, 2026-12-16). Four fixes from it:
  - A qualification blocker needs a qualification required by law (confirmed) or a core activity that only one kind of professional can do. Lack of experience in a simple trade, such as selling coffee, is a risk only.
  - Rule 1c: recommendations and risks do not say how banks or markets usually act without a named source. They write the check instead.
  - The lender country is never deduced from the place of the business. The skill asks it.
  - The evidence counts are five whole numbers: each distinct labelled statement once, no item numbers, no remarks.
- The Gemini adapter reports the test, its faults and its limits.

## 0.1.11
- Codex test (codex-cli 0.177.3, 2026-12-16): the skill ran only when the prompt named it. The adapter now says so, and says that the AGENTS.md pointer was not tested.
- The Gemini and ChatGPT adapters state "Not tested".
- The evidence status has no PENDING line. The verdict class appears only in the VERDICT line, and items 1 to 10 use plain words. Both came from the Codex run.

## 0.1.10
- DO NOT INVEST YET is defined by an unmet condition, not by a bank blocker. A gap covered only by the requested loan is an unmet condition and not yet a bank blocker. This removes the clash between core/07 and core/05.
- The Warning line states the collateral as "stated by the user", "not stated" or "the user states no other assets". It also applies when no loan was requested. The first recommendation fixes the blocker that carries the verdict.
- Funding-gap states: added "none (own money covers the need)" and the rule that two states leave the gap uncovered.
- One wording for the bank sentence: "I would not lend on these data." Lender country is "not applicable" when no loan was requested.
- Labels: PENDING and UNKNOWN are defined and the interview record uses the same labels. A rule 12 case answers questions 1, 7 and 10 only.
- Statements about the world are labelled: the review frame and the financing types are classifications of this skill, and the blocker list is a definition. references/sources.md says that only the "Checked" table supports a statement. EU ENISA was read and added. The OFAC line says its effect outside the US was not checked.

## 0.1.9
- Source check. Each institution that core/05-banking.md names was read on its official page on 2026-12-16: ICO, CDTI, ENISA (Spain), CESGAR and the SGR, CIRBE, the Banco de España, EIB, EIF, the ECB statistics page, and the Zanzibar status from the Zanzibar Investment Guide 2023. The table is in references/sources.md. The old description "national lender for innovative firms" and the phrase "programmes through local banks" are gone because the pages do not say them.
- Not confirmed and written as such: CERSA (its site did not answer), the content of the EBA guidelines, the regional development agencies and other bodies of Tanzania and Zanzibar.
- Blocker list: each item is a blocker only when the user states it or a named source shows it. Missing data is "Not assessable". "No own capital" means the user states zero.
- The Warning line is added whenever the own share can be computed, without a judgment of size. "Collateral: not stated" when collateral is not mentioned.
- DISCARD and DO NOT INVEST YET have separate example lists. An evidence item is defined. The "loan of up to X" sentence belongs to BANKER MODE.
- Formulas in core/04 are labelled as definitions, not claims. A legal difference in rule 12 is a "believed" difference and not a threshold.

## 0.1.8
- Funding-gap state renamed to "funding gap: only the requested loan is named (not secured)", so it no longer clashes with "a requested loan is not a covered source". New state "funding gap: not computable (need UNKNOWN)". The loan-only state is a finding, not yet a blocker.
- Small own share: the bank answer carries one "Warning:" line (share as ESTIMATE, no collateral stated, the lender minimum decides) without a verdict and without a threshold.
- No experience and key-person dependence are one finding: the risk and the blocker, and the blocker carries the verdict.
- New section "Lender country", and the interview asks which country and lender the loan would come from.
- The stress test "loss of the largest customer" also covers the key person.
- A figure of the user stays USER-STATED and may carry "check: <source type>".
- Rule 1 states that it covers statements about the world. The structure of the method (five checks, three scenarios, the question limit) is design, not a claim.

## 0.1.7
- Removed the stress-test percentages and months (sales down 20 to 40, costs up 10 to 20, delay of 3 to 6). They came from memory. The size of each shock now comes from real data in a named source, supplier quotes or the past figures of the business, or from a test size that the user gives and the skill labels "test input, not a forecast".
- The worked example no longer says "at least 3 months of fixed costs", "weak" or "a lender will ask for more". It shows the share as ESTIMATE and the lender minimum as UNKNOWN.

## 0.1.6
- Removed the DSCR rule of thumb (1.2 to 1.3) from core/04-financial.md and from the example. It had no named source. The skill now writes "lender minimum DSCR: UNKNOWN" unless a named source gives it. Only the arithmetic stays: DSCR below 1.00 means the cash does not cover the debt service.
- Rule 12 bank sentence: "No loan was requested." comes first, and the funding gap reads "not assessed (rule 12)".
- Evidence counts do not include PENDING items.
- DISCARD for a capital gap is reachable only when the own statements of the user close every source. Otherwise DO NOT INVEST YET.

## 0.1.5
- Rule 12 has its own bank sentence and is on the blocker list: "I would not lend: the core activity is illegal or harmful."
- Without a loan request the view reads: "No loan was requested. On these data I would not lend."
- "Funding gap" has two states: "no source named" and "covered only by the requested loan". A requested loan is a request, not a covered source.
- New section "Small own share": state the share and the missing collateral side by side, say that the lender minimum decides, and make checking it the first recommendation. No invented threshold, and no "would not lend" without a stated blocker or a source.
- "No qualified person in place" stands on the business fact. The legal requirement is HYPOTHESIS if not confirmed.
- Evidence counts include UNKNOWN items and are counts of items written, not an audit.
- A rule 12 case writes "none: rule 12" under the questions for the next turn.

## 0.1.4
- Removed three invented rules of thumb from 0.1.2 and 0.1.3: the 20 percent own-capital flag, the "ten times the own capital" rule and the 12-month limit. They had no source. The skill now calculates ratios from the numbers of the user (ESTIMATE) and takes lender minimums only from a named source, otherwise UNKNOWN.
- New rule 1b: compare each price, cost, fee, permit and lender term with a named current source. Without browsing, list the real data needed and where to find it.
- The loan requested is not a source for the own-capital part. "Funding gap: no source named" is its own finding.
- Test between DISCARD and DO NOT INVEST YET: "Can the user change this fact with means that exist?" Rule 12 plans skip it.
- The verdict format has a "Questions for the next turn" slot. SKILL.md step 4 follows the one-turn case.
- Rule 12 notes a difference between a fact of the user (for example an age) and the law, marked HYPOTHESIS.
- Institution names in core/05 are pointers from memory, labelled HYPOTHESIS and "to check". Regional authorities are added to the types for unknown territories.
- The count of evidence labels also applies to a DISCARD verdict. Stress-test percentages use real sector ranges when a named source gives them.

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
