---
title: "Regulatory Compliance Risk Assessment Scoring: Parameter Schedule"
id: compliance-risk-assessment-parameters
division: compliance
classification: "confidential:compliance"
doc_type: parameter-schedule
owner: "Chief Compliance Officer"
version: "2.3"
effective: 2026-05-04
review: 2027-05-04
summary: "Current residual multipliers, rating bands, testing frequency matrix and unit rating rules for regulatory compliance risk assessment."
systems: [oprisk-grc]
refers_to: [compliance-risk-assessment]
related: [compliance-risk-assessment, compliance-quarterly-review-fy2026-q4, compliance-strategy-fy2027, regulatory-compliance-mgmt]
---

# Regulatory Compliance Risk Assessment Scoring: Parameter Schedule

## Purpose

This schedule holds the calibrated values read by Bulwark for the *Regulatory Compliance Risk Assessment Scoring* methodology. It is confidential because the bands and testing frequencies show where the bank concentrates, and where it relaxes, its compliance testing. The Chief Compliance Officer approved this version on 2026-05-04.

## Residual multipliers

| Control rating | Residual multiplier | Previous multiplier |
|---|---|---|
| Effective | 0.30 | 0.35 |
| Largely effective | 0.55 | 0.60 |
| Partially effective | 0.80 | 0.80 |
| Ineffective | 1.00 | 1.00 |

## Rating bands

| Residual rating | Residual score | Previous boundaries |
|---|---|---|
| Low | Below 4.5 | Below 4.0 |
| Medium | 4.5 to below 9.5 | 4.0 to below 9.0 |
| High | 9.5 to below 15.0 | 9.0 to below 15.0 |
| Very high | 15.0 or more | 15.0 or more |

## Testing frequency matrix

Months between tests. An inherent score of 15 or more is an inherent-high requirement.

| Residual rating | Inherent score below 15 | Inherent score 15 or more |
|---|---|---|
| Very high | 3 months | 3 months |
| High | 6 months | 4 months |
| Medium | 12 months | 9 months |
| Low | 24 months | 18 months |

A requirement with an Ineffective control is retested within 90 days of remediation. A requirement that has had a regulatory finding is tested again within 6 months, whatever its rating.

## Unit rating rules

| Rule | Current value |
|---|---|
| Any Very high requirement | Raises the unit rating to at least High |
| Three or more High requirements in a unit rated Medium | Raises the unit rating to High |
| Unit rating review by the Chief Compliance Officer | Every High and Very high unit each quarter |

## Rationale

The Chief Compliance Officer lowered the multipliers for the Effective and Largely effective ratings after a review of testing results showed that controls rated Effective failed in fewer than 3% of tests, and raised the Low and Medium boundaries by 0.5 so the Low band keeps its meaning. The shorter testing interval for inherent-high requirements follows the supervisory focus on the periodic review backlog and anti-money laundering reporting.

## Review triggers

The schedule is reviewed each year with the compliance plan. It is reopened when more than 10% of Effective-rated controls fail a test in a year, when a regulator changes its expectations, when the number of overdue tests exceeds the plan for two consecutive quarters, or when a new regulation adds more than 20 requirements to the inventory.

## Worked example

Current values. A unit owns a requirement with impact 4 and likelihood 4 (inherent 16), whose control is Effective by design but Partially effective in operation, so the control rating is Partially effective. A second requirement has impact 4 and likelihood 3 (inherent 12) and a Largely effective control.

1. Residual for the first = 16 × 0.80 = 12.8, which is High (9.5 to below 15.0). Inherent 16 is 15 or more, so it is tested every 4 months.
2. Residual for the second = 12 × 0.55 = 6.6, which is Medium. Inherent is below 15, so it is tested every 12 months.
3. Unit score = (16 × 12.8 + 12 × 6.6) / 28 = 284 / 28 = 10.1, which is High.
