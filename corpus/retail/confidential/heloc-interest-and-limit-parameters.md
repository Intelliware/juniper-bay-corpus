---
title: "Home Equity Line Interest and Readvanceable Limit: Parameter Schedule"
id: heloc-interest-and-limit-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Mortgages and Home Equity"
version: "1.5"
effective: 2026-09-01
review: 2027-03-01
summary: "Current spreads over prime by tier, minimum line limit and overlimit tolerance for the Juniper Home Equity Line."
systems: [keelson, mooring-servicing]
products: [home-equity-line]
refers_to: [heloc-interest-and-limit, home-equity-line-pricing-and-parameters]
related: [home-equity-line-pricing-and-parameters, sop-heloc-limit-review, variable-rate-mortgage-trigger-rate-parameters, retail-pricing-committee-minutes-2026-09]
supersedes: [heloc-interest-and-limit-parameters-v1]
---

# Home Equity Line Interest and Readvanceable Limit: Parameter Schedule

This schedule holds the current calibrated values for the *Home Equity Line Interest and Readvanceable Limit* methodology. The base line margin of prime plus 0.45 percentage points, the maximum line of 850,000 dollars per client and the bureau score floor of 660 are set in *Juniper Home Equity Line: Pricing and Risk Parameters* and are used here without being restated as new facts. Juniper Bay Bank's prime rate on the effective date is 4.45%. All figures are fictional and illustrative.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Spread, tier 1 (bureau score 700 and above) | prime plus 0.45 percentage points | 2025-11-03 | prime plus 0.45 | Retail Pricing Committee | Base margin |
| Spread, tier 2 (bureau score 660 to 699) | prime plus 0.70 percentage points | 2026-03-02 | prime plus 0.65 | Retail Pricing Committee | Higher expected loss in the lower band |
| Minimum line limit | CAD 14,500 | 2026-03-02 | CAD 12,000 | Head of Mortgages and Home Equity | Smaller lines do not cover the cost to register and service |
| Overlimit tolerance | 0.5% of the limit, to a maximum of CAD 1,450 | 2026-09-01 | 1.0%, maximum CAD 2,500 | Chief Retail Credit Officer | Limits unintended breaches without hiding them |

The tolerance applies only to interest, fees and pending items that post after an advance; a client advance above the limit is always declined.

## Review triggers

The Head of Mortgages and Home Equity reviews the schedule when:

- the tier 2 share of balances exceeds 22% of the line book;
- the number of lines frozen after a valuation falls by more than 10% from the previous quarter;
- more than 0.9% of lines sit in overlimit status at month end;
- OSFI changes the treatment of revolving mortgage balances.

## Worked example with current values

A tier 2 client has a line with an average balance of 62,000 dollars for the first 10 days of a 30-day statement period and 71,500 dollars for the remaining 20 days.

1. Line rate = 4.45% + 0.70% = 5.15%.
2. Sum of balances times days: 62,000 × 10 + 71,500 × 20 = 2,050,000.
3. Interest = 2,050,000 × 5.15% / 365 = 289.25.

A tier 1 client with the same balances pays a rate of 4.90% and interest of 275.21.

For qualification, a tier 1 client with a 120,000 dollar line and a rate of 4.90% is qualified at Q = max(4.90% + 2.00%, 5.25%) = 6.90%. The payment on the full limit over 25 years is 840.50 a month.

For the overlimit tolerance, a line with a limit of 120,000 has a tolerance of 0.5% × 120,000 = 600.00, which is below the 1,450 maximum.
