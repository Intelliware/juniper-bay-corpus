---
title: "Breakwater Disaster Recovery and Resilience Plan"
id: breakwater-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "4.2"
effective: 2026-06-16
review: 2027-06-16
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Breakwater."
systems: [breakwater, current, tradewind, lighthouse, undertow]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [breakwater-system-overview, breakwater-runbook, current-recovery-plan, tradewind-recovery-plan, lighthouse-recovery-plan]
---

# Breakwater Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Breakwater is recovered after the loss of its production environment or of a data centre or region. Breakwater runs on the Drydock private cloud; the plan covers the real-time API tier, the list store and the alert and case data. It is a **confidential** document. Recovery objectives and test results are held here so that the *Breakwater System Overview* and *Breakwater Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Breakwater RTO (recovery time objective) | 81 minutes |
| Breakwater RPO (recovery point objective) | 46 seconds |

The Breakwater RTO runs from the moment the incident manager declares a disaster to the point at which payments are being screened again in real time and held items can be cleared. The Breakwater RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The API tier runs active in both data centres. The list store and alert database replicate synchronously, and list versions are held in an immutable store so a rebuilt environment loads exactly the list version in force at the time of the failure. In a full outage, payments remain held. The bank's decision is not to release unscreened payments, so the recovery objective is the time to resume screening rather than a bypass.

## Dependencies

Breakwater can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud (see the *Drydock Disaster Recovery and Resilience Plan*)
- Current, which orchestrates payments through screening (see the *Current Disaster Recovery and Resilience Plan*)
- The list distribution service and the list registry
- Lighthouse and Tradewind for daily and trade screening feeds
- Undertow for onward match records

## Recovery sequence

1. The incident manager declares the disaster; Payments Operations confirms that affected payments stay held.
2. Infrastructure and Cloud removes the failed site and promotes the surviving list store replica.
3. Application Engineering verifies the list versions against the sanctions list register.
4. The API tier is reconnected to Current and a test payment is screened end to end.
5. Held payments are rescreened in priority order by Sanctions Screening Operations.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 13 June 2026
- **Scope:** a switch of the screening service to the second data centre with a list update applied during the exercise and a test batch of payments screened.
- **Result:** Breakwater recovered in 76 minutes, inside the objective (76 minutes against 81 minutes).
- **Observation:** The API tier was back quickly. The remaining time was spent verifying list versions against the register, which was done by hand.

## Open gaps

1. Verification of list versions after failover is a manual comparison; an automated check is planned.
2. A simultaneous list-source outage and platform failover has not been exercised.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is planned for the first half of FY2027 and will automate list verification.
