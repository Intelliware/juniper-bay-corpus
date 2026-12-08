---
title: "Effective Interest Rate Method for Loan Fees and Costs: Parameter Schedule"
id: effective-interest-rate-parameters
division: finance
classification: confidential:finance
doc_type: parameter-schedule
owner: "Head of Accounting Policy"
version: "2.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Current expected lives by product, capitalisation thresholds, the line for individual EIR schedules and the trigger for catch-up adjustments."
systems: [anchor, keelson, mooring-servicing]
policies: [accounting-policy-manual]
refers_to: [effective-interest-rate, accounting-policy-manual]
related: [effective-interest-rate, accounting-policy-manual, fixed-mortgage-pricing-and-parameters, personal-loan-pricing-and-parameters]
supersedes: [effective-interest-rate-parameters-v1]
---

# Effective Interest Rate Method for Loan Fees and Costs: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values named in *Effective Interest Rate Method for Loan Fees and Costs*. It is confidential to Finance. The Accounting Policy Committee approves the values, and Financial Reporting loads them into the EIR engine in Anchor. Expected lives are re-estimated each quarter and changed only when the evidence is sustained, as the review triggers below describe.

## Parameter values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Expected life, fixed-rate mortgage | 43 months | 2026-02-01 | 47 months | Accounting Policy Committee | Prepayment and mid-term refinancing rose through FY2025 |
| Expected life, variable-rate mortgage | 38 months | 2026-02-01 | 38 months | Accounting Policy Committee | Observed lives unchanged |
| Expected life, home equity line | 71 months | 2026-02-01 | 66 months | Accounting Policy Committee | Balances stay open longer than assumed |
| Expected life, personal loan | 31 months | 2026-02-01 | 33 months | Accounting Policy Committee | Early repayment on consolidation loans |
| Expected life, auto loan | 37 months | 2026-02-01 | 39 months | Accounting Policy Committee | Trade-in cycle shortened |
| Cost capitalisation threshold | CAD 85 per loan | 2026-02-01 | CAD 75 | Head of Accounting Policy | Costs below this are expensed as incurred |
| Fee recognition threshold | CAD 40 per loan | 2026-02-01 | CAD 35 | Head of Accounting Policy | Fees below this are taken to income when received |
| Line for an individual EIR schedule | Loans above CAD 2.5 million | 2026-02-01 | CAD 2.0 million | Head of Accounting Policy | Smaller loans are grouped by product and funding month |
| Catch-up trigger, change in expected life | 4 months or more for a product | 2026-02-01 | 6 months | Accounting Policy Committee | Smaller changes are absorbed in the next quarterly re-estimate |
| Catch-up trigger, size | Net catch-up above CAD 1.25 million for a quarter | 2026-02-01 | CAD 1.0 million | Accounting Policy Committee | Reported to the Audit Committee of the Board |

## Review triggers

The Head of Accounting Policy brings a value forward for review when:

- Quarterly observed prepayment and renewal data show the realised life for a product more than 3 months away from the value in this schedule for two consecutive quarters.
- A change in product features, such as a new prepayment privilege or a new broker compensation structure, alters the likely behaviour.
- The auditors raise a finding on a value or on the supporting data.
- Interest rates move by more than 100 basis points in a quarter, which tends to change refinancing behaviour.

## Worked example with current values

A broker-originated CAD 400,000 fixed-rate mortgage (4.80% compounded semi-annually, 25-year amortisation, payment CAD 2,281.09) carries a broker commission of CAD 2,640 and an origination fee of CAD 600. A CAD 60 appraisal cost reimbursed to the broker is also paid.

1. The CAD 2,640 commission is above the CAD 85 cost threshold, so it is capitalised. The CAD 60 appraisal cost is below it and is expensed. The CAD 600 fee is above the CAD 40 threshold and is deferred. Net deferred amount = 2,640 - 600 = CAD 2,040, and the carrying amount is CAD 402,040.00.
2. The expected life is 43 months, and the contractual balance at month 43 is CAD 367,402.39.
3. Solving for the monthly rate with 43 payments of CAD 2,281.09 plus that balance gives r = 0.382670% per month.
4. Month 1 interest income = 402,040.00 x 0.3826704% = CAD 1,538.48. Cash interest is CAD 1,584.23, so the net deferred cost reduces income by CAD 45.75 in the first month.
5. The loan is below the CAD 2.5 million line, so it shares a schedule with other fixed-rate mortgages funded in the same month.
