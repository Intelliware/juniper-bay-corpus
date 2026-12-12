---
title: "Non-Maturity Deposit Replicating Portfolio: Parameter Schedule"
id: non-maturity-deposit-model-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Asset-Liability Management"
version: "2.4"
effective: 2026-04-01
review: 2027-04-01
summary: "Current core share caps, betas, volatility parameters and replicating tranche weights for non-maturity deposits, with a worked example."
systems: [keystone-alm, tidewater]
policies: [irrbb-policy, ftp-policy, model-risk-policy]
refers_to: [non-maturity-deposit-model, irrbb-policy-limits-schedule]
related: [funds-transfer-pricing-parameters, ftp-policy, irrbb-policy, alco-minutes-2026-01]
supersedes: [non-maturity-deposit-model-parameters-v1]
---

# Non-Maturity Deposit Replicating Portfolio: Parameter Schedule

## Purpose

This schedule holds the calibrated values for the *Non-Maturity Deposit Replicating Portfolio* methodology. The average life caps for chequing and savings are in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule* and are tighter than the supervisory caps; the model's results must stay inside them. Transfer pricing credits that depend on these weights are in the *Funds Transfer Pricing Methodology: Parameter Schedule*.

## Volatility and core share parameters

| Parameter | Current value | Effective | Previous value | Approved by |
|---|---|---|---|---|
| Confidence multiplier k | 1.75 | 2026-04-01 | 1.65 | ALCO |
| Holding horizon h | 4 months | 2026-04-01 | 3 months | ALCO |
| Core share cap, retail chequing | 76.5% | 2026-04-01 | 74.0% | ALCO |
| Core share cap, retail savings | 58.0% | 2026-04-01 | 55.0% | ALCO |
| Core share cap, high-interest savings | 44.5% | 2026-04-01 | 42.0% | ALCO |
| Core share cap, business operating accounts | 62.5% | 2026-04-01 | 60.0% | ALCO |

The statistical core share is used unless it exceeds the segment cap, in which case the cap applies. The supervisory caps still apply on top. Rationale: the higher multiplier and longer horizon reflect the larger balance swings seen in the 2025 rate cycle, while the higher caps recognise that stable core balances were larger than the earlier calibration assumed.

## Deposit betas

| Segment | Rising-rate beta | Falling-rate beta | Effective | Previous (rising / falling) |
|---|---|---|---|---|
| Retail chequing | 0.07 | 0.05 | 2026-04-01 | 0.06 / 0.04 |
| Retail savings | 0.31 | 0.24 | 2026-04-01 | 0.28 / 0.22 |
| High-interest savings | 0.64 | 0.58 | 2026-04-01 | 0.60 / 0.55 |
| Business operating accounts | 0.12 | 0.09 | 2026-04-01 | 0.10 / 0.08 |

## Replicating tranche weights for the core balance

| Segment | 1 month | 12 months | 36 months | 60 months |
|---|---|---|---|---|
| Retail chequing | 10% | 15% | 35% | 40% |
| Retail savings | 30% | 40% | 30% | 0% |
| High-interest savings | 45% | 40% | 15% | 0% |

Weights were approved by ALCO on 2026-04-01. The previous chequing weights were 12%, 18%, 35% and 35%, and the model's average maturity for the core balance was 3.0 years.

## Review triggers

Parameters are reviewed at least annually, and early when margin stability in the quarterly backtest falls outside its tolerance, when the policy rate changes by 150 basis points or more in six months, when a segment's balances move by more than 8% in a quarter beyond the seasonal pattern, or when Model Risk Management raises a high-rated validation finding. ALCO approves changes after validation.

## Worked example with current values

Using the chequing segment balances from the methodology (average CAD 1,080 million, standard deviation CAD 100.84 million):

- Core balance = 1,080 − 1.75 × 100.84 × √4 = CAD 727.1 million, a core share of 67.3%. This is below the chequing cap of 76.5% and below the 90% supervisory cap, so 67.3% applies.
- Core yield with the current chequing weights and the methodology's illustrative moving-average swap yields of 2.25%, 2.48%, 2.69% and 2.86% is 0.10 × 2.25 + 0.15 × 2.48 + 0.35 × 2.69 + 0.40 × 2.86 = 2.6825%. Core average maturity is (0.10 × 1 + 0.15 × 12 + 0.35 × 36 + 0.40 × 60) / 12 = 3.21 years.
- Portfolio yield = 0.6732 × 2.6825% + 0.3268 × 2.25% = 2.5412%. With an illustrative deposit rate of 0.35%, the margin is 219.1 basis points.
- Average life of the whole segment = 0.6732 × 3.21 + 0.3268 / 12 = 2.19 years, inside the 4.8-year chequing average life cap.
- If the policy rate rises 200 basis points, the chequing deposit rate rises by 0.07 × 200 = 14 basis points.
