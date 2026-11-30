---
title: "Borrower Risk Rating and PD Master Scale"
id: risk-rating-master-scale
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Wholesale Credit Risk"
version: "3.1"
effective: 2026-03-02
review: 2027-03-02
summary: "How RiskRate converts scorecard output into a 22-notch borrower risk rating and a master-scale PD, how facility ratings and LGD grades are assigned, and how overrides and annual reviews work."
systems: [riskrate]
policies: [wholesale-credit-policy, model-risk-policy]
refers_to: [risk-rating-master-scale-parameters]
related: [irb-risk-weighted-assets, ifrs9-expected-credit-loss, wholesale-credit-policy, riskrate-system-overview, risk-wholesale-credit-risk-procedure]
---

# Borrower Risk Rating and PD Master Scale

## Purpose and scope

This methodology explains how Wholesale Credit Risk assigns every commercial, corporate, real estate and agricultural borrower a borrower risk rating (BRR) on a 22-notch scale, and the probability of default (PD) attached to each notch. The BRR drives pricing, approval authority, hold limits, expected credit loss staging, and IRB capital. Retail portfolios use pooled PD segments and are outside this document.

RiskRate holds the scorecards, the master scale and the rating history. A separate 12-grade reporting scale, used in limit schedules and management reporting, groups the 22 notches.

## Formula

```text
Step 1  Scorecard points:  Score = Offset + Factor × ln(odds),   Factor = PDO / ln(2),   Offset = BaseScore − Factor × ln(BaseOdds)
Step 2  Score to PD:       odds(Score) = BaseOdds × 2^((Score − BaseScore) / PDO);   PD_raw = 1 / (1 + odds)
Step 3  Master-scale band: find the notch whose band [Lower_n, Upper_n) contains PD_raw
Step 4  Notch PD:          PD_n = √(Lower_n × Upper_n)                  (geometric midpoint, used for pricing and capital)
Step 5  Override:          BRR_final = BRR_model + override notches, within the override limits
Step 6  Facility rating:   FRR = BRR_final paired with an LGD grade (A to F) from the facility's expected LGD
```

BaseScore, BaseOdds (good to bad) and PDO (points to double the odds) are calibrated for each scorecard. Band boundaries are set so that notches widen geometrically: narrow in the investment-grade range, wider below it.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Score | Scorecard result from financial, qualitative and behavioural factors | Points | RiskRate |
| BaseScore, BaseOdds, PDO | Scorecard calibration constants | Points, ratio, points | RiskRate model settings |
| PD_raw | Unadjusted PD from the scorecard | Decimal | Calculated |
| Lower_n, Upper_n | Band boundaries for notch n | Decimal | Master scale |
| BRR | Borrower risk rating, 1 (strongest) to 19 performing, 20 to 22 default grades | Notch | RiskRate |

## Conventions

- Notches 1 to 10 correspond to investment-grade equivalents (AAA to BBB−), 11 to 19 to non-investment grade (BB+ to CCC−), and 20 to 22 to default, mapped to default categories, with PD set at 100%.
- Each scorecard is specific to a segment: large corporate, mid-market, commercial real estate, agriculture and small business. Borrowers with an external rating are checked against the equivalent notch; a gap of more than three notches needs documented reasoning.
- PD floors for capital are applied in the IRB calculation, not on the master scale, so notch 1 can show a PD below the capital floor.
- Ratings are assigned at origination, reviewed at least annually, and refreshed when financial statements arrive or a trigger event occurs (covenant breach, missed payment, adverse news).
- Downward overrides take effect at once; upward overrides need approval before the rating changes.

## Worked example

Illustrative values, not current parameters.

A scorecard has BaseScore 600 at BaseOdds 50:1 and PDO 20.

1. A borrower scores 640. odds = 50 × 2^((640 − 600) / 20) = 50 × 4 = 200, so PD_raw = 1 / 201 = 0.4975%.
2. Illustrative band for notch 11 is 0.40% to 0.70%. PD_raw falls inside, so BRR_model = 11.
3. PD_11 = √(0.0040 × 0.0070) = 0.5292%.
4. The analyst proposes a one-notch upgrade because a guarantee is not yet in the model. Under the illustrative override limit of one notch, the Head of Wholesale Credit Risk's delegate approves it and BRR_final = 10, with the reason recorded.

## Parameters

Parameters are the PD band boundaries for each notch, scorecard calibration constants, the mapping of notches to the 12-grade reporting scale, LGD grade bands, override limits, override-rate triggers and review frequencies. Current values are in the *Borrower Risk Rating and PD Master Scale: Parameter Schedule*.

## Controls and governance

The Head of Wholesale Credit Risk owns the scale. Model Risk Management validates each scorecard annually under the *Model Risk Management Policy* and the Model Risk Committee approves changes to band boundaries. Credit officers cannot rate borrowers they originate. Wholesale Credit Risk reports the override rate and rating migration to the Senior Credit Committee quarterly, and Internal Audit tests rating assignment on a sample.

## Regulatory basis

OSFI's CAR chapter on IRB sets the minimum requirements for rating system design, including the number of grades, rating criteria, override policy and annual review. Guideline E-23 covers model risk. This document is not regulatory guidance.

## Related documents

*Credit Risk-Weighted Assets under the Internal Ratings-Based Approach*, *IFRS 9 Expected Credit Loss Calculation*, *Wholesale Credit Policy*, *RiskRate System Overview*, and the Wholesale Credit Risk procedure.
