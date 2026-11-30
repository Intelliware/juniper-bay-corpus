---
title: "Credit Risk-Weighted Assets under the Internal Ratings-Based Approach"
id: irb-risk-weighted-assets
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Wholesale Credit Risk"
version: "2.4"
effective: 2026-02-01
review: 2027-02-01
summary: "How Juniper Bay turns model PD, LGD, EAD and maturity into credit risk-weighted assets under the internal ratings-based approach, and which portfolios stay on the standardized approach."
systems: [riskrate, capital-calc]
policies: [credit-risk-policy, capital-management-policy]
refers_to: [irb-risk-weighted-assets-parameters]
related: [risk-rating-master-scale, capital-ratio-calculation, ifrs9-expected-credit-loss, credit-risk-policy, riskrate-system-overview]
---

# Credit Risk-Weighted Assets under the Internal Ratings-Based Approach

## Purpose and scope

This methodology explains how Risk Management calculates credit risk-weighted assets (RWA) for exposures that Juniper Bay treats under the internal ratings-based (IRB) approach in OSFI's *Capital Adequacy Requirements* (CAR). It covers corporate and commercial exposures, residential mortgages, qualifying revolving retail exposures (credit cards and unsecured lines) and other retail exposures. Corporate Treasury uses the result in the *Regulatory Capital Ratio Calculation*, and Wholesale and Retail Credit Risk use it in pricing, limits and the capital plan.

Portfolios that OSFI has not approved for IRB, and small or immaterial portfolios that the Head of Wholesale Credit Risk and the Head of Retail Credit Risk have agreed to keep outside IRB (for example some acquired books and sovereign-like exposures), stay on the standardized approach. They use the supervisory risk weights in CAR and are not covered here.

## Formula

RiskRate supplies PD, LGD, EAD and effective maturity for each exposure. Plimsoll applies the steps below.

```text
Step 1  Floors:        PD = max(PD_model, PD_floor);  LGD = max(LGD_model, LGD_floor for the exposure class and collateral type)
Step 2  Correlation R: Corporate:           R = 0.12 × w + 0.24 × (1 − w),   w = (1 − e^(−50 × PD)) / (1 − e^(−50))
                       Residential mortgage: R = 0.15
                       Qualifying revolving: R = 0.04
                       Other retail:         R = 0.03 × v + 0.16 × (1 − v),   v = (1 − e^(−35 × PD)) / (1 − e^(−35))
Step 3  Maturity adj:  b = (0.11852 − 0.05478 × ln(PD))^2                     (corporate only)
Step 4  Capital K:     Retail:    K = LGD × N[ (G(PD) + √R × G(0.999)) / √(1 − R) ] − PD × LGD
                       Corporate: K = [ LGD × N[ (G(PD) + √R × G(0.999)) / √(1 − R) ] − PD × LGD ]
                                      × (1 + (M − 2.5) × b) / (1 − 1.5 × b)
Step 5  RWA:           RWA = K × 12.5 × EAD
```

N is the standard normal cumulative distribution and G is its inverse. The 12.5 multiplier is the reciprocal of the 8% capital ratio used in the definition of RWA. Total RWA is then tested against the output floor in the *Regulatory Capital Ratio Calculation*.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| PD | One-year probability of default, from the master scale or retail pools | Decimal | RiskRate |
| LGD | Downturn loss given default | Decimal | RiskRate |
| EAD | Drawn balance plus credit conversion factor times undrawn commitment | CAD | RiskRate, Plimsoll |
| M | Effective maturity, bounded between 1 and 5 years | Years | RiskRate |
| R | Asset correlation | Decimal | Calculated |
| K | Capital requirement per dollar of EAD | Decimal | Calculated |

## Conventions

- PD and LGD are calculated at exposure level and RWA is summed at month end. Quarter-end figures are frozen for regulatory reporting.
- PD floors apply to every IRB class; LGD floors differ by class and collateral and follow CAR.
- Defaulted exposures are not run through the formula: RWA uses the best estimate of expected loss compared with provisions, as CAR sets out.
- Amounts are in CAD. Foreign currency exposures are converted at the month-end Bank of Canada rate.
- Rounding: K is carried at full precision and shown to six decimals in examples; RWA is rounded to the nearest dollar.

## Worked example

Illustrative values, not current parameters.

A corporate exposure has PD 1.00%, LGD 40%, M 2.5 years and EAD 10,000,000 (CAD).

1. w = (1 − e^(−0.5)) / (1 − e^(−50)) = 0.393469, so R = 0.12 × 0.393469 + 0.24 × 0.606531 = 0.192784.
2. b = (0.11852 − 0.05478 × ln 0.01)^2 = 0.137486.
3. The argument of N is (G(0.01) + √0.192784 × G(0.999)) / √(1 − 0.192784) = −1.079095, so N = 0.140273 and K before adjustment = 0.40 × 0.140273 − 0.01 × 0.40 = 0.052109.
4. At M = 2.5 the maturity term (1 + (M − 2.5) × b) is 1. Dividing by (1 − 1.5 × 0.137486) = 0.793771 gives K = 0.065648.
5. RWA = 0.065648 × 12.5 × 10,000,000 = CAD 8,205,938, a risk weight of 82.06%.

A residential mortgage with PD 0.50%, LGD 15%, EAD CAD 400,000 uses R = 0.15 and no maturity term: K = 0.009354, RWA = CAD 46,772.

## Parameters

The calibrated inputs are the long-run model PD and downturn LGD for each segment, and the segment list itself. Current values are in the *Credit Risk-Weighted Assets under the Internal Ratings-Based Approach: Parameter Schedule*. The PD floor, LGD floors, correlations and maturity bounds above are set by OSFI and are not Juniper Bay parameters.

## Controls and governance

The Head of Wholesale Credit Risk owns this method and the Head of Retail Credit Risk co-owns the retail classes. Changes to formulas or segment definitions go to the Model Risk Committee. Model Risk Management validates PD, LGD and EAD models under the *Model Risk Management Policy* and reviews the calculation code annually. Capital Management reconciles Plimsoll RWA to the general ledger exposure at each quarter end, with differences above tolerance investigated before sign-off.

## Regulatory basis

OSFI's CAR sets the IRB risk-weight functions, floors and approval conditions; Guideline E-23 sets model risk expectations. The method follows the Basel framework as OSFI has adopted it. This document is not regulatory guidance.

## Related documents

*Borrower Risk Rating and PD Master Scale*, *IFRS 9 Expected Credit Loss Calculation*, *Credit Risk Policy*, *Capital Management Policy*, *RiskRate System Overview*.
