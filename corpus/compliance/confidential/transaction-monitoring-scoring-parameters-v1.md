---
title: "Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule (superseded)"
id: transaction-monitoring-scoring-parameters-v1
division: compliance
classification: confidential:compliance
doc_type: parameter-schedule
owner: "Chief Anti-Money Laundering Officer"
version: "3.3"
effective: 2025-09-15
review: 2026-06-01
summary: "Superseded version of the Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule, in force from 2025-09-15 until 2026-06-01."
systems: [undertow, tributary]
refers_to: [transaction-monitoring-scoring-parameters, transaction-monitoring-scoring]
related: [transaction-monitoring-scoring-parameters, transaction-monitoring-scoring, aml-atf-policy-limits-schedule, aml-committee-minutes-2026-05]
superseded_by: transaction-monitoring-scoring-parameters
---

# Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule (superseded)

**Superseded.** This version applied from 2025-09-15 until 2026-06-01. It was replaced by the *Transaction Monitoring Scenarios and Alert Scoring: Parameter Schedule*, which holds the values in force now. Use the current schedule for any calculation, quote or decision made from 2026-06-01. This version is kept for the record: it explains the values behind decisions made while it applied, for example when a file is reviewed or a past calculation is checked.

## Purpose

This schedule held the calibrated values read by Undertow for alert scoring under the *Transaction Monitoring Scenarios and Alert Scoring* methodology. It is confidential because knowing the scoring would help someone shape activity to stay below the review bands. The scenario thresholds (the structuring, rapid movement, wire velocity, higher-risk jurisdiction and dormant account triggers) and the rule for changing them are in the *Enterprise AML/ATF and Sanctions Policy: Limits and Delegated Authorities Schedule* and are not repeated here. The AML/ATF Oversight Committee approved this schedule at its May 2026 meeting, alongside the lowered structuring threshold.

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

| Parameter | Value |
|---|---|
| Uplift, client rated high | +20% |
| Uplift, politically exposed person or head of an international organization | +25% |
| Network uplift, link to a suspicious transaction report subject | +10 points |
| Priority: auto-close | Below 40 |
| Priority: Level 1 review | 40 to 69 |
| Priority: Level 2 review and case | 70 or above |
| Quality assurance sample of auto-closed alerts | 5% a month |
| Level 1 review target | 10 business days |
| Internal decision-time target from alert creation to grounds-to-suspect decision | 30 calendar days |
| Alert-to-case productivity range | 10% to 25% |
| Case-to-STR productivity range | 20% to 50% |

The uplift for the client risk rating and the uplift for politically exposed persons do not stack; the larger applies. The 30-day target is a measure of timeliness and does not delay a decision once grounds to suspect exist.

## Review triggers

The schedule is reviewed with the annual tuning exercise. It is reopened when the alert-to-case rate is outside its range for two consecutive quarters, when the Level 1 queue exceeds its target for a month, when a new scenario is added, or when FINTRAC feedback criticises report quality.
