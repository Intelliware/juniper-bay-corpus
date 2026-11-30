---
title: "Salvage Disaster Recovery and Resilience Plan"
id: "salvage-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.3"
effective: 2026-09-12
review: 2027-09-13
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Salvage."
systems: ["salvage", "keelson", "cardinal", "mooring-servicing", "lighthouse", "chorus"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["salvage-system-overview", "salvage-runbook", "keelson-recovery-plan", "cardinal-recovery-plan", "mooring-servicing-recovery-plan"]
---

# Salvage Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Salvage is recovered after the loss of its production environment or a data centre or region. Salvage runs collections and recoveries for retail lending: delinquency queues, contact strategies, hardship arrangements and placement with collection agencies. It is a **confidential** document. Recovery objectives and test results are held here so that the *Salvage System Overview* and *Salvage Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Salvage RTO (recovery time objective) | 233 minutes |
| Salvage RPO (recovery point objective) | 14 minutes |

The Salvage RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Salvage RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Salvage is a vendor package on Drydock, in the tier 2 pattern: warm standby in the second primary data centre, database replicated asynchronously and application servers rebuilt from images. Collections can work manually from the previous day's queue extract during an outage.

## Dependencies

Salvage can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Keelson, Cardinal and Mooring Servicing delinquency feeds
- Chorus for dialler campaigns
- Lighthouse for client notes
- Agency placement connections

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Salvage database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 18 April 2026
- **Scope:** rebuilding the Salvage application tier and promoting the database replica in the second primary data centre.
- **Result:** Salvage recovered in 243 minutes, over the objective (243 minutes against 233 minutes).
- **Observation:** The recovery overran by a few minutes because the agency placement file transfer needed re-keying of an access credential.

## Open gaps

1. The previous-day queue extract is not automatically delivered to Collections leaders. It should be.
2. Agency file transfer credentials need a break-glass procedure.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
