---
title: "Merchant Discount Rate and Pricing: Parameter Schedule"
id: merchant-discount-rate-parameters
division: payments
classification: confidential:payments
doc_type: parameter-schedule
owner: "Head of Merchant Acquiring"
version: "1.8"
effective: 2026-05-01
review: 2027-05-01
summary: "Current acquirer margins and per-item fees by merchant segment, the card-not-present uplift, the chargeback fee and the reserve rule for elevated-risk merchants."
systems: [acquirer-host]
policies: [payments-risk-policy]
refers_to: [merchant-discount-rate, merchant-services-pricing-and-parameters]
related: [merchant-discount-rate, merchant-services-pricing-and-parameters, sop-merchant-onboarding, payments-risk-policy-limits-schedule]
---

# Merchant Discount Rate and Pricing: Parameter Schedule

## Purpose and status

This schedule holds the calibrated acquirer-side values named in *Merchant Discount Rate and Pricing*. It is confidential to Juniper Bay Payments and is loaded into Wharf. Business and Commercial Banking sets the blended-rate floor, the reserve for its highest-risk merchants and the chargeback referral threshold in *Merchant Services: Pricing and Risk Parameters*; this schedule does not restate them. Interchange and network assessments are not parameters: they come from the card networks' fee schedule.

## Parameter values

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Acquirer margin, micro merchant (annual card volume under CAD 250,000) | 0.48% plus CAD 0.09 per credit item | 2026-05-01 | 0.47% plus CAD 0.10 | Payments Risk Committee | Highest servicing cost per dollar processed |
| Acquirer margin, small merchant (CAD 250,000 to 1,999,999) | 0.36% plus CAD 0.07 per credit item | 2026-05-01 | 0.38% plus CAD 0.08 | Payments Risk Committee | Core segment, priced to hold share |
| Acquirer margin, mid-market merchant (CAD 2,000,000 to 14,999,999) | 0.27% plus CAD 0.06 per credit item | 2026-05-01 | 0.29% plus CAD 0.06 | Payments Risk Committee | Competitive tenders are common |
| Acquirer margin, large merchant (CAD 15,000,000 and above) | 0.17% plus CAD 0.04 per credit item | 2026-05-01 | 0.19% plus CAD 0.04 | Payments Risk Committee | Negotiated, with a floor below which Merchant Acquiring may not quote |
| Card-not-present uplift | 0.19 percentage points on CNP credit sales | 2026-05-01 | 0.17 percentage points | Payments Risk Committee | Reflects higher fraud and chargeback loss on remote sales |
| Chargeback fee | CAD 17.50 per chargeback | 2026-05-01 | CAD 15.00 | Head of Merchant Acquiring | Covers dispute handling cost |
| Reserve, elevated-risk tier | 3.75% of monthly processed volume, rolling | 2026-05-01 | 3.00% | Payments Risk Committee | Elevated tier sits below the high-risk tier set with Business and Commercial Banking |
| Reserve review period, elevated-risk tier | 7 months | 2026-05-01 | 9 months | Payments Risk Committee | Releases cash once chargeback behaviour is proven |

The reserve for the high-risk tier is the rolling percentage in *Merchant Services: Pricing and Risk Parameters*, and it is released after the review period stated there.

## Review triggers

Merchant Acquiring reviews these values every year and sooner when:

- The card networks change interchange or assessments, which moves the margin that is left after pass-through.
- Acquiring margin for a segment falls more than 6% below plan for two consecutive quarters.
- The portfolio chargeback ratio rises for three consecutive months.
- A competitor reprices a segment, or the federal small-merchant commitments change.

## Worked example with current values

A small merchant (segment CAD 250,000 to 1,999,999) has the same month as the methodology's example: CAD 162,000 card-present credit in 3,200 transactions, CAD 60,000 card-not-present credit in 1,000 transactions, CAD 28,000 debit in 1,800 transactions, with interchange of 1.45% (card-present) and 1.55% (card-not-present), assessments of 0.12% and a debit charge of CAD 0.04 interchange plus CAD 0.03 item fee.

| Component | Calculation | CAD |
|---|---|---|
| Interchange, credit | 162,000 x 1.45% + 60,000 x 1.55% | 3,279.00 |
| Assessments | 222,000 x 0.12% | 266.40 |
| Margin | 222,000 x 0.36% | 799.20 |
| CNP uplift | 60,000 x 0.19% | 114.00 |
| Per-item fees | 4,200 x CAD 0.07 | 294.00 |
| Debit | 1,800 x CAD 0.07 | 126.00 |
| **Total fees** | | **4,878.60** |

The effective rate is 4,878.60 / 250,000 = 1.951%. Four chargebacks add 4 x CAD 17.50 = CAD 70.00, so the month costs the merchant CAD 4,948.60. If the merchant sits in the elevated-risk tier, the reserve is 3.75% x CAD 250,000 = CAD 9,375.00 held back from settlements on a rolling basis, with the tier reviewed after 7 months.
