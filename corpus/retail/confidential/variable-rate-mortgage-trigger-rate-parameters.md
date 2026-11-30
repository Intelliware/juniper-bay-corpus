---
title: "Variable-Rate Mortgage Repricing and Trigger Rate: Parameter Schedule"
id: variable-rate-mortgage-trigger-rate-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Mortgages and Home Equity"
version: "1.4"
effective: 2026-09-01
review: 2027-03-01
summary: "Current spreads to prime by segment, trigger point and outreach thresholds for variable-rate mortgages."
systems: [mooring-servicing]
products: [variable-mortgage]
refers_to: [variable-rate-mortgage-trigger-rate, variable-mortgage-pricing-and-parameters]
related: [variable-mortgage-pricing-and-parameters, sop-trigger-rate-client-outreach, sop-prime-rate-change-processing, retail-quarterly-review-fy2026-q4]
---

# Variable-Rate Mortgage Repricing and Trigger Rate: Parameter Schedule

This schedule holds the current calibrated values for the *Variable-Rate Mortgage Repricing and Trigger Rate* methodology. Juniper Bay Bank's prime rate on the effective date is 4.45%. The maximum standard discount of 0.70 percentage points below prime and the 37-year payment-reset trigger are set in *Variable-Rate Mortgage: Pricing and Risk Parameters*; they are used below and not restated as new facts. All figures are fictional and illustrative.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Spread, best-qualified clients (bureau score 760 and above) | prime minus 0.70 percentage points | 2025-11-03 | prime minus 0.70 | Retail Pricing Committee | Maximum standard discount |
| Spread, standard clients | prime minus 0.50 percentage points | 2026-03-02 | prime minus 0.55 | Retail Pricing Committee | Margin protection as funding costs rose |
| Spread, refinance and switch-in | prime minus 0.35 percentage points | 2026-03-02 | prime minus 0.35 | Retail Pricing Committee | Unchanged |
| Spread, rental and investment | prime minus 0.15 percentage points | 2026-03-02 | prime minus 0.20 | Retail Pricing Committee | Higher loss given default |
| Trigger point percentage | 103.5% of original principal | 2026-09-01 | 105% | Chief Retail Credit Officer | Earlier action limits negative amortization |
| Early-warning amortization threshold | remaining amortization of 33.5 years | 2026-09-01 | 35 years | Head of Mortgages and Home Equity | Contact before the reset |
| Reset payment-increase threshold for advisor call | payment rises by more than 12.5% | 2026-09-01 | 15% | Chief Retail Credit Officer | Payment shock is the main complaint driver |
| Outreach after trigger rate reached | within 7 business days | 2026-09-01 | 10 business days | Head of Mortgages and Home Equity | Aligns with the consumer protection framework |

## Review triggers

The schedule is reviewed when:

- prime changes by 1.00 point or more within 90 days;
- more than 1.2% of the variable book is within 0.50 points of its trigger rate;
- the number of payment resets in a month exceeds its trailing six-month average by 40%;
- a supervisory body changes its position on negative amortization.

## Worked example with current values

A client in the standard segment borrowed 500,000 dollars at prime minus 0.50 points when prime was 4.45%, a contract rate of 3.95%, over 25 years with monthly compounding. The monthly payment is 2,625.40. After 36 payments the balance is 462,626.34. The trigger point is 103.5% × 500,000 = 517,500.00.

1. Trigger rate: 2,625.40 × 12 / 462,626.34 = 6.81%, reached when prime is 7.31%.
2. Remaining amortization at 3.95% is 22.0 years. It reaches the 33.5-year early warning at a contract rate of 5.84% (prime 6.34%) and the 37-year reset at 6.09% (prime 6.59%).
3. If the reset fires at 6.09%, the payment is recalculated over the original remaining 264 months: 3,184.74, an increase of 21.3%. That is above the 12.5% threshold, so the client is offered a call with an advisor.

The reset therefore fires well before the trigger rate for this client, which is the purpose of the amortization trigger.
