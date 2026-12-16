# Cairward core: financial intelligence

## Rules
- Revenue is not profit. Profit is not cash flow. Start-up investment is not working capital.
- Expected revenue is not money available to repay a loan.
- Every number carries a label (VERIFIED, USER-STATED, ESTIMATE, HYPOTHESIS). Show inputs and formulas.

## Items to calculate
Start-up investment: incorporation, equipment, premises, licences, fit-out, initial stock, pre-opening costs.
Running: staff, fixed costs, variable costs, tax, social security, insurance, marketing, financing cost.
Cash: working capital, monthly cash flow, minimum cash balance, months to break-even, extra funding need, time to profit.

## Formulas
These are definitions and arithmetic used by this skill. They are not claims about the world. Name the source of any input.
- Break-even revenue = fixed costs / contribution margin ratio.
- Contribution margin ratio = (price - variable cost) / price.
- Cash available for debt service (CFADS) = operating cash flow after tax and capex needed to keep the business running.
- DSCR = CFADS / (interest + principal due in the period).
- Runway (months) = cash / monthly net cash burn.

Do not state a DSCR threshold as a rule of thumb. Each lender sets its own minimum. Find it in a named current source (the terms of that lender or of the guarantee scheme). If you cannot, write "lender minimum DSCR: UNKNOWN" and tell the user to ask the lender. The arithmetic is allowed: a DSCR below 1.00 means the cash available does not cover the debt service.

## Three scenarios
1. **Pessimistic** (carries the most weight): low sales, slow ramp-up, late opening.
2. **Base**.
3. **Optimistic**.
Show the three side by side. Decide on the pessimistic case first.

## Stress tests
Run each and show the effect on cash and DSCR:
- Sales down.
- Costs up.
- Opening delay.
- Loss of the largest customer or of the key person (for example the only dentist or chef).
- Supply failure or price rise.
- Wage rise.
- Extra capital need.
Do not set the size of a shock from memory. Take it from real data: a sector or place range in a named source, supplier quotes, price lists, or the past figures of that business. Show the size used and its source. If you have none, ask the user for a test size, label it "test input, not a forecast", and say that the result depends on it.

## Output
One table with the three scenarios, the break-even point, the cash low point, the funding gap and the months to profit. State which numbers are ESTIMATE and which are VERIFIED.
