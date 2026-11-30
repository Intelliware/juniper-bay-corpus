---
title: "Chorus Disaster Recovery and Resilience Plan"
id: "chorus-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.1"
effective: 2026-05-15
review: 2027-05-16
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Chorus."
systems: ["chorus", "lighthouse", "salvage", "mooring-idp", "verity"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["chorus-system-overview", "chorus-runbook", "lighthouse-recovery-plan", "salvage-recovery-plan", "mooring-idp-recovery-plan"]
---

# Chorus Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Chorus is recovered after the loss of its production environment or a data centre or region. Chorus is the contact-centre platform: telephony, IVR, call routing, call recording and the agent desktop for the Retail, Wealth and Collections contact centres. It is a **confidential** document. Recovery objectives and test results are held here so that the *Chorus System Overview* and *Chorus Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Chorus RTO (recovery time objective) | 71 minutes |
| Chorus RPO (recovery point objective) | 59 seconds |

The Chorus RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Chorus RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Chorus is SaaS with active telephony in two Canadian regions. The carrier-side routing can be redirected to the second region within the provider's operating procedure. Juniper Bay owns the routing plans, IVR menus and fallback phone numbers. During a full outage, an emergency routing plan sends calls to a set of branch and operations-centre queues.

## Dependencies

Chorus can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Provider's primary and secondary Canadian regions
- Telecommunications carriers and the Tideline Network
- Mooring for caller authentication
- Lighthouse for screen pop
- Verity for voice and identity checks

## Recovery sequence

1. The incident manager confirms the provider has declared a regional failover, or requests one under the service agreement.
2. Application Engineering confirms the tenant in the secondary region and updates the allow-lists, certificates and federation settings.
3. Integrations are re-established through Slipway and tested with sample transactions.
4. The owning business runs its post-recovery checks and replays work captured during the outage.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 2 May 2026
- **Scope:** provider failover of telephony, IVR and agent desktop to the secondary Canadian region, with call routing for the retail contact centres and Collections.
- **Result:** Chorus recovered in 66 minutes, inside the objective (66 minutes against 71 minutes).
- **Observation:** Service was restored inside the objective. Call recordings made during the first minutes of the outage were not captured; this is recorded as an accepted gap.

## Open gaps

1. Call recording continuity in the first minutes of a regional failover.
2. Emergency routing to branches depends on branch staffing assumptions that are reviewed annually.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
