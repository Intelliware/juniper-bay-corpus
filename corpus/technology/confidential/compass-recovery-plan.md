---
title: "Compass Disaster Recovery and Resilience Plan"
id: "compass-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "2.0"
effective: 2025-11-08
review: 2026-11-09
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Compass."
systems: ["compass", "lighthouse", "ballast", "tiller", "verity"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["compass-system-overview", "compass-runbook", "lighthouse-recovery-plan", "ballast-recovery-plan", "tiller-recovery-plan"]
---

# Compass Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Compass is recovered after the loss of its production environment or a data centre or region. Compass is the advisor desktop for wealth: client households, financial plans, suitability and KYC records and portfolio proposals. It is a **confidential** document. Recovery objectives and test results are held here so that the *Compass System Overview* and *Compass Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Compass RTO (recovery time objective) | 241 minutes |
| Compass RPO (recovery point objective) | 28 minutes |

The Compass RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Compass RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Compass is delivered as software as a service and the provider fails over between two Canadian regions. Juniper Bay owns the single sign-on federation with Helm and the integrations with Lighthouse, Ballast and Tiller. During an outage, advisors use the daily household report extract and ask the Wealth operations desk to enter trades and updates.

## Dependencies

Compass can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The provider's secondary Canadian region
- Helm single sign-on federation
- Lighthouse for household and relationship data
- Ballast for positions
- Verity for digital identity verification
- Tiller for proposal models

## Recovery sequence

1. The incident manager confirms the provider has declared a regional failover, or requests one under the service agreement.
2. Application Engineering confirms the tenant in the secondary region and updates the allow-lists, certificates and federation settings.
3. Integrations are re-established through Slipway and tested with sample transactions.
4. The owning business runs its post-recovery checks and replays work captured during the outage.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 12 April 2026
- **Scope:** the provider's failover of the Compass tenant to its second Canadian region, with advisors from two regions signing in.
- **Result:** Compass recovered in 237 minutes, inside the objective (237 minutes against 241 minutes).
- **Observation:** The tenant was restored in the secondary region inside the objective. Financial plan edits made in the few minutes before the outage were lost and had to be re-entered by advisors.

## Open gaps

1. Unsaved work in the minutes before a failover is lost; the provider does not offer a tighter recovery point.
2. The offline report extract is refreshed daily and does not include same-day changes.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
