---
title: "Mortgage Prepayment Charge Calculation: Parameter Schedule"
id: mortgage-prepayment-charge-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Mortgages and Home Equity"
version: "2.0"
effective: 2026-09-14
review: 2027-03-14
summary: "Current prepayment privileges, quote validity and waiver authority by role for mortgage prepayment charges."
systems: [mooring-servicing]
products: [fixed-mortgage, variable-mortgage]
refers_to: [mortgage-prepayment-charge, mortgage-payment-calculation-parameters]
related: [fixed-mortgage-pricing-and-parameters, sop-mortgage-prepayment-quote-and-discharge, retail-pricing-committee-minutes-2026-09, mortgage-payment-calculation-parameters]
---

# Mortgage Prepayment Charge Calculation: Parameter Schedule

This schedule holds the current calibrated values for the *Mortgage Prepayment Charge Calculation*. The posted rates used in the comparison are in the *Fixed-Rate Mortgage Payment Calculation: Parameter Schedule*. The annual lump-sum privilege of 15% of the original principal is a published product term, set in *Fixed-Rate Mortgage: Pricing and Risk Parameters*, and is used below. All figures are fictional and illustrative.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Annual lump-sum privilege, Fixed-Rate Mortgage | 15% of original principal | 2024-01-01 | 15% | Retail Pricing Committee | Published product term |
| Payment increase privilege | up to 22.5% of the current regular payment, once in each contract year | 2026-03-02 | 20% | Retail Pricing Committee | Competitive with the market and low loss of margin |
| Prepayment quote validity | 16 calendar days | 2026-03-02 | 30 days | Head of Mortgages and Home Equity | Posted rates move weekly; shorter quotes cut rate arbitrage |
| Comparison-term rounding | rounded down to the nearest posted term | 2024-01-01 | same | Retail Pricing Committee | Disclosed in the mortgage agreement |

## Waiver authority

A waiver reduces or removes a charge that has been calculated correctly. The calculation itself cannot be changed.

| Role | Maximum charge waived per mortgage |
|---|---|
| Mortgage specialist | none |
| Branch Manager | CAD 1,725 |
| District Manager | CAD 6,400 |
| Head of Mortgages and Home Equity | CAD 19,250 |
| Retail Pricing Committee | above CAD 19,250 |

Waivers for a client who is selling after a documented hardship event follow the *Financial Hardship Programme: Staff Operating Guide*. The FY2027 mortgage discretionary discount budget does not cover waivers; they are reported separately.

## Review triggers

The Head of Mortgages and Home Equity reviews the schedule when:

- waived charges exceed 7.5% of calculated charges in a quarter;
- the five-year posted rate moves by more than 1.00 point in 90 days;
- the Financial Consumer Agency of Canada issues new guidance on prepayment disclosure;
- more than 3% of quotes in a month are recalculated at payout.

## Worked example with current values

A client's five-year Fixed-Rate Mortgage was funded for 360,000 dollars at a contract rate of 5.39% when the posted rate was 6.89%. The client pays out 300,000 dollars with 30 months left. The current 2-year posted rate is 6.04%.

1. Unused privilege: 15% × 360,000 = 54,000, so B = 246,000.
2. 3MI = 246,000 × 5.39% × 3 / 12 = 3,314.85.
3. Original discount: 6.89% − 5.39% = 1.50 points.
4. Comparison rate: 6.04% − 1.50% = 4.54%.
5. IRD = 246,000 × (5.39% − 4.54%) × 2.5 = 5,227.50.
6. Charge = 5,227.50, valid for 16 days.

The charge is above a Branch Manager's limit of 1,725 and within the District Manager's limit of 6,400, so a waiver of the full amount needs the District Manager.
