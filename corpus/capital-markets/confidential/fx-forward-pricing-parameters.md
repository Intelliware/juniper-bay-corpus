---
title: "FX Forward and Swap Pricing: Parameter Schedule"
id: fx-forward-pricing-parameters
division: capital-markets
classification: confidential:capital-markets
doc_type: parameter-schedule
owner: "Head of Global Markets – Foreign Exchange"
version: "1.3"
effective: 2026-04-06
review: 2027-04-06
summary: "Current forward-point charge grid, size factors, credit add-on rates and basis alert for FX forward and swap pricing, with a worked example."
systems: [flux-fx, crestline]
refers_to: [fx-forward-pricing, fx-services-pricing-and-parameters]
related: [fx-services-operating-guide, trading-limits-policy-limits-schedule, cm-risk-committee-terms-of-reference, electronic-fx-expansion-charter]
---

# FX Forward and Swap Pricing: Parameter Schedule

## Purpose

This schedule holds the calibrated values for the method in *FX Forward and Swap Pricing*. The spot mark-up over mid, sales discretion and the pre-settlement credit exposure charge are held in the *Foreign Exchange Services: Pricing and Risk Parameters* and are not repeated here, except where the worked example needs them.

## Forward-point charge grid

The charge is added to the spot mark-up and is multiplied by the size factor. Tenor bands are measured in days from the spot date: up to 31 days, up to 92, up to 183, up to 366, and above 366.

| Tenor band | Corporate | Institutional |
|---|---|---|
| Up to 1 month | 0.45 pips | 0.15 pips |
| Over 1 and up to 3 months | 0.80 pips | 0.25 pips |
| Over 3 and up to 6 months | 1.35 pips | 0.40 pips |
| Over 6 and up to 12 months | 2.15 pips | 0.65 pips |
| Over 12 months | 3.60 pips | 1.10 pips |

## Parameter table

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Corporate charge, 6 to 12 months | 2.15 pips | 2026-04-06 | 1.90 pips | Head of Global Markets – Foreign Exchange | Cross-currency basis widened; desk was giving up carry on mid-dated tickets |
| Corporate charge, over 12 months | 3.60 pips | 2026-04-06 | 3.25 pips | Head of Global Markets – Foreign Exchange | Longer tenors consume more balance sheet |
| Size factor, ticket below USD 150,000 | 1.00 | 2026-04-06 | 1.00 | Head of Global Markets – Foreign Exchange | Full grid for small tickets |
| Size factor, ticket from USD 150,000 to USD 5 million | 0.85 | 2026-04-06 | 0.90 | Head of Global Markets – Foreign Exchange | Competitive pressure from electronic streams |
| Size factor, ticket above USD 5 million | 0.60 | 2026-04-06 | 0.65 | Head of Global Markets – Foreign Exchange | Large tickets priced close to market |
| Credit add-on, borrower ratings 1 to 3 | 0.12 pips per 30 days | 2026-04-06 | 0.10 pips per 30 days | Wholesale Credit Risk concurrence | Reflects expected loss on unsecured exposure |
| Credit add-on, borrower ratings 4 to 6 | 0.31 pips per 30 days | 2026-04-06 | 0.28 pips per 30 days | Wholesale Credit Risk concurrence | As above |
| Credit add-on, borrower ratings 7 and 8 | 0.62 pips per 30 days | 2026-04-06 | 0.55 pips per 30 days | Wholesale Credit Risk concurrence | As above |
| Basis alert | 4.8 pips | 2026-04-06 | 6.0 pips | Capital Markets Risk Committee | Tighter reconciliation of quoted points to theoretical points |

The size factor applies to the forward-point charge only; it does not scale the spot mark-up or the credit add-on. Ratings 9 and weaker, and any tenor beyond the unsecured tenor cap in the Foreign Exchange Services parameters, require a collateral arrangement and carry no add-on.

## Review triggers

The grid is reviewed early when the three-month cross-currency basis moves by more than 10 basis points from the level at the last review, when the electronic client stream's win rate on forwards falls below its plan for two consecutive months, or when Wholesale Credit Risk changes the rating band definitions. The Capital Markets Risk Committee is told of every change.

## Worked example with current values

A corporate client rated 5 buys USD 120,000 forward, 273 days after spot, with no collateral arrangement. Spot is 1.3745, the CAD rate is 2.25% (actual/365) and the USD rate is 3.60% (actual/360).

- F_mid = 1.3745 × (1 + 0.0225 × 273 / 365) / (1 + 0.0360 × 273 / 360) = 1.36049. Points are −140.1.
- Spot mark-up for a corporate USD/CAD ticket below USD 150,000 is 13.5 basis points, which is 18.56 pips at this spot.
- The tenor falls in the 6 to 12 month band, so the charge is 2.15 pips, multiplied by a size factor of 1.00.
- Credit add-on: 0.31 × 273 / 30 = 2.82 pips.
- Total spread = 18.56 + 2.15 + 2.82 = 23.53 pips. Because the bank sells USD forward to the client, the spread is added: 1.36049 + 0.002353 = 1.36284, quoted as 1.3628.

If the client sold USD forward instead, the bank would be the buyer and the spread would be deducted from the mid forward rate.
