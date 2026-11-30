---
title: "Fixed-Rate Mortgage Payment Calculation: Parameter Schedule"
id: mortgage-payment-calculation-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Mortgages and Home Equity"
version: "2.1"
effective: 2026-09-14
review: 2027-03-14
summary: "The current posted and special rate grid, rate-hold days and discretionary discount limits by channel behind the Fixed-Rate Mortgage Payment Calculation."
systems: [bayline, mooring-servicing]
products: [fixed-mortgage]
refers_to: [mortgage-payment-calculation, fixed-mortgage-pricing-and-parameters]
related: [fixed-mortgage-pricing-and-parameters, retail-pricing-committee-minutes-2026-09, retail-pricing-committee-terms-of-reference, sop-mortgage-rate-hold-and-commitment]
---

# Fixed-Rate Mortgage Payment Calculation: Parameter Schedule

This schedule holds the current calibrated values for the *Fixed-Rate Mortgage Payment Calculation*. Posted and special rates are loaded weekly into the Bayline rate table by Treasury and the Head of Retail Pricing; the grid below is the grid in force from 14 September 2026. The margin floor over the Treasury funding rate, the 130-day rate hold and the 0.30 percentage point mortgage specialist discount are set in *Fixed-Rate Mortgage: Pricing and Risk Parameters* and are repeated here only because the method uses them. All figures are fictional and illustrative.

## Rate grid in force

| Term | Posted rate | Special rate | Spread | Previous special rate |
|---|---|---|---|---|
| 1 year | 6.14% | 4.89% | 1.25 points | 5.04% |
| 2 years | 6.04% | 4.69% | 1.35 points | 4.79% |
| 3 years | 6.09% | 4.59% | 1.50 points | 4.64% |
| 4 years | 6.24% | 4.64% | 1.60 points | 4.69% |
| 5 years | 6.29% | 4.54% | 1.75 points | 4.64% |
| 7 years | 6.54% | 4.99% | 1.55 points | 5.09% |
| 10 years | 6.79% | 5.19% | 1.60 points | 5.29% |

The five-year special rate is the rate the bank advertises for the Fixed-Rate Mortgage. A special rate is available to clients who meet the eligibility rules in the commitment workflow. The posted rate applies to every other client and is the base for the prepayment comparison in *Mortgage Prepayment Charge Calculation*.

## Rate hold and discount limits

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Rate-hold days | 130 days from approval | 2025-11-03 | 120 days | Retail Pricing Committee | Purchase closings in the Ontario broker channel run longer than 120 days |
| Maximum discount, branch mortgage specialist | 0.30 percentage points | 2025-11-03 | 0.30 | Retail Pricing Committee | Unchanged |
| Maximum discount, mobile mortgage specialist | 0.26 percentage points | 2026-03-02 | 0.30 | Retail Pricing Committee | Mobile channel has lower cost to serve |
| Maximum discount, broker channel | 0.14 percentage points | 2026-03-02 | 0.20 | Retail Pricing Committee | Broker compensation already carries part of the cost |
| Maximum discount, digital self-serve | 0.08 percentage points | 2026-03-02 | 0.10 | Retail Pricing Committee | No adviser time spent |
| Rate-hold extension | Up to 30 days, one time | 2026-03-02 | Not allowed | Head of Mortgages and Home Equity | New builds with delayed possession |

A discount is measured against the rate that would otherwise apply and may not take the contract rate below the margin floor. The average discount across originations and renewals is also held to the pool cap that the Retail Pricing Committee sets each season, which is 0.19 percentage points for FY2027. Discounts above the channel maximum follow the ladder in the *Retail Pricing Exception Authorities*.

## Review triggers

The Head of Mortgages and Home Equity reviews the schedule outside the weekly rate-table load when:

- the five-year special rate moves by more than 0.25 points from its value at the last review;
- the average discount used in a month exceeds the pool cap two months running;
- more than 4% of rate holds in a month expire unused;
- Treasury changes a funding floor that would put a published special rate within 0.10 points of the margin floor.

## Worked example with current values

A client takes a 400,000 dollar five-year Fixed-Rate Mortgage through a branch mortgage specialist, amortized over 25 years with monthly payments. The specialist applies the maximum discount of 0.30 points to the 4.54% special rate, giving a contract rate of 4.24%.

1. Rate per month: (1 + 0.0424 / 2)^(1/6) − 1 = 0.3502521%.
2. Number of payments: 25 × 12 = 300.
3. Payment: 400,000 × 0.003502521 / (1 − 1.003502521^−300) = 2,156.44.
4. Accelerated bi-weekly payment: 2,156.44 / 2 = 1,078.22.

At the undiscounted special rate of 4.54% the monthly payment would be 2,222.80, so the discount saves the client 66.36 a month. The quoted rate is held for 130 days from approval.
