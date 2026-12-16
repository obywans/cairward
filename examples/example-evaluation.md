# Example evaluation: Quick Evaluation with a bank simulation

**FICTIONAL TEST DATA.** The town, the business and every number below are invented to show the format. They are not real research. Nothing here is VERIFIED. Cairward would not accept these data as facts.

**Input from the user (all USER-STATED):** a pet hotel with 30 kennels in "Valdeluna" (a fictional town in Spain). Start-up investment EUR 120,000. Own capital EUR 20,000. Loan request EUR 100,000 for 7 years at 7 percent per year.

**Capability check:** no web access in this example. External facts are UNKNOWN.

---

**VERDICT: DO NOT INVEST YET**

1. **Is the idea viable?** UNKNOWN. The model works only in the base case (see the table).
2. **Is there a real opportunity?** UNKNOWN. Demand is USER-STATED. No source was checked.
3. **How is the competition?** UNKNOWN. Competitors were not searched. Ask why other owners did not build kennels in this town.
4. **Initial investment?** EUR 120,000 (USER-STATED). Working capital is not included. Compute the fixed costs to cover until the first revenue from the real opening date and the cost list (ESTIMATE, to compute).
5. **Own capital?** EUR 20,000 is 16.7 percent of the investment (ESTIMATE). The lender minimum own capital is UNKNOWN here: ask the lender.
6. **How much could be financed?** Not assessable. Personal solvency, debts and guarantees are not given.
7. **Would a bank lend on these data?** No. In the pessimistic case the cash available for debt service does not cover the loan payment (DSCR 0.75). This is a simulation, not a bank approval.
8. **Five main risks:** (1) pessimistic DSCR below 1; (2) demand not proven; (3) licence and local rules not checked; (4) seasonality; (5) own capital share, with the lender minimum UNKNOWN.
9. **What could cause failure?** Low occupancy in the first two seasons, a delay in the permit, and a cost over-run in the building.
10. **Recommendation:** do not sign the loan. Do four things first: get the permit position from the town hall; get two written quotes for the building; collect 10 written pre-booking commitments; show 6 months of fixed costs in a reserve. Then ask again.

**Uncertainties that could change the decision:** permit and local rules; real occupancy and price; building cost; personal solvency.

**Evidence status:** VERIFIED 0. All inputs are USER-STATED test data. The loan payment and the DSCR values are ESTIMATE. Everything about the market is UNKNOWN. (A live run with real sources is in [example-research-ronda.md](example-research-ronda.md).)

## Calculation (ESTIMATE, from the USER-STATED loan terms)
Annual loan payment = 100,000 x 0.07 / (1 - 1.07^-7) = **18,555** per year.

| Scenario | Cash available for debt service (test input) | DSCR |
|---|---|---|
| Pessimistic | 14,000 | 0.75 |
| Base | 26,000 | 1.40 |
| Optimistic | 38,000 | 2.05 |

A DSCR below 1.00 means the business cannot pay the loan from its own cash. The minimum DSCR that a lender asks for is UNKNOWN here. Ask the lender for its own threshold. The pessimistic case decides the verdict.
