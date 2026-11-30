---
title: "Lifeline Disaster Recovery and Resilience Plan"
id: "lifeline-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.2"
effective: 2025-11-10
review: 2026-11-11
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Lifeline."
systems: ["lifeline", "claimsdesk", "anchor", "lighthouse"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["lifeline-system-overview", "lifeline-runbook", "claimsdesk-recovery-plan", "anchor-recovery-plan", "lighthouse-recovery-plan"]
---

# Lifeline Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Lifeline is recovered after the loss of its production environment or a data centre or region. Lifeline is the policy administration platform for life, health and travel insurance products. It is a **confidential** document. Recovery objectives and test results are held here so that the *Lifeline System Overview* and *Lifeline Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Lifeline RTO (recovery time objective) | 317 minutes |
| Lifeline RPO (recovery point objective) | 46 minutes |

The Lifeline RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Lifeline RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Lifeline is delivered as software as a service, and the provider fails over between two Canadian regions under the service agreement. Juniper Bay Insurance owns the integration flows through Slipway, the single sign-on federation with Helm and the continuity procedures for policy servicing. During an outage, servicing staff work from the previous day's policy extract held in a controlled share and record changes on a log for entry after recovery.

## Dependencies

Lifeline can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The provider's secondary Canadian region and its replicated data
- Helm single sign-on federation
- Slipway integration flows to Anchor, Lighthouse and ClaimsDesk
- The previous-day policy extract held for servicing staff
- Premium collection files from Tidewater, Keelson and Cardinal via Creditor Link

## Recovery sequence

1. The incident manager confirms the provider has declared a regional failover, or requests one under the service agreement.
2. Application Engineering confirms the tenant in the secondary region and updates the allow-lists, certificates and federation settings.
3. Integrations are re-established through Slipway and tested with sample transactions.
4. The owning business runs its post-recovery checks and replays work captured during the outage.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 18 April 2026
- **Scope:** the provider's failover of Lifeline to the second Canadian region.
- **Result:** Lifeline recovered in 301 minutes, inside the objective (301 minutes against 317 minutes).
- **Observation:** The tenant was restored in the secondary region inside the objective. Premium collection files queued during the test were applied in order, and the integration to ClaimsDesk was verified with sample policies.

## Open gaps

1. The policy extract used in an outage is produced once a day, so servicing staff can see policy data up to a day old.
2. The provider's regional failover has been tested annually, but not during the monthly premium billing run.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
