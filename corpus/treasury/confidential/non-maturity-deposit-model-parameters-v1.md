---
title: "Non-Maturity Deposit Replicating Portfolio: Parameter Schedule (superseded)"
id: non-maturity-deposit-model-parameters-v1
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Asset-Liability Management"
version: "2.3"
effective: 2025-10-01
review: 2026-04-01
summary: "Superseded version of the Non-Maturity Deposit Replicating Portfolio: Parameter Schedule, in force from 2025-10-01 until 2026-04-01."
systems: [keystone-alm, tidewater]
policies: [irrbb-policy, ftp-policy, model-risk-policy]
refers_to: [non-maturity-deposit-model-parameters, non-maturity-deposit-model, irrbb-policy-limits-schedule]
related: [non-maturity-deposit-model-parameters, ftp-policy, irrbb-policy, alco-minutes-2026-01]
superseded_by: non-maturity-deposit-model-parameters
---

# Non-Maturity Deposit Replicating Portfolio: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-10-01 until 2026-04-01. It was replaced by the *Non-Maturity Deposit Replicating Portfolio: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-04-01. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose

This schedule held the calibrated values for the *Non-Maturity Deposit Replicating Portfolio* methodology. The average life caps for chequing and savings are in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule* and are tighter than the supervisory caps; the model's results must stay inside them. Transfer pricing credits that depend on these weights are in the *Funds Transfer Pricing Methodology: Parameter Schedule*.

## Volatility and core share parameters

| Parameter | Value | Effective | Approved by |
|---|---|---|---|
| Confidence multiplier k | 1.65 | 2025-10-01 | ALCO |
| Holding horizon h | 3 months | 2025-10-01 | ALCO |
| Core share cap, retail chequing | 74.0% | 2025-10-01 | ALCO |
| Core share cap, retail savings | 55.0% | 2025-10-01 | ALCO |
| Core share cap, high-interest savings | 42.0% | 2025-10-01 | ALCO |
| Core share cap, business operating accounts | 60.0% | 2025-10-01 | ALCO |

The statistical core share is used unless it exceeds the segment cap, in which case the cap applies. The supervisory caps still apply on top.

## Deposit betas

| Segment | Rising-rate beta | Falling-rate beta | Effective |
|---|---|---|---|
| Retail chequing | 0.06 | 0.04 | 2025-10-01 |
| Retail savings | 0.28 | 0.22 | 2025-10-01 |
| High-interest savings | 0.60 | 0.55 | 2025-10-01 |
| Business operating accounts | 0.10 | 0.08 | 2025-10-01 |

## Replicating tranche weights for the core balance

| Segment | 1 month | 12 months | 36 months | 60 months |
|---|---|---|---|---|
| Retail chequing | 12% | 18% | 35% | 35% |
| Retail savings | 30% | 40% | 30% | 0% |
| High-interest savings | 45% | 40% | 15% | 0% |


## Review triggers

Parameters are reviewed at least annually, and early when margin stability in the quarterly backtest falls outside its tolerance, when the policy rate changes by 150 basis points or more in six months, when a segment's balances move by more than 8% in a quarter beyond the seasonal pattern, or when Model Risk Management raises a high-rated validation finding. ALCO approves changes after validation.
