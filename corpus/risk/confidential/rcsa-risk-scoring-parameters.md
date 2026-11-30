---
title: "Risk and Control Self-Assessment Scoring: Parameter Schedule"
id: rcsa-risk-scoring-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Operational Risk"
version: "3.0"
effective: 2026-03-02
review: 2027-03-02
summary: "Current impact and likelihood bands, control factors, residual rating bands and top-risk indicator thresholds for the risk and control self-assessment."
systems: [oprisk-grc]
refers_to: [rcsa-risk-scoring]
related: [rcsa-risk-scoring, operational-risk-framework-limits-schedule, orc-minutes-2026-05, sop-rcsa-cycle]
---

# Risk and Control Self-Assessment Scoring: Parameter Schedule

## Purpose

This schedule holds the calibrated values read by Bulwark for the *Risk and Control Self-Assessment Scoring* methodology. It is confidential because the bands and thresholds show how the bank ranks and escalates operational risk. Indicators for key control test failures, overdue issues, overdue self-assessments and critical team turnover, and the event reporting thresholds, are in the *Operational Risk Management Framework: Limits and Delegated Authorities Schedule* and are not repeated here. The financial impact bands below are aligned to the reporting thresholds in that schedule.

## Impact scale (financial dimension)

| Score | Net loss, actual or estimated |
|---|---|
| 1 | Below CAD 0.45 million |
| 2 | CAD 0.45 million to below CAD 1.6 million |
| 3 | CAD 1.6 million to below CAD 12 million |
| 4 | CAD 12 million to below CAD 45 million |
| 5 | CAD 45 million or more |

## Likelihood scale

| Score | Probability of occurring within 12 months |
|---|---|
| 1 | Below 2% |
| 2 | 2% to below 10% |
| 3 | 10% to below 30% |
| 4 | 30% to below 60% |
| 5 | 60% or more |

## Control factors and residual bands

| Control rating | Factor | Previous factor |
|---|---|---|
| Effective | 0.35 | 0.40 |
| Partially effective | 0.65 | 0.70 |
| Ineffective | 1.00 | 1.00 |

| Residual rating | Residual score |
|---|---|
| Low | Below 4.5 |
| Medium | 4.5 to below 9.0 |
| High | 9.0 to below 16.0 |
| Critical | 16.0 or more |

Residual ratings of Low, Medium, High and Critical correspond to the acceptance authorities in the operational risk limits schedule.

## Top-risk indicator thresholds

| Indicator | Amber | Red |
|---|---|---|
| Phishing simulation click rate | 3.2% | 5.6% |
| Failed trades as a share of trades settled | 0.45% | 0.95% |
| Unreconciled breaks older than 5 business days | 38 breaks | 85 breaks |
| Privileged access recertifications overdue | 3.5% | 7.0% |

An indicator that is amber for 4 consecutive month ends is treated as red.

## Rationale

The Operational Risk Committee approved the changes on 2026-02-24. Control factors were lowered because back-testing against realized loss events found that residual scores overstated the loss experience for well-tested controls, and the High band starts at 9.0 so that a partially effective control on a severe-but-likely risk (for example likelihood 3 and impact 5) lands in High. Indicator thresholds for the four top risks were set from the 24-month distribution of each indicator, with amber at about the 75th percentile and red at about the 95th.

## Review triggers

The schedule is reviewed each year before the RCSA cycle opens. It is reopened when the residual rating distribution moves by more than 10 percentage points in a band between cycles, when two events occur at an impact higher than the risk's score, or when an indicator is red for 2 consecutive months without an event.

## Worked example

Current values. A trade confirmation risk has likelihood 4 and impact 4. The inherent score is 16. Testing shows controls are Partially effective, so residual = 16 × 0.65 = 10.4, which is High (9.0 to below 16.0).

A cyber risk has likelihood 4 and impact 5 and its controls are Effective, so residual = 20 × 0.35 = 7.0, which is Medium. A loss of CAD 14.2 million on the event would score an impact of 4.

The phishing click rate was 3.5% in each of the last four month ends. It is Amber (3.2% to below 5.6%) each month, and after the fourth month it is treated as Red.
