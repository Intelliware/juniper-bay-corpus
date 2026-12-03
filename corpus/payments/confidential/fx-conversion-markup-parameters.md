---
title: "Foreign Exchange Conversion Rate and Markup: Parameter Schedule"
id: fx-conversion-markup-parameters
division: payments
classification: confidential:payments
doc_type: parameter-schedule
owner: "Head of Payments Operations"
version: "2.1"
effective: 2026-06-01
review: 2027-06-01
summary: "Current markups by channel and amount tier, weekend widening, rate refresh intervals and quote life used to convert currencies for retail, card, wire and commercial clients."
systems: [flux-fx, current, cardinal]
policies: [payments-risk-policy]
refers_to: [fx-conversion-markup, international-wire-pricing-and-parameters]
related: [fx-conversion-markup, international-wire-pricing-and-parameters, fx-services-pricing-and-parameters, payments-risk-policy-limits-schedule]
supersedes: [fx-conversion-markup-parameters-v1]
---

# Foreign Exchange Conversion Rate and Markup: Parameter Schedule

## Purpose and status

This schedule holds the calibrated values that the methodology *Foreign Exchange Conversion Rate and Markup* names. It is confidential to Juniper Bay Payments. The values are loaded into Flux, and Payments Operations confirms the Flux configuration against this schedule after every change. Corporate and institutional mark-ups are set by Capital Markets in *Foreign Exchange Services: Pricing and Risk Parameters* and are not repeated here.

## Parameter values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Retail exchange markup, CAD equivalent under CAD 5,000 | 1.95% | 2026-06-01 | 2.10% | Payments Risk Committee | Small tickets carry the highest handling cost per dollar |
| Retail exchange markup, CAD 5,000 to 24,999.99 | 1.35% | 2026-06-01 | 1.45% | Payments Risk Committee | Aligned to competitive online exchange offers |
| Retail exchange markup, CAD 25,000 to 99,999.99 | 0.90% | 2026-06-01 | 0.95% | Payments Risk Committee | Keeps large personal transfers on Juniper Bay rails |
| Retail exchange markup, CAD 100,000 and above | 0.65% | 2026-06-01 | 0.70% | Payments Risk Committee | Priced above the wire discount floor so that wires remain cheaper for the largest tickets |
| Commercial conversion markup, under CAD 250,000 | 0.48% | 2026-06-01 | 0.52% | Payments Risk Committee | Business cash management conversions, standard tier |
| Commercial conversion markup, CAD 250,000 and above | 0.31% | 2026-06-01 | 0.34% | Payments Risk Committee | Large business conversions, near the cost of hedging |
| Weekend widening | 0.35 percentage points | 2026-06-01 | 0.30 percentage points | Payments Risk Committee | Covers the risk of a gap when the market reopens |
| Display refresh, online and mobile | 20 seconds | 2026-06-01 | 30 seconds | Head of Payments Operations | Matches the update rate of the Flux client stream |
| Locked quote life | 75 seconds | 2026-06-01 | 90 seconds | Head of Payments Operations | Limits stale-rate exposure after a client confirms |
| Branch rate board refresh | every 12 minutes | 2026-06-01 | every 15 minutes | Head of Payments Operations | Branch boards update through the rate distribution job |
| Commercial portal refresh | 30 seconds | 2026-06-01 | 45 seconds | Head of Payments Operations | Portside conversions are quoted per request |

The card conversion markup is the public 2.5% and is not a calibrated parameter. The wire markup and its discount ladder are held in *Outgoing and incoming international wire: Pricing and Risk Parameters*; the schedule above does not change them.

## Review triggers

The Head of Payments Operations reviews these values at least once a year, and sooner when:

- Monthly FX markup revenue differs from plan by more than 8% for two consecutive months.
- A competitor move or a client complaint pattern suggests a tier is mispriced.
- Flux reports a stale-rate alert on more than 0.5% of quotes in a month.
- Capital Markets changes its corporate mark-ups so that the commercial tiers are no longer above them.

## Worked example with current values

A client buys USD 9,000 online on a weekday at a mid of 1.3850 CAD per USD.

1. CAD equivalent at mid = 9,000 x 1.3850 = CAD 12,465.00, which falls in the CAD 5,000 to 24,999.99 tier.
2. Markup = 1.35%, so the client rate is 1.3850 x 1.0135 = 1.403698.
3. CAD paid = 9,000 x 1.403698 = CAD 12,633.28; markup revenue is CAD 168.28.
4. The same purchase made on a Saturday carries the weekend widening: 1.35% + 0.35 percentage points = 1.70%, a rate of 1.408545 and a cost of CAD 12,676.91.

A business client sells USD 400,000 at the same mid. The CAD equivalent of CAD 554,000.00 is above CAD 250,000, so the markup is 0.31% and the rate is 1.3850 x (1 - 0.0031) = 1.380707. The client receives CAD 552,282.80, and markup revenue is CAD 1,717.20.
