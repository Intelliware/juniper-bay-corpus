---
title: "Mortgage Prepayment Behavioural Model: Parameter Schedule"
id: mortgage-prepayment-model-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Asset-Liability Management"
version: "2.2"
effective: 2026-06-30
review: 2027-06-30
summary: "Current base prepayment rates, seasonal multipliers, incentive, ramp and burnout coefficients and early renewal share, with a worked example."
systems: [keystone-alm, mooring-servicing]
policies: [irrbb-policy, model-risk-policy]
refers_to: [mortgage-prepayment-model, irrbb-policy-limits-schedule]
related: [alco-minutes-2026-05, irrbb-policy, treasury-quarterly-review-fy2026-q1, model-risk-policy-limits-schedule]
---

# Mortgage Prepayment Behavioural Model: Parameter Schedule

## Purpose

This schedule lists the calibrated parameters of the *Mortgage Prepayment Behavioural Model*. ALCO approved the refreshed fixed-rate assumption in May 2026 on the validation of Model Risk Management, to apply from the June month-end. The annual floor on the conditional prepayment rate used in sensitivity measurement is held in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule* and applies on top of these values.

## Base conditional prepayment rates

| Product and term | Base CPR | Effective | Previous value | Approved by |
|---|---|---|---|---|
| Fixed rate, 5-year term | 8.1% | 2026-06-30 | 7.8% | ALCO |
| Fixed rate, 3-year term | 9.3% | 2026-06-30 | 9.0% | ALCO |
| Fixed rate, 1 to 2-year terms | 10.6% | 2026-06-30 | 10.2% | ALCO |
| Variable-rate mortgages | 12.4% | 2026-06-30 | 12.0% | ALCO |
| Home equity lines of credit, annual paydown | 19.0% | 2026-06-30 | 18.5% | ALCO |

The base rate for the 5-year fixed mortgage rose from 7.8% to 8.1% because observed prepayments in the first half of fiscal 2026 ran above the earlier assumption.

## Shape and sensitivity parameters

| Parameter | Current value | Previous value |
|---|---|---|
| Incentive coefficient gamma | 0.38 per percentage point | 0.35 |
| Cap on the incentive multiplier | 1.85 | 1.90 |
| Ramp for new loans | 15 months | 12 months |
| Burnout reduction phi | 0.18 | 0.20 |
| Burnout window | 30 months | 24 months |
| Early renewal share of maturing balances | 31.5% renew early | 28% |

All values in this table were approved by ALCO effective 2026-06-30.

Seasonal multipliers: January 0.92, February 0.97, March 1.04, April 1.10, May 1.14, June 1.12, July 1.05, August 1.01, September 1.05, October 0.99, November 0.91 and December 0.70. They average 1.00 across the year. The seasonal peak is 1.14 in May and the trough is 0.70 in December.

## Review triggers

The model is recalibrated at least annually and earlier when the cumulative difference between observed and projected prepayments exceeds 15% over any rolling six months, when the Bank of Canada moves its policy rate by 100 basis points or more within a quarter, when a prepayment charge rule changes, or when Model Risk Management raises a validation finding rated high. ALCO approves recalibrations. Mortgage product changes are shared with the Retail Pricing Committee.

## Worked example with current values

A cohort of 5-year fixed mortgages has a balance of CAD 800,000,000, is 40 months old, has a refinance incentive of 1.2 percentage points and has been in the money for 12 months. The projection month is May. Scheduled principal is CAD 2,600,000.

- Incentive = exp(0.38 × 1.2) = 1.5778, below the cap of 1.85. Ramp = 1. Burnout = 1 − 0.18 × 12 / 30 = 0.928.
- CPR = 8.1% × 1.14 × 1.5778 × 1 × 0.928 = 13.52%. SMM = 1 − (1 − 0.1352)^(1/12) = 1.203%.
- Prepayment = SMM × (800,000,000 − 2,600,000) = CAD 9,594,131, using the unrounded SMM of 1.20318%. The closing balance is CAD 787,805,869.

A second cohort in December with no incentive has CPR = 8.1% × 0.70 = 5.67%. That is below the policy floor of 7.5%, so the sensitivity run uses 7.5%, giving SMM = 0.6476%. On a balance of CAD 500,000,000 with scheduled principal of CAD 1,700,000, the sensitivity prepayment is CAD 3,226,860.
