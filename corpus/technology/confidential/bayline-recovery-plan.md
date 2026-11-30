---
title: "Bayline Disaster Recovery and Resilience Plan"
id: "bayline-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-03-01
review: 2027-03-02
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Bayline."
systems: ["bayline", "pilot", "lighthouse", "sextant", "anchor", "keelson"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["bayline-system-overview", "bayline-runbook", "pilot-recovery-plan", "lighthouse-recovery-plan", "sextant-recovery-plan"]
---

# Bayline Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Bayline is recovered after the loss of its production environment or a data centre or region. Bayline takes a mortgage or home equity line application from the first broker or branch contact to funding: application capture, underwriting workflow, appraisal ordering, commitment letters and the funding instruction. It is a **confidential** document. Recovery objectives and test results are held here so that the *Bayline System Overview* and *Bayline Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Bayline RTO (recovery time objective) | 127 minutes |
| Bayline RPO (recovery point objective) | 18 minutes |

The Bayline RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Bayline RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Bayline runs as a vendor package on Drydock, the private cloud, in an active and standby pattern across the two primary data centres. The application tier is rebuilt from images held in both sites. The database is replicated asynchronously, which is why the recovery point objective is measured in minutes, not seconds. The document store holding commitment letters is replicated on a separate schedule.

## Dependencies

Bayline can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud virtualization and storage
- Pilot for credit decisions
- Sextant for collateral and PPSA registration
- Slipway for events to Anchor and Keelson
- Mooring for client login on digital application paths

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Bayline database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 6 June 2026
- **Scope:** restoring Bayline from the private cloud standby cluster in the second primary data centre, including the document store and the appraisal ordering integration.
- **Result:** Bayline recovered in 119 minutes, inside the objective (119 minutes against 127 minutes).
- **Observation:** Application restoration and database promotion met the objective. Appraisal ordering needed its external connectivity re-established, which was done during the test but added time.

## Open gaps

1. The document store replication schedule is longer than the database's; a restored environment can briefly lack the last documents. A tighter schedule is planned.
2. The appraisal ordering vendor connection needs a manual certificate step during failover.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
