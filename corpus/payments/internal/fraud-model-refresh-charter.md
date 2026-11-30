---
title: "Fraud Model Refresh: Programme Charter"
id: fraud-model-refresh-charter
division: payments
classification: internal
doc_type: programme-charter
owner: "President, Juniper Bay Payments"
version: "1.1"
effective: 2025-11-03
review: 2026-11-03
summary: "Charter for the Fraud Model Refresh programme: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [beacon, estuary, tributary, current, switchyard, portside]
policies: [fraud-mgmt-policy, model-risk-policy]
refers_to: [fraud-model-refresh-status-report]
related: [fraud-model-refresh-status-report, fraud-mgmt-policy, payments-fraud-operations-overview, payments-strategy-fy2027]
---

# Fraud Model Refresh: Programme Charter

## Problem

Beacon's fraud scoring relies heavily on hand-written rules built over many years, supported by older machine-learning models. The rules create many false alarms, which slow legitimate payments and take analysts' time, and they adapt slowly to new scams, especially on the Real-Time Rail where payments are final. Clients and the business want fewer interruptions and better detection at once.

## Objectives

1. Build and put into production a new family of fraud models for wires, Real-Time Rail payments and card authorizations.
2. Reduce false alarms for legitimate payments while improving detection of fraud and scams.
3. Keep every change under the *Model Risk Management Policy*, with independent validation before go-live.
4. Improve how rules and models work together, so that rules cover known patterns and models cover the rest.
5. Put monitoring in place for drift, stability and fairness, using the triggers in the *Fraud Risk Management Policy: Limits and Delegated Authorities Schedule*.
6. Give analysts better information in case queues so that decisions are faster and more consistent.

## Scope

In scope: data preparation in Tributary, model development and deployment in Estuary, integration with Beacon, Current and Switchyard, analyst queue changes, model monitoring and training. Out of scope: replacing Beacon itself, and fraud controls in channels such as Gull and online banking, which belong to Digital.

## Milestones

| Milestone | Target |
|---|---|
| Training data built | March 2026 |
| Wire and Real-Time Rail model trained | June 2026 |
| Independent validation | October 2026 |
| Production go-live for wires and Real-Time Rail | January 2027 |
| Card authorization model go-live | April 2027 |
| Programme closure | June 2027 |

## Governance

The President, Juniper Bay Payments is the sponsor. The Head of Fraud Operations is the business lead and the Head of Payments Technology the delivery lead. A steering committee meets monthly; budget, risk and status are in the confidential *Fraud Model Refresh: Steering Committee Status Report*. The Fraud Rules Committee approves the initial thresholds before go-live, and the Model Risk Committee oversees validation.

## Dependencies

- Data and AI platform capacity in Tributary and Estuary.
- Model Risk Management for validation capacity.
- Real-Time Rail phase 2 for the features that the models use.
- Portside and Gull teams for client-side signals.

## Risks

1. Validation findings may delay go-live.
2. Models may be less stable on new client types, such as newly onboarded businesses.
3. Scam patterns may change faster than models.
4. Skilled data science staff are scarce.
5. Analysts need training so that they trust and use model reasons.
