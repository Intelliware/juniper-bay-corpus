---
title: "Credit Card Minimum Payment and Payment Allocation: Parameter Schedule"
id: card-minimum-payment-and-allocation-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Card Services"
version: "2.0"
effective: 2026-09-01
review: 2027-03-01
summary: "Current minimum payment percentage, floor and past-due treatment used in the card minimum payment calculation."
systems: [cardinal]
products: [credit-card]
refers_to: [card-minimum-payment-and-allocation, credit-card-pricing-and-parameters]
related: [credit-card-pricing-and-parameters, card-interest-and-grace-period-parameters, collections-roll-rate-and-treatment-parameters, sop-card-statement-and-interest-review]
---

# Credit Card Minimum Payment and Payment Allocation: Parameter Schedule

This schedule holds the current calibrated values for the *Credit Card Minimum Payment and Payment Allocation* methodology. The minimum payment percentage of 1.25% of the balance is set in *Credit card (all personal cards): Pricing and Risk Parameters* and is used below without being restated as a new fact. All figures are fictional and illustrative.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Percentage of balance, p | 1.25% | 2025-05-01 | 1.00% | Chief Retail Credit Officer | Shortens repayment time and reduces losses on revolving balances |
| Minimum payment floor | CAD 13.50 | 2026-09-01 | CAD 12.00 | Chief Retail Credit Officer | Keeps small balances from lingering at tiny payments |
| Small-balance full-payment threshold | Statement balance with interest below CAD 13.50 | 2026-09-01 | below CAD 12.00 | Chief Retail Credit Officer | Equal to the floor so the balance clears in one payment |
| Shortfall tolerance for a missed payment | CAD 3.25 | 2026-09-01 | CAD 2.00 | Head of Card Services | Avoids a missed-payment record for a rounding error or fee change |
| Past-due amount in the minimum | 100% added | 2024-01-01 | 100% | Chief Retail Credit Officer | Prevents arrears from being rolled into the balance |
| Over-limit amount in the minimum | 100% added | 2024-01-01 | 100% | Chief Retail Credit Officer | Brings the account back within its limit |

A payment that is short of the minimum by no more than the tolerance is accepted as meeting the minimum for the purposes of the missed-payment count. The shortfall is still added to the next minimum.

## Review triggers

The Head of Card Services reviews the schedule when:

- the share of cardholders paying only the minimum for six consecutive cycles exceeds the plan by 10%;
- the card net write-off rate for the year moves outside the plan range;
- the Quebec regulator or a federal regulator changes a minimum payment rule;
- more than 2% of accounts in a month are within the shortfall tolerance of a missed payment.

## Worked example with current values

A Cash Back Card has a purchase rate of 20.99% and a statement balance of 2,400 dollars.

1. Interest for the month = 2,400 × 20.99% / 12 = 41.98.
2. M0 = 41.98 + 1.25% × 2,400 = 71.98. This is above the floor of 13.50, so the minimum is 71.98.
3. For a Quebec cardholder, 5% × 2,400 = 120.00, so the minimum is 120.00.
4. Paying only the minimum, the balance takes 184 months (15 years and 4 months) to repay, with payments of 5,359.82. For a Quebec cardholder it takes 91 months (7 years and 7 months) and 3,611.34.

A second card has a statement balance of 400 dollars with interest of 7.00 for the month. M0 = 7.00 + 1.25% × 400 = 12.00, which is below the floor, so the minimum is 13.50. A cardholder who pays 11.00 is short by 2.50, within the 3.25 tolerance, so the payment counts as meeting the minimum.
