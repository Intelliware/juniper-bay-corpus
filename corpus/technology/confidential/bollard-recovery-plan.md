---
title: "Bollard Disaster Recovery and Resilience Plan"
id: "bollard-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.3"
effective: 2026-04-24
review: 2027-04-25
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Bollard."
systems: ["bollard", "fathom", "anchor", "current", "crestline"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["bollard-system-overview", "bollard-runbook", "fathom-recovery-plan", "anchor-recovery-plan", "current-recovery-plan"]
---

# Bollard Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Bollard is recovered after the loss of its production environment or a data centre or region. Bollard services commercial and syndicated loans after approval: drawdowns, interest and fee billing, agency functions and covenant monitoring. It is a **confidential** document. Recovery objectives and test results are held here so that the *Bollard System Overview* and *Bollard Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Bollard RTO (recovery time objective) | 149 minutes |
| Bollard RPO (recovery point objective) | 67 seconds |

The Bollard RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Bollard RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Bollard is a vendor package on Drydock, active at one primary data centre with a standby at the other. The database is replicated continuously and billing jobs restart from checkpoints. Agent notices to syndicate lenders can be issued manually from the facility files if the system is unavailable.

## Dependencies

Bollard can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Fathom for approved facilities
- Current for payment instructions
- Anchor for accounting postings
- Crestline for derivatives linked to loans

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Bollard database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 20 June 2026
- **Scope:** failing Bollard over to the second primary data centre during a month-end rehearsal, including interest and fee billing.
- **Result:** Bollard recovered in 157 minutes, over the objective (157 minutes against 149 minutes).
- **Observation:** Recovery ran past the objective because the interest billing run needed a manual restart for one large facility group.

## Open gaps

1. Large facility groups need a manual restart in the interest billing run.
2. Syndicated agent notices are prepared manually during failover.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
