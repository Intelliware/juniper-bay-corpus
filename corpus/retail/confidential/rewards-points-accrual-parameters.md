---
title: "Card Rewards Points Accrual and Liability: Parameter Schedule"
id: rewards-points-accrual-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Card Services"
version: "1.6"
effective: 2026-09-01
review: 2027-03-01
summary: "Current earn rates, redemption value, breakage rate and bonus caps for card rewards, with the resulting liability per point."
systems: [rewards-ledger, cardinal]
products: [travel-rewards-card, cash-back-card]
refers_to: [rewards-points-accrual, travel-rewards-card-pricing-and-parameters, cash-back-card-pricing-and-parameters]
related: [travel-rewards-card-pricing-and-parameters, cash-back-card-pricing-and-parameters, sop-rewards-adjustments, retail-pricing-committee-minutes-2026-09]
---

# Card Rewards Points Accrual and Liability: Parameter Schedule

This schedule holds the current calibrated values for the *Card Rewards Points Accrual and Liability* methodology. The Cash Back Card base rate of 1 percent, its grocery rate of 2.25 percent on up to CAD 6,000 a quarter, the Travel Rewards Card liability value of 0.92 cents per point and its 35,000 point welcome bonus are set in *Cash Back Card: Pricing and Risk Parameters* and *Travel Rewards Card: Pricing and Risk Parameters* and are used below without being restated as new facts. All figures are fictional and illustrative.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Travel Rewards earn rate, travel booked through the Rewards portal | 3 points per dollar | 2026-03-02 | 3 | Retail Pricing Committee | Steers bookings to the portal |
| Travel Rewards earn rate, dining and groceries | 2 points per dollar | 2026-03-02 | 2 | Retail Pricing Committee | Everyday categories |
| Travel Rewards earn rate, all other purchases | 1 point per dollar | 2024-01-01 | 1 | Retail Pricing Committee | Base rate |
| Redemption value of a point | 1.00 cent | 2025-11-03 | 1.00 cent | Retail Pricing Committee | Fixed value redemption |
| Breakage rate | 8.0% | 2026-09-01 | 7.2% | Finance, approved by the Chief Financial Officer's delegate | Re-estimated from the 2024 and 2025 cohorts |
| Liability per point | 0.92 cents | 2026-09-01 | 0.928 cents | Finance | Redemption value x (1 - breakage rate) |
| Campaign bonus cap | 42,500 points per cardholder per year | 2026-03-02 | 50,000 | Head of Card Services | Contains the cost of stacked campaigns |
| Welcome bonus clawback period | 12 months | 2024-01-01 | 12 months | Head of Card Services | Applies to the 35,000 point bonus |

The Cash Back Card pays its programme from interchange at a planning cost of 0.82 percent of eligible spend, as set in its own pricing document.

## Review triggers

The Head of Card Services and the Controller review the schedule when:

- the observed redemption rate moves by more than 1.5 percentage points from the breakage assumption in a quarter;
- points outstanding grow faster than eligible spend by more than 8% in a year;
- a campaign bonus costs more than 15% above its budget;
- the accounting policy for loyalty programmes changes.

## Worked example with current values

A Travel Rewards cardholder spends 1,800 dollars on travel booked through the portal, 1,300 on dining and groceries and 2,400 on other purchases in a month, and returns a 300 dollar dining purchase.

1. Points: 1,800 × 3 + 1,300 × 2 + 2,400 × 1 = 10,400.
2. Return: 300 × 2 = 600 points reversed, so net points = 9,800.
3. Liability on the 10,400 points issued at 0.92 cents = 95.68 dollars; on the 9,800 net points, 90.16 dollars.

A welcome bonus of 35,000 points carries a liability of 35,000 × 0.92 cents = 322.00 dollars.

For cash back, a Cash Back Card spends 7,000 dollars on groceries and 3,000 on other purchases in a quarter. The first 6,000 of grocery spend earns 2.25% = 135.00, the remaining 1,000 earns the 1% base rate = 10.00 and the other purchases earn 30.00, a total of 175.00.

A portfolio with 24,000,000 points outstanding has a liability of 220,800 dollars. If breakage were re-estimated at 9.5%, the liability would fall by 3,600 dollars, to 217,200.
