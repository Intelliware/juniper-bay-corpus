---
title: "Lighthouse Disaster Recovery and Resilience Plan"
id: "lighthouse-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.2"
effective: 2026-07-27
review: 2027-07-28
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Lighthouse."
systems: ["lighthouse", "tidewater", "bayline", "cardinal", "compass", "chorus", "wavelength"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["lighthouse-system-overview", "lighthouse-runbook", "tidewater-recovery-plan", "bayline-recovery-plan", "cardinal-recovery-plan"]
---

# Lighthouse Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Lighthouse is recovered after the loss of its production environment or a data centre or region. Lighthouse is the bank's customer relationship management platform and the 360-degree client view used by branch, contact-centre and advisor staff. It shows accounts, products, interactions, notes and next-best-action prompts. It is a **confidential** document. Recovery objectives and test results are held here so that the *Lighthouse System Overview* and *Lighthouse Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Lighthouse RTO (recovery time objective) | 257 minutes |
| Lighthouse RPO (recovery point objective) | 22 minutes |

The Lighthouse RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Lighthouse RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Lighthouse is delivered as SaaS and the provider operates failover between two Canadian regions under the service agreement. Juniper Bay's responsibilities are the integration layer in Slipway, the single sign-on federation with Helm and the contingency procedures for branches and contact centres. During an outage, staff use the Tidewater and Cardinal inquiry screens directly for account balances and work from the last client list extract.

## Dependencies

Lighthouse can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The provider's secondary Canadian region
- Helm single sign-on federation
- Slipway integration flows to Tidewater, Bayline and Cardinal
- Chorus screen-pop integration
- Wavelength next-best-action feed

## Recovery sequence

1. The incident manager confirms the provider has declared a regional failover, or requests one under the service agreement.
2. Application Engineering confirms the tenant in the secondary region and updates the allow-lists, certificates and federation settings.
3. Integrations are re-established through Slipway and tested with sample transactions.
4. The owning business runs its post-recovery checks and replays work captured during the outage.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 30 May 2026
- **Scope:** the SaaS provider's regional failover of the Lighthouse tenant to its secondary Canadian region, with a check of every Juniper Bay integration.
- **Result:** Lighthouse recovered in 249 minutes, inside the objective (249 minutes against 257 minutes).
- **Observation:** The tenant was available inside the objective. Two integration endpoints needed their allow-listed addresses updated, which was done during the exercise.

## Open gaps

1. Branch and contact-centre manual procedures are exercised annually, but not at the same time as the technical test.
2. Allow-listing of provider addresses should be automated.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
