---
title: "Investment Performance Calculation: Parameter Schedule"
id: investment-performance-calculation-parameters
division: wealth
classification: confidential:wealth
doc_type: parameter-schedule
owner: "Head of Juniper Bay Asset Management"
version: "3.0"
effective: 2026-01-19
review: 2026-07-20
summary: "Current large-flow revaluation thresholds, composite inclusion rules and reporting age limits for investment performance calculation."
systems: [tiller, galleon, ballast]
refers_to: [investment-performance-calculation]
related: [jb-mutual-funds-pricing-and-parameters, wealth-investment-committee-minutes-2026-01, sop-performance-reporting]
---

# Investment Performance Calculation: Parameter Schedule

## Purpose and status

This schedule gives the current calibrated parameters for *Investment Performance Calculation*. It is confidential to Wealth Management because composite rules affect which portfolios appear in published track records. Tiller carries a copy of every value, and the performance measurement lead confirms the match after each change. The Wealth Investment Committee reviews the composite rules each year.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Large-flow revaluation threshold, account | 7.25% of the account value at the start of the flow day | 2026-01-19 | 10% | Head of Juniper Bay Asset Management | Reduces Modified Dietz error on large flows |
| Large-flow threshold, composite | 12.5% of composite assets | 2026-01-19 | 15% | Wealth Investment Committee | Avoids distortion from one big client flow |
| Minimum portfolio size for composite inclusion | CAD 425,000 | 2026-01-19 | CAD 400,000 | Wealth Investment Committee | Smaller accounts are managed differently in practice |
| New portfolio inclusion | from the first full month after funding | 2026-01-19 | from the first day | Wealth Investment Committee | Avoids funding-period noise |
| Terminated portfolio exclusion | through the last full month before termination | 2026-01-19 | through the termination date | Wealth Investment Committee | Avoids liquidation-period noise |
| Minimum account age for reporting returns | 61 days | 2026-01-19 | 30 days | Head of Wealth Compliance | Avoids misleading very short-period figures |
| Benchmark rebalance frequency | monthly | 2026-01-19 | quarterly | Wealth Investment Committee | Matches the portfolio rebalancing process |

The dispersion measure for a composite is shown only where it has at least six portfolios for the full year, following the public composite presentation standard.

## Review triggers

Reviewed every six months. An earlier review follows a restatement of a published composite, a performance measurement error affecting more than five clients, a change in client reporting rules, or an observation from the Model Risk Committee on the calculation engine.

## Worked example with current values

A portfolio has CAD 1,200,000 at the start of a 30-day month, a withdrawal of CAD 40,000 after the close of day 9, and a deposit of CAD 130,000 at the start of day 18. The portfolio is above the CAD 425,000 minimum.

- The withdrawal is 3.3% of account value, below the 7.25% threshold, so it stays inside a Modified Dietz period.
- The deposit is 130,000 ÷ 1,236,000 = 10.5% of the account value at the close of day 17, which is above 7.25%. Tiller revalues on day 17 (close value CAD 1,236,000) and starts a new sub-period.
- Sub-period 1 (17 days): the withdrawal weight is 8 ÷ 17. R1 = (1,236,000 − 1,200,000 + 40,000) ÷ (1,200,000 − 40,000 × 8 ÷ 17) = 6.43%.
- Sub-period 2 (13 days): beginning value 1,236,000 + 130,000 = 1,366,000; ending value 1,391,000; R2 = 1.83%.
- Linked return = 1.0643 × 1.0183 − 1 = 8.38%.
- The account is not reported to the client until it has been open for 61 days.

## Governance

Changes are proposed by the performance measurement lead, reviewed by the Head of Juniper Bay Asset Management and approved as shown. The Chief Compliance Officer is informed of any change to composite inclusion rules. Staff must not share composite rules with prospects.
