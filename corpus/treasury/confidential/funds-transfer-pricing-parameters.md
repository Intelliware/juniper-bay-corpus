---
title: "Funds Transfer Pricing Methodology: Parameter Schedule"
id: funds-transfer-pricing-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Funds Transfer Pricing"
version: "3.2"
effective: 2026-05-19
review: 2027-05-19
summary: "Current term liquidity premium curve, HQLA carry cost, contingent liquidity charge rates, option costs and securitization advantage, with a worked example."
systems: [keystone-alm, anchor]
policies: [ftp-policy]
refers_to: [funds-transfer-pricing, ftp-policy]
related: [alco-minutes-2026-01, alco-minutes-2026-05, treasury-quarterly-review-fy2026-q1, non-maturity-deposit-model-parameters, liquidity-risk-policy-limits-schedule]
---

# Funds Transfer Pricing Methodology: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Funds Transfer Pricing Methodology*. ALCO approves the term liquidity premium curve every quarter; this version includes the May 2026 change to the 5-year point. The replicating portfolio weights that determine deposit credits are in the *Non-Maturity Deposit Replicating Portfolio: Parameter Schedule*.

## Term liquidity premium curve

| Tenor | Premium (basis points over CORRA OIS) | Effective | Previous value | Approved by |
|---|---|---|---|---|
| 3 months | 14 | 2026-01-20 | 13 | ALCO |
| 6 months | 24 | 2026-01-20 | 22 | ALCO |
| 1 year | 38 | 2026-01-20 | 35 | ALCO |
| 2 years | 54 | 2026-01-20 | 51 | ALCO |
| 3 years | 71 | 2026-01-20 | 66 | ALCO |
| 5 years | 101 | 2026-05-19 | 94 | ALCO |
| 7 years | 118 | 2026-05-19 | 112 | ALCO |
| 10 years | 139 | 2026-05-19 | 133 | ALCO |

The 5-year point was raised from 94 to 101 basis points after the Head of FTP compared the curve with competitor deposit pricing. The Group Head, Personal Banking raised the effect on fixed-rate mortgage pricing, so ALCO agreed a one-quarter delay before the new premium applied to new mortgage pricing; the Retail Pricing Committee was informed. The 7-year and 10-year points were raised with it to keep the curve smooth.

## Charges, costs and credits

| Parameter | Current value | Effective | Previous value | Approved by |
|---|---|---|---|---|
| HQLA carry cost | 62 basis points a year | 2026-02-02 | 58 basis points | ALCO |
| Contingent liquidity charge, undrawn retail commitments (5% run-off) | 3.1 basis points a year | 2026-02-02 | 2.9 basis points | ALCO |
| Contingent liquidity charge, undrawn corporate credit facilities (10% run-off) | 6.2 basis points a year | 2026-02-02 | 5.8 basis points | ALCO |
| Contingent liquidity charge, corporate liquidity facilities (30% run-off) | 18.6 basis points a year | 2026-02-02 | 17.4 basis points | ALCO |
| Contingent liquidity charge, facilities to financial institutions (40% run-off) | 24.8 basis points a year | 2026-02-02 | 23.2 basis points | ALCO |
| Option cost, 5-year fixed-rate mortgage | 7.5 basis points | 2026-05-19 | 6.5 basis points | ALCO |
| Option cost, 3-year fixed-rate mortgage | 5.5 basis points | 2026-05-19 | 5.0 basis points | ALCO |
| Option cost, 1 to 2-year fixed-rate mortgage | 3.5 basis points | 2026-05-19 | 3.5 basis points | ALCO |
| Option cost, home equity line of credit | 4.0 basis points | 2026-05-19 | 4.0 basis points | ALCO |
| Securitization funding advantage, insured mortgages | 24 basis points off the premium | 2026-02-02 | 22 basis points | ALCO |

The option cost on the 5-year mortgage rose with the base prepayment rate approved in May 2026; see the *Mortgage Prepayment Behavioural Model: Parameter Schedule*. Contingent liquidity charges are the public LCR run-off rate multiplied by the HQLA carry cost.

## Review triggers

The premium curve is reviewed quarterly. It is reviewed earlier if the bank's marginal 5-year senior funding spread moves by more than 15 basis points from the curve, or if ALCO changes the term funding plan. The HQLA carry cost and CLC rates are recalibrated at least annually, and the option costs whenever the prepayment model is recalibrated. Changes to the premium curve that affect retail products are shared with the Retail Pricing Committee.

## Worked example with current values

A 5-year fixed-rate uninsured mortgage has a principal-weighted average life of 4.7254 years. The base rate at that tenor is 2.96%.

- Premium: between the 3-year point (71) and the 5-year point (101), the premium at 4.7254 years is 71 + (1.7254 / 2) × 30 = 96.9 basis points.
- Option cost: 7.5 basis points.
- FTP rate = 2.9600% + 0.9688% + 0.0750% = 4.0038%.
- For an insured mortgage of the same term funded through securitization, the premium is reduced by 24 basis points to 72.9, so the FTP rate is 2.9600% + 0.7288% + 0.0750% = 3.7638%.

For a CAD 250,000,000 undrawn corporate liquidity facility, the contingent liquidity charge is 250,000,000 × 18.6 / 10,000 = CAD 465,000 a year.
