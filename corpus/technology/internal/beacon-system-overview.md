---
title: "Beacon System Overview"
id: beacon-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "4.0"
effective: 2026-03-10
review: 2027-03-10
summary: "What Beacon does, how it scores payments and cards for fraud in real time and which systems it connects to."
systems: [beacon, current, switchyard, cardinal, portside, gull, verity]
products: [credit-card, debit-card, rtr-payments, email-money-transfer]
policies: [bcm-standard, change-mgmt-standard, data-classification, fraud-mgmt-policy, ai-use-policy, model-risk-policy]
refers_to: [beacon-recovery-plan]
related: [beacon-runbook, beacon-recovery-plan, current-system-overview, switchyard-system-overview, cardinal-system-overview]
---

# Beacon System Overview

## Purpose

Beacon is the real-time fraud detection platform. It scores cards, wires, EFT and real-time payments using rules and machine-learning models, holds or declines high-risk transactions and feeds the fraud case queues that Fraud Operations works. If it is unavailable, payments must either be held or released without scoring, both of which the bank has strict rules about. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Fraud Operations | Case queues, thresholds and fraud strategy |
| Head of Payments Technology | Technical rules and integration owner |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Fraud Operations analysts** who work alerts and cases.
- **Fraud Rules Committee** members who approve rule and threshold changes.
- **Payments Operations** who see held payments in their queues.

## Architecture and hosting

Beacon is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Beacon is a vendor package on the Drydock private cloud. A scoring tier receives a transaction, enriches it with customer and device history and returns a score and decision inside a few tens of milliseconds. A rules engine applies thresholds, and models served from Estuary supply the machine-learning scores. A case tier creates alerts for analyst review and records outcomes, which are used to retrain the models.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Current | Both | Payment details for scoring; allow, hold or decline decisions |
| Switchyard | Both | Card transactions for real-time scoring; decisions back |
| Cardinal | Both | Credit card account data for scoring; fraud flags and blocks |
| Portside | In | Online and mobile session and device signals |
| Gull | In | Mobile app device and behaviour signals |
| Verity | Both | Client authentication and verification outcomes; step-up requests |

## Data

Beacon holds transaction histories, device fingerprints, scores, alert dispositions and case notes. The data is **Confidential – Client** and is also used under the *Responsible AI Policy* for model training, subject to the *Model Risk Management Policy*. Thresholds and rule logic are held in the confidential *Payments Fraud Detection Rules and Thresholds*.

## Support and change

Application Engineering owns the platform. Fraud Operations is the business first call, and the Fraud Rules Committee approves rule changes. Model changes are reviewed by Model Risk Management. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Beacon Operations Runbook*.

## Resilience

Beacon sits on the critical path of every payment, which is why scoring failures have a documented degraded mode rather than being left to individual judgement. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Beacon Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
