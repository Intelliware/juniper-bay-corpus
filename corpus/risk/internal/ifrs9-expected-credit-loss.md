---
title: "IFRS 9 Expected Credit Loss Calculation"
id: ifrs9-expected-credit-loss
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Retail Credit Risk"
version: "4.0"
effective: 2026-08-03
review: 2027-08-03
summary: "How Provision calculates 12-month and lifetime expected credit loss, tests for significant increase in credit risk, weights macroeconomic scenarios and applies management overlays."
systems: [ifrs9-engine, riskrate, tributary]
policies: [credit-risk-policy, accounting-policy-manual, model-risk-policy]
refers_to: [ifrs9-expected-credit-loss-parameters]
related: [sop-quarterly-ecl-run, sop-macro-scenario-generation, risk-rating-master-scale, irb-risk-weighted-assets, accounting-policy-manual]
---

# IFRS 9 Expected Credit Loss Calculation

## Purpose and scope

This methodology explains how Juniper Bay measures expected credit loss (ECL) on loans, undrawn commitments and other financial assets under IFRS 9. Retail Credit Risk and Wholesale Credit Risk run it each quarter in Provision. Finance books the result in Ledgerline as the allowance for credit losses, and the Chief Risk Officer and the Chief Financial Officer rely on it for disclosure and the capital plan. It applies to all credit exposures at amortized cost or fair value through other comprehensive income.

## Formula

```text
Stage 1:  ECL = Σ over t = 1..12 months of  mPD_t × LGD_t × EAD_t × DF_t
Stage 2:  ECL = Σ over t = 1..remaining life of  mPD_t × LGD_t × EAD_t × DF_t
Stage 3:  ECL = EAD × LGD                     (PD = 100%), or the shortfall of discounted cash flows for individually assessed files
DF_t   =  (1 + EIR)^(−t)                       (effective interest rate, in years)
Scenario ECL_s: the same sums with PD, LGD and EAD conditioned on scenario s
Weighted ECL  =  Σ over s of  w_s × ECL_s       (base, upside, downside, severe downside; Σ w_s = 1)
Allowance     =  Weighted ECL + management overlays
```

Marginal PD (mPD) is the probability of default in period t given survival to it. Point-in-time PD starts from the through-the-cycle PD on the master scale and is conditioned on the macroeconomic scenario. Staging tests, in order:

```text
SICR if any of:  lifetime PD today ÷ lifetime PD at origination ≥ relative threshold  AND  absolute increase ≥ absolute threshold
                 notch downgrade since origination ≥ notch threshold (wholesale)
                 watch list or forbearance flag
                 payment more than 30 days past due (backstop)
Stage 3 if:      90 or more days past due, or unlikely to pay
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| mPD_t | Marginal point-in-time PD | Decimal | RiskRate, Provision |
| LGD_t | Expected loss given default, with collateral and cure | Decimal | Provision |
| EAD_t | Exposure at default: drawn plus credit conversion factor times undrawn, amortized to period t | CAD | Tributary, Provision |
| EIR | Effective interest rate of the contract | Decimal | Tributary |
| w_s | Scenario weight | Decimal | Enterprise Risk Committee |
| Overlay | Post-model adjustment | CAD | Provision |

## Conventions

- Lifetime is the contractual life for term loans and a behavioural life for revolving products. Retail revolving EAD uses a behavioural credit conversion factor.
- Stage 2 exposures return to stage 1 only after a probation period of consecutive months with no SICR trigger; stage 3 exposures cure through stage 2.
- The explicit macroeconomic forecast covers a fixed number of quarters, after which PDs revert linearly to long-run averages.
- ECL is calculated at account level at month end and reported at quarter end. Amounts are in CAD. Rounding is to the cent at account level.
- Overlays are separate lines with an owner, a quantification, an approval and a release trigger.

## Worked example

Illustrative values, not current parameters.

A three-year loan has EIR 6%, LGD 40%, marginal PDs of 1.5%, 1.8% and 2.0%, and expected EADs of CAD 900,000, 700,000 and 500,000 in the three years.

| Year | mPD | EAD | DF | mPD × LGD × EAD × DF |
|---|---|---|---|---|
| 1 | 1.5% | 900,000 | 0.943396 | 5,094.34 |
| 2 | 1.8% | 700,000 | 0.889996 | 4,485.58 |
| 3 | 2.0% | 500,000 | 0.839619 | 3,358.48 |

Stage 1 ECL is CAD 5,094.34. If the loan moves to stage 2, lifetime ECL is CAD 12,938.40. Suppose lifetime PD was 1.2% at origination and is 3.9% now: the ratio is 3.25 and the increase is 2.7 percentage points, so with illustrative thresholds of 3.0 times and 1.0 percentage point the loan moves to stage 2.

Scenarios scale the marginal PDs by illustrative factors: base 1.0, upside 0.8, downside 1.4, severe downside 2.0. Lifetime ECLs are 12,938.40, 10,350.72, 18,113.76 and 25,876.80. With illustrative weights 50%, 10%, 30% and 10%, weighted ECL = 6,469.20 + 1,035.07 + 5,434.13 + 2,587.68 = CAD 15,526.08.

A stage 3 loan with EAD CAD 600,000 and LGD 45% has ECL = CAD 270,000.

## Parameters

The calibrated parameters are the SICR thresholds, the notch and watch list triggers, probation periods, scenario weights and PD scalars, forecast horizon, behavioural conversion factors and the amount of each overlay. Current values are in the *IFRS 9 Expected Credit Loss Calculation: Parameter Schedule*. Overlay approval limits are in the *Credit Risk Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Retail Credit Risk owns the method, with the Head of Wholesale Credit Risk owning wholesale inputs. Model Risk Management validates PD, LGD and EAD models and the scenario translation annually. The quarterly run, the reconciliation to Ledgerline and the overlay approval follow *Quarterly Expected Credit Loss Run and Overlay Approval*. Scenario weights go to the Enterprise Risk Committee each quarter.

## Regulatory basis

IFRS 9 sets the staging model and the requirement for unbiased, probability-weighted, forward-looking estimates. OSFI's guideline on IFRS 9 for deposit-taking institutions sets expectations for governance, SICR and overlays. This document is not regulatory or accounting guidance.

## Related documents

*Quarterly Expected Credit Loss Run and Overlay Approval*, *Macroeconomic Scenario Generation*, *Borrower Risk Rating and PD Master Scale*, *Accounting Policy Manual*.
