---
title: "Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule"
id: transaction-monitoring-scoring-parameters
division: compliance
classification: "confidential:compliance"
doc_type: parameter-schedule
owner: "Chief Anti-Money Laundering Officer"
version: "3.4"
effective: 2026-06-01
review: 2027-06-01
summary: "Current scenario base scores, severity bands, uplifts, alert priority bands, decision-time target and productivity ranges for Undertow alert scoring."
systems: [undertow, tributary]
refers_to: [transaction-monitoring-scoring]
related: [transaction-monitoring-scoring, aml-atf-policy-limits-schedule, aml-committee-minutes-2026-05, sop-tm-threshold-tuning]
supersedes: [transaction-monitoring-scoring-parameters-v1]
---

# Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule

## Purpose

This schedule holds the calibrated values read by Undertow for alert scoring under the *Transaction Monitoring Scenarios and Alert Scoring* methodology. It is confidential because knowing the scoring would help someone shape activity to stay below the review bands. The scenario thresholds (the structuring, rapid movement, wire velocity, higher-risk jurisdiction and dormant account triggers) and the rule for changing them are in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule* and are not repeated here. The AML/ATF Oversight Committee approved this schedule at its May 2026 meeting, alongside the lowered structuring threshold.

## Base scores

| Scenario | Base score |
|---|---|
| Structuring of cash deposits | 36 |
| Rapid movement of funds | 32 |
| Higher-risk jurisdiction exposure | 28 |
| International wire velocity | 22 |
| Dormant account reactivation | 18 |

## Severity multipliers

The ratio r is the observed measure divided by the scenario threshold.

| Ratio of measure to threshold | Severity multiplier |
|---|---|
| Below 1.25 | 1.00 |
| 1.25 to below 2.0 | 1.25 |
| 2.0 or more | 1.50 |

## Uplifts, priority bands and targets

| Parameter | Current value | Previous value |
|---|---|---|
| Uplift, client rated high | +22% | +20% |
| Uplift, politically exposed person or head of an international organization | +28% | +25% |
| Network uplift, link to a suspicious transaction report subject | +12 points | +10 |
| Priority: auto-close | Score below 35 | Below 40 |
| Priority: Level 1 review | 35 to 64 | 40 to 69 |
| Priority: Level 2 review and case | 65 or above | 70 or above |
| Quality assurance sample of auto-closed alerts | 4.5% a month | 5% |
| Level 1 review target | 10 business days | 10 business days |
| Internal decision-time target from alert creation to grounds-to-suspect decision | 30 calendar days | 30 calendar days |
| Alert-to-case productivity range | 11% to 23% | 10% to 25% |
| Case-to-STR productivity range | 27% to 46% | 20% to 50% |

The uplift for the client risk rating and the uplift for politically exposed persons do not stack; the larger applies. The 30-day target is a measure of timeliness and does not delay a decision once grounds to suspect exist.

## Rationale

The score bands moved down by five points when the structuring threshold was lowered, because the same scores now represent less unusual activity and the committee wanted the extra alerts to reach Level 1 rather than be auto-closed. The uplifts increased after tuning showed that alerts on high-risk and PEP clients converted to cases at about twice the rate of the rest. The productivity ranges narrowed to match two years of actual results.

## Review triggers

The schedule is reviewed with the annual tuning exercise. It is reopened when the alert-to-case rate is outside its range for two consecutive quarters, when the Level 1 queue exceeds its target for a month, when a new scenario is added, or when FINTRAC feedback criticises report quality.

## Worked example

Current values and the thresholds in the limits schedule (structuring: CAD 8,570 over 4 consecutive business days; rapid movement: debits equal to 87 percent of a credit within 52 hours). A client rated high has deposited CAD 13,700 in cash over 4 business days and moved CAD 38,000 out of a CAD 40,000 credit within 40 hours.

1. Structuring: r = 13,700 / 8,570 = 1.60, severity 1.25. Points = 36 × 1.25 = 45.0.
2. Rapid movement: 38,000 / 40,000 = 95%, and r = 95 / 87 = 1.09, severity 1.00. Points = 32 × 1.00 = 32.0.
3. Score = (45.0 + 32.0) × 1.22 = 93.9. With no network link, N = 0. The alert goes to Level 2 review and case.

A medium-risk client reactivates a dormant account and moves 1.4 times the profile amount: r = 1.4, severity 1.25, points = 18 × 1.25 = 22.5, and the score is 22.5, below 35. The alert is auto-closed and enters the monthly 4.5% quality assurance sample.
