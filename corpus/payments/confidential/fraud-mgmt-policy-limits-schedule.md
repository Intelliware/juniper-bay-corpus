---
title: "Fraud Risk Management Policy: Limits and Delegated Authorities Schedule"
id: fraud-mgmt-policy-limits-schedule
division: payments
classification: "confidential:payments"
doc_type: limits-schedule
owner: "Chief Risk Officer"
version: "3.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Confidential fraud loss appetite, client reimbursement authorities, case timeliness and model monitoring triggers under the Fraud Risk Management Policy."
systems: [beacon, current, switchyard, portside, gull]
policies: [fraud-mgmt-policy]
related: [fraud-mgmt-policy, fraud-model-refresh-status-report, payments-fraud-operations-overview, debit-card-pricing-and-parameters]
---

# Fraud Risk Management Policy: Limits and Delegated Authorities Schedule

## Purpose

This schedule holds the numeric limits and delegated authorities that the *Fraud Risk Management Policy* refers to. The Chief Risk Officer approves it. Review and hold thresholds for individual wires and payments are in *Payments Fraud Detection Rules and Thresholds* and follow the quarterly Fraud Rules Committee cycle; they are not repeated here.

## Fraud loss appetite

| Measure | Value |
|---|---|
| Annual fraud loss appetite, Payments | CAD 11.3 million |
| Early-warning trigger | 80 percent of appetite consumed in a fiscal year |
| Action at trigger | Head of Fraud Operations reports to the Payments Risk Committee with additional controls |

Fraud losses are measured net of recoveries and include client reimbursements. The quarterly reviews report the loss rate in basis points of payment value alongside this figure.

## Client reimbursement and goodwill authority

| Role | Authority per case |
|---|---|
| Fraud Operations analyst | CAD 1,350 |
| Fraud Operations team lead | CAD 8,250 |
| Head of Fraud Operations | CAD 40,000 |
| Chief Risk Officer | Above CAD 40,000 |

Reimbursement decisions follow the liability principles in the Fraud Risk Management Policy and *Financial Consumer Protection Framework* requirements for retail clients. Each decision is recorded in the Beacon case with the approver's role.

## Case timeliness

- An investigation is concluded within 45 calendar days.
- The affected client receives a written update within 10 business days of the report.
- A case that reaches 45 days is reviewed by the Head of Fraud Operations.

## Model monitoring triggers

| Measure | Trigger | Action |
|---|---|---|
| Population stability index of a production model | Above 0.18 | Model owner investigates and reports to the Fraud Rules Committee |
| Population stability index | Above 0.25 | Rollback to the previous model version is considered within 5 business days |

Model changes also follow the *Model Risk Management Policy*.

## Emergency rule and limit changes

During an active attack the Head of Fraud Operations may tighten rules or limits for up to 5 business days without the Fraud Rules Committee. Changes beyond 5 business days need the Committee and, for thresholds, the approval of the Chief Risk Officer.
