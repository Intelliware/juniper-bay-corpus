---
title: "Breakwater System Overview"
id: breakwater-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-07-28
review: 2027-07-28
summary: "What Breakwater does, how it screens payments, clients and trade against sanctions lists and which systems it connects to."
systems: [breakwater, current, tradewind, lighthouse, undertow]
products: [international-wire, domestic-wire, letters-of-credit]
policies: [bcm-standard, change-mgmt-standard, data-classification, aml-atf-policy, payments-risk-policy]
refers_to: [breakwater-recovery-plan]
related: [breakwater-runbook, breakwater-recovery-plan, current-system-overview, tradewind-system-overview, lighthouse-system-overview]
---

# Breakwater System Overview

## Purpose

Breakwater is the sanctions screening engine. It screens payments, client records and trade transactions against sanctions and watch lists using fuzzy name matching, creates alerts for analyst review and records every decision. Payments can't be released while they are held pending a screening decision, so it is on the critical path for wires, EFT and real-time payments. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Sanctions and Payments Compliance | Screening policy, tuning and alert dispositions |
| Chief Anti-Money Laundering Officer | Oversight of the sanctions programme under the *Enterprise AML/ATF and Sanctions Policy* |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Sanctions Screening Operations analysts** at Levels 1 and 2 who clear alerts.
- **Payments Operations** who see held payments in their queues.
- **Compliance staff** who manage list updates and tuning.
- **Trade Finance operations** for trade transaction screening.

## Architecture and hosting

Breakwater is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Breakwater is a vendor package on the Drydock private cloud. A real-time API tier screens payment parties synchronously and returns clear or hold within the payment response budget; a batch tier rescreens the client base nightly against updated lists. List management loads official lists, applies approved good-guy and exclusion entries and keeps a versioned history. The alert tier creates cases in queues with the matching evidence and a full audit trail.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Current | Both | Payment parties for screening; clear or hold decisions |
| Tradewind | In | Trade counterparties and instruments for screening |
| Lighthouse | In | Client records for daily rescreening |
| Undertow | Out | Confirmed matches and screening outcomes for the AML case record |

## Data

Breakwater holds sanctions and watch list data, screened party details, match scores and analyst decisions with their rationale. This is **Confidential – Client**; tuning parameters are confidential to Payments under *Sanctions Screening Tuning*. Decisions are retained under the *Records Management and Retention Policy*.

## Support and change

Application Engineering provides support with the vendor as third line. Sanctions Screening Operations owns alert handling and the Sanctions Tuning Committee approves tuning changes. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Breakwater Operations Runbook*.

## Resilience

Because a payment can't be released unscreened, Breakwater's availability sets the speed at which payments can run. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Breakwater Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
