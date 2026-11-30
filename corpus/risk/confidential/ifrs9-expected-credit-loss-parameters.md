---
title: "IFRS 9 Expected Credit Loss Calculation: Parameter Schedule"
id: ifrs9-expected-credit-loss-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Retail Credit Risk"
version: "4.0"
effective: 2026-08-03
review: 2027-08-03
summary: "Current SICR thresholds, scenario weights and PD scalars, behavioural conversion factors, probation periods and overlay amounts for the IFRS 9 expected credit loss calculation."
systems: [ifrs9-engine, riskrate, tributary]
refers_to: [ifrs9-expected-credit-loss]
related: [ifrs9-expected-credit-loss, risk-rating-master-scale-parameters, credit-risk-policy-limits-schedule, erc-minutes-2026-09]
---

# IFRS 9 Expected Credit Loss Calculation: Parameter Schedule

## Purpose

This schedule holds the calibrated values read by Provision in the quarterly expected credit loss run. It is confidential because the scenario weights, thresholds and overlays reveal the bank's view of its own credit outlook before disclosure. The *IFRS 9 Expected Credit Loss Calculation* explains how each value is used. Overlay approval authorities are in the *Credit Risk Policy: Limits and Delegated Authorities Schedule*.

## Parameters

| Parameter | Current value | Previous value | Effective | Approved by |
|---|---|---|---|---|
| SICR, retail: relative lifetime PD ratio | 2.6 times origination | 3.0 times | 2026-08-03 | Enterprise Risk Committee |
| SICR, retail: absolute lifetime PD increase | 0.55 percentage points | 0.75 | 2026-08-03 | Enterprise Risk Committee |
| SICR, wholesale: notch downgrade since origination | 3 notches | 3 notches | 2026-08-03 | Enterprise Risk Committee |
| SICR, wholesale: downgrade if origination notch is 13 or weaker | 2 notches | Not set | 2026-08-03 | Enterprise Risk Committee |
| Probation, stage 2 to stage 1 | 6 consecutive months | 3 months | 2026-08-03 | Enterprise Risk Committee |
| Probation, stage 3 to stage 2 | 12 consecutive months | 12 months | 2026-08-03 | Enterprise Risk Committee |
| Explicit forecast horizon | 12 quarters | 12 quarters | 2026-08-03 | Enterprise Risk Committee |
| Reversion to long-run average | Linear over 8 quarters | 6 quarters | 2026-08-03 | Enterprise Risk Committee |
| Behavioural CCF, credit cards undrawn | 63% | 58% | 2026-08-03 | Model Risk Committee |
| Behavioural CCF, home equity lines undrawn | 41% | 41% | 2026-08-03 | Model Risk Committee |

The 30-days-past-due backstop and the 90-days default definition follow IFRS 9 and OSFI and are not parameters.

## Scenario weights and PD scalars

Weights and scalars were approved by the Enterprise Risk Committee for the FY2026 Q4 run. The scalar multiplies the base marginal PDs; LGD paths move separately through house price and collateral values.

| Scenario | Weight | PD scalar |
|---|---|---|
| Base | 52% | 1.00 |
| Upside | 11% | 0.82 |
| Downside | 29% | 1.46 |
| Severe downside | 8% | 2.35 |

Previous weights were 55%, 10%, 27% and 8%. The downside weight rose after the committee judged that tariff and renewal-payment risks were still skewed down.

## Management overlays at FY2026 year end

| Overlay | Amount | Release trigger |
|---|---|---|
| Tariff and trade uncertainty | CAD 96.4 million | Two quarters of stable tariff policy and export order data |
| Mortgage renewal payment shock | CAD 61.2 million | Renewal cohort delinquency below the pre-2022 average for two quarters |
| Commercial real estate valuations | CAD 38.7 million | Completion of the revaluation of office and retail collateral |
| Total | CAD 196.3 million | |

Each overlay is quantified by Retail or Wholesale Credit Risk, reviewed by Model Risk Management and approved under the delegated authorities in the credit schedule.

## Review triggers

Weights are reviewed every quarter. Thresholds are reviewed annually or when the stage 2 balance share moves by more than 2 percentage points in a quarter without a macroeconomic cause. An overlay is reviewed when its release trigger is met or after two quarters, whichever is earlier.

## Worked example

Current values. A wholesale loan in stage 2 has a lifetime of three years, marginal PDs of 1.2%, 1.6% and 1.9%, LGD 38%, EIR 5.5% and expected EADs of CAD 1,200,000, 900,000 and 600,000.

| Scenario | Lifetime ECL (CAD) | Weight | Contribution (CAD) |
|---|---|---|---|
| Base (scalar 1.00) | 13,792.25 | 52% | 7,171.97 |
| Upside (0.82) | 11,309.65 | 11% | 1,244.06 |
| Downside (1.46) | 20,136.69 | 29% | 5,839.64 |
| Severe downside (2.35) | 32,411.79 | 8% | 2,592.94 |

Weighted ECL is CAD 16,848.61. This is 22.2% above the base-only figure of CAD 13,792.25, because the weighted PD scalar is 1.2216.
