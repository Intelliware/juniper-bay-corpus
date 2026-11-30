---
title: "Credit Risk-Weighted Assets under the Internal Ratings-Based Approach: Parameter Schedule"
id: irb-risk-weighted-assets-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Wholesale Credit Risk"
version: "2.4"
effective: 2026-02-01
review: 2027-02-01
summary: "Current calibrated long-run PDs and downturn LGDs by IRB segment, with previous values, approval and a worked RWA example."
systems: [riskrate, capital-calc]
refers_to: [irb-risk-weighted-assets]
related: [irb-risk-weighted-assets, risk-rating-master-scale-parameters, credit-risk-policy-limits-schedule, model-risk-policy-limits-schedule]
---

# Credit Risk-Weighted Assets under the Internal Ratings-Based Approach: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Credit Risk-Weighted Assets under the Internal Ratings-Based Approach* methodology. It is confidential because the segment PDs and downturn LGDs reveal the bank's loss assumptions and its capital sensitivity to each book. Values here are the ones Plimsoll reads when it runs the quarterly RWA calculation.

## Segment parameters

Both values are applied after the regulatory floors described in the methodology. The long-run PD is the average over the full economic cycle for the segment; the LGD is the downturn estimate.

| Segment | Long-run PD | Downturn LGD | Previous PD | Previous LGD | Effective |
|---|---|---|---|---|---|
| Large corporate | 0.47% | 36.4% | 0.52% | 38.1% | 2026-02-01 |
| Mid-market commercial | 1.34% | 41.7% | 1.29% | 41.7% | 2026-02-01 |
| Commercial real estate | 1.08% | 33.9% | 1.21% | 35.6% | 2026-02-01 |
| Agriculture and agri-food | 1.72% | 29.6% | 1.72% | 30.2% | 2026-02-01 |
| Residential mortgage, uninsured | 0.37% | 14.8% | 0.41% | 14.8% | 2026-02-01 |
| Home equity line of credit | 0.58% | 21.3% | 0.58% | 22.9% | 2026-02-01 |
| Qualifying revolving (credit cards) | 1.83% | 78.6% | 1.76% | 78.6% | 2026-02-01 |
| Other retail (personal loans and auto) | 2.41% | 46.3% | 2.58% | 47.0% | 2026-02-01 |

## Approval and rationale

The Model Risk Committee approved the recalibration in January 2026 on the recommendation of the Head of Wholesale Credit Risk and the Head of Retail Credit Risk. The Enterprise Risk Committee noted the resulting RWA movement.

- Large corporate and commercial real estate PDs fell because the added default years in the observation window were lighter than the dropped ones.
- Commercial real estate LGD fell after workout recoveries on office and retail properties came in above the old downturn estimate.
- Mid-market and credit card PDs rose after the incorporation of the FY2026 default experience.
- The residential mortgage PD fell with the improved delinquency performance of the 2021 and 2022 vintages; LGD was held.

## Review triggers

The Head of Wholesale Credit Risk reopens the schedule when any of these occurs: a back-test result outside the amber band of the *Model Risk Management Policy: Limits and Delegated Authorities Schedule*; a change of more than one third in a segment's default count over a year; an OSFI change to the IRB floors; a material change to the segment definitions in RiskRate. Otherwise the schedule is recalibrated annually each January.

## Worked example

Current values. A large corporate exposure has EAD CAD 50,000,000 and effective maturity 2.5 years.

1. PD 0.47% and LGD 36.4% are above the regulatory floors, so no floor binds.
2. R = 0.214869 and b = 0.169869.
3. K = 0.043789 (shown to six decimals; RWA uses full precision).
4. RWA = 0.043789 × 12.5 × 50,000,000 = CAD 27,367,945, a risk weight of 54.74%.

An uninsured residential mortgage with EAD CAD 300,000 uses R = 0.15, PD 0.37% and LGD 14.8%. K = 0.007451, so RWA = CAD 27,941, a risk weight of 9.31%.
