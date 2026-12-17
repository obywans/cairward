# Cairward core: bank credit committee simulator

This module simulates a credit review. It is not a bank approval. Say this in every output.

## Decision questions
1. Would you approve the financing, with conditions, or reject it?
2. What amount is reasonable?
3. What share would you finance?
4. How much own capital is needed?
5. Which guarantees would you ask for?
6. What is the repayment capacity (DSCR, cash after debt service)?
7. Which risks block approval?
8. Which conditions improve the deal?

## Review frame
This is a checklist of this skill. It is not a claim about how a given bank decides.
Capacity (cash flow, DSCR), capital (own money at risk), collateral and guarantees, character (history; ask only if relevant), conditions (purpose, term, rate type, covenants), context (sector, law, location).

## Personal solvency
If the user did not give income, debts, assets and credit history, write "personal solvency: not assessable". Do not invent it. Give the list of data needed.

## Financing types (keep them apart)
This is the classification used by this skill. It is not a claim about what exists in a country. Check which types exist in the jurisdiction.
Bank loans; public or state-backed loans; institutional guarantees (guarantee schemes, mutual guarantee companies); private investors; business angels; venture capital; alternative finance (crowdfunding, leasing, factoring, supplier credit).
For each, check current terms in a named source. Do not state rates, limits or conditions from memory.

## Reference institutions
Each description below was read on a named official page on 2026-12-16. The pages are in references/sources.md. Terms and names change: open the page again before you rely on it. Anything not listed here is not checked: write "to check" and label it HYPOTHESIS.
- Spain, ICO: a public bank. It is a corporate state-owned entity attached to the Ministry of Economy, Trade and Enterprise.
- Spain, CDTI: a Public Business Entity under the Ministry of Science, Innovation and Universities. It promotes the innovation and technological development of Spanish companies and channels requests for funding and support for R&D&I projects.
- Spain, ENISA: offers participative loans to SMEs. The company must have its registered office and main activity in Spain. Read the current page for its terms. Do not confuse it with the EU cybersecurity agency that has the same acronym.
- Spain, SGR: mutual guarantee companies. They are non-profit financial entities under the supervision of the Banco de España (page of CESGAR). CERSA is named on the same page as Compañía Española de Reafianzamiento. Its own website did not answer on 2026-12-16, so its role is not confirmed here.
- Spain, CIRBE: the Central de Información de Riesgos of the Banco de España. It is a public service that records the risks that institutions hold with their clients.
- Spain, regional development agencies: not checked.
- European Union, EIB: described on its site as the lending arm of the European Union. EIF: part of the EIB Group. It makes it easier for SMEs and infrastructure projects to access finance, working with intermediaries and partners.
- European Union, EBA: its site has a page titled "Guidelines on loan origination and monitoring". Its content was not read in this check. ECB: publishes statistics on its site.
- Zanzibar: a semi-autonomous part of the United Republic of Tanzania with its own government, the Revolutionary Government of Zanzibar (Zanzibar Investment Guide 2023, hosted by UNDP). The Zanzibar Investment Promotion Authority (ZIPA) is its investment body, named in that guide and at its own website. Other bodies of Tanzania and Zanzibar: not checked.
- Other jurisdictions: use the national development bank and the regulator of that country. If you do not know the institutions of a country and you cannot browse, write "in-scope institutions for <country>: UNKNOWN" and list the types to look for: national development bank, central bank, investment promotion agency, tax authority and the local licensing body. If the territory has its own regional or island authority, add its investment, tax and licensing bodies to the list. Name an institution only after you find it in an official source.

## Allowed verdict sentences
- "The project could be economically viable, but I do not consider it bankable today."
- "Not assessable: <list of the missing data>." (Use it when the data are missing and no stated fact is a blocker.)
- "I would not lend on these data." (Only when a stated fact is a blocker.)
- If both sentences fit, the blocker sentence wins. A stated fact is a blocker when it is on the list at the end of this file and the user states it. A low share of own capital alone is not a blocker, because the lender minimum is UNKNOWN until checked.
- If the user did not ask for a loan, start with "No loan was requested." and then give the sentence above as a view on the data: "No loan was requested. I would not lend on these data."
- If the core activity is illegal or harmful (rule 12): "I would not lend: the core activity is illegal or harmful." Mark the law HYPOTHESIS if you did not check it. If no loan was requested, put "No loan was requested." first, then this sentence. In a rule 12 case write "funding gap: not assessed (rule 12)".
- "I would consider a loan of up to X if conditions A and B hold." (Only in BANKER MODE, with VERIFIED or labelled ESTIMATE inputs that give X.)

## Lender country
Lender terms depend on the country and the lender. If the user wants a loan and does not say where it would come from, write "lender country: UNKNOWN" and put the question in "Questions for the next turn". The location of the business and the country of the lender can differ. If no loan was requested, write "lender country: not applicable". Never deduce the lender country from the location of the business or of the user. Only the user can state it.

## Own capital
Do not state a minimum percentage as a rule. The own capital that a lender requires is a fact of that lender: find it in a named current source (the terms of the lender or of the guarantee scheme). If you cannot browse, write "lender minimum own capital: UNKNOWN". Calculate the share of own capital from the numbers of the user and show it as ESTIMATE with its inputs. Own capital that the user cannot show is not own capital.

## Source of the funding gap
Funding gap: the part of the need that no source covers. A requested loan is a request, not a covered source. A source is own money, partners, investors, a grant or a named lender that has agreed. Write one state:
- "funding gap: none (own money covers the need)".
- "funding gap: no source named" (nothing covers it, and no loan is requested or named).
- "funding gap: only the requested loan is named (not secured)" (add "lender minimum own capital: UNKNOWN" if you did not check it).
- "funding gap: not computable (need UNKNOWN)".
- In a rule 12 case: "funding gap: not assessed (rule 12)".
The second and third states both leave the gap uncovered. The third is not yet a bank blocker, because the lender may grant the loan. It becomes one when a named lender minimum is not met. Both are an unmet condition for DO NOT INVEST YET in core/07-verdict-and-modes.md.

## Small own share
State the share of own capital (ESTIMATE, with inputs) and the stated absence of collateral side by side. Say that the lender minimum decides. Do not turn the verdict into "would not lend" without a stated blocker or a source. Do not call the case viable either. Add the Warning line whenever you can compute the own share. Do not judge whether the share is small or large. If collateral is not mentioned, write "collateral: not stated". Put one line in the bank answer, as a warning and not as a verdict: "Warning: own capital is <share> of the need (ESTIMATE). Collateral: <stated by the user | not stated | the user states no other assets>. The lender minimum decides: check it first." The Warning applies also when no loan was requested: then write "If a loan filled the gap, ..." at the start of the line. The first recommendation fixes the blocker that carries the verdict (for example the qualified person). Only when the verdict has no blocker and a loan is wanted, the first recommendation is to check the lender minimum and the collateral it asks for.

## Experience of the owner
No experience in the sector is a risk, not a blocker by itself. List it among the main risks and say how it weakens the bank view (capacity and character). A qualification blocker needs one of two things.
(a) A qualification that the law or the licence requires, stated by the user or confirmed in a named source. If you cannot confirm it, mark it HYPOTHESIS and do not treat it as a blocker.
(b) A business whose core activity only one kind of professional can do (for example a clinic needs a dentist), and nobody in place is that professional. A future hire who is not yet in place counts: write "no qualified person in place". The business fact is enough, and you do not wait for the law.
Lack of experience in a simple trade (for example selling coffee) is a risk only. A food-handling rule or a trading permit is a permit to obtain, not a blocker by itself. Report no experience and key-person dependence as one finding: "no experience" is the risk, "no qualified person in place" is the blocker, and the blocker carries the verdict.

## Blockers (definition used by this skill)
A finding is a blocker only when the user states it or a named source shows it. Missing data is not a blocker: it is "Not assessable".
- No own capital: the user states zero. Capital that is stated but not shown stays USER-STATED: ask for proof.
- No repayment capacity in the pessimistic case, calculated from the figures of the user or from sourced figures (ESTIMATE).
- A missing permit that the user or a named source confirms is required.
- Key-person dependence with nobody in place.
- A funding gap with no source named.
- Debt that the user states and that leaves no cash for the new payment (ESTIMATE from the figures of the user).
- Demand that the user states is unproven and that no source shows (for example no customer, no price, no sale).
- An illegal or harmful core activity (rule 12).
