---
title: "Sextant Disaster Recovery and Resilience Plan"
id: "sextant-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.1"
effective: 2026-08-21
review: 2027-08-22
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Sextant."
systems: ["sextant", "bayline", "fathom", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["sextant-system-overview", "sextant-runbook", "bayline-recovery-plan", "fathom-recovery-plan", "anchor-recovery-plan"]
---

# Sextant Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Sextant is recovered after the loss of its production environment or a data centre or region. Sextant keeps the bank's collateral and security records: property valuations, PPSA registrations, lien positions and renewal tracking for retail and commercial lending. It is a **confidential** document. Recovery objectives and test results are held here so that the *Sextant System Overview* and *Sextant Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Sextant RTO (recovery time objective) | 281 minutes |
| Sextant RPO (recovery point objective) | 34 minutes |

The Sextant RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Sextant RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Sextant is a vendor package running on Drydock, with a warm standby in the second primary data centre and asynchronous database replication. Registrations can be made directly with the provincial registries through their web portals if Sextant is unavailable.

## Dependencies

Sextant can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Provincial registry connectivity for PPSA registrations
- Bayline and Fathom integrations
- Anchor for fee postings
- The property valuation provider connection

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Sextant database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 14 February 2026
- **Scope:** restoring Sextant in the second primary data centre and re-establishing the PPSA registry connection.
- **Result:** Sextant recovered in 271 minutes, inside the objective (271 minutes against 281 minutes).
- **Observation:** Recovery was inside the objective. The registry connection needed a certificate renewal, which was completed during the test.

## Open gaps

1. Manual registration through the registry portals is limited to a few trained staff.
2. Registry certificate renewals are not yet tracked as scheduled work in Deckhand.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
