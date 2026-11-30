---
title: "Intraday Liquidity Monitoring: Parameter Schedule"
id: intraday-liquidity-monitoring-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Treasury Operations"
version: "1.3"
effective: 2026-10-01
review: 2027-04-01
summary: "Current intraday usage limit, alert levels, collateral minimum and throughput targets, with a worked example."
systems: [treasury-ops, lynx-gateway]
policies: [liquidity-risk-policy]
refers_to: [intraday-liquidity-monitoring, liquidity-risk-policy-limits-schedule]
related: [intraday-liquidity-monitoring-status-report, alco-minutes-2026-09, treasury-quarterly-review-fy2026-q3, liquidity-risk-policy, treasury-treasury-operations-procedure]
---

# Intraday Liquidity Monitoring: Parameter Schedule

## Purpose

This schedule holds the calibrated values used with the *Intraday Liquidity Monitoring* methodology. The usage limit, the early-warning level and the collateral minimum are also recorded in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*, which is the source of record for them. The operational alert and the throughput targets are set here.

## Parameter table

| Parameter | Current value | Effective | Previous value | Approved by | Rationale |
|---|---|---|---|---|---|
| Peak daily intraday liquidity usage limit | CAD 38.5 billion | 2026-02-01 | CAD 36.0 billion | Risk Committee of the Board | Payment values have grown with client activity |
| Early-warning level | CAD 34 billion | 2026-02-01 | CAD 32.5 billion | Risk Committee of the Board | About 88% of the limit |
| Operational alert level | CAD 33 billion | 2026-10-01 | Not in force | ALCO | Made standard after the July 2026 early-warning event, so the duty manager has time to act |
| Collateral pre-positioned with the central bank, minimum | CAD 52 billion | 2026-02-01 | CAD 49 billion | Risk Committee of the Board | Keeps usage within the collateral capacity under stress |
| Throughput target by 12:00 ET | At least 40.5% of payment value | 2026-10-01 | 38% | Head of Treasury Operations | Releasing payments earlier reduces peak usage |
| Throughput target by 15:00 ET | At least 72.5% of payment value | 2026-10-01 | 70% | Head of Treasury Operations | As above |
| Throughput target by 17:00 ET | At least 94.5% of payment value | 2026-10-01 | 92% | Head of Treasury Operations | Limits late-day concentration |
| On-time settlement of time-specific obligations | At least 99.7% of value due | 2026-10-01 | 99.5% | Head of Treasury Operations | Failed obligations carry counterparty and reputational cost |

## What happens at each level

- At the operational alert level the Treasury Operations duty manager reviews pending large payments and the Lynx queue, and may ask business units to release payments earlier.
- At the early-warning level the duty manager escalates to the Head of Treasury Operations and the Head of Liquidity Management the same day.
- At the limit, the Head of Liquidity Management and the Group Treasurer are told immediately, and the Chief Financial Officer approves any additional collateral pre-positioning.
- A throughput shortfall at two consecutive checkpoints in a day is reported to the Head of Treasury Operations; three days of shortfall in a month is reported to ALCO with the monthly peak report by payment system.

## Review triggers

The schedule is reviewed early if peak usage exceeds the early-warning level on more than two days in a quarter, if Payments Canada changes the Lynx settlement timetable, or when the monitoring programme moves to the ten-minute refresh and real-time alerts. The limit and early-warning level need Risk Committee of the Board approval. The alert level and throughput targets need the approval of ALCO and the Head of Treasury Operations respectively.

## Worked example with current values

On a busy day, payment values on both sides run 10% above the illustrative day in the methodology. The deepest net position is 1.1 × 32.0 = CAD 35.2 billion at the end of the 15:00 to 16:00 hour.

- 35.2 exceeds the operational alert level of CAD 33 billion, and also the early-warning level of CAD 34 billion, so the duty manager escalates to the Head of Treasury Operations and the Head of Liquidity Management.
- It is CAD 3.3 billion below the limit of CAD 38.5 billion, which is 91.4% of the limit. As a share of the CAD 52 billion minimum pre-positioned collateral, usage is 67.7%.
- Throughput by 12:00 is 43.6%, by 15:00 it is 75.4% and by 17:00 it is 96.9%, so all three throughput targets are met. The shortfall would not be reported to ALCO for throughput, but the early-warning event is reported in the monthly peak report.
