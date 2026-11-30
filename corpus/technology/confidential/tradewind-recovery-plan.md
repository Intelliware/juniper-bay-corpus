---
title: "Tradewind Disaster Recovery and Resilience Plan"
id: "tradewind-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-09-15
review: 2027-09-16
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Tradewind."
systems: ["tradewind", "fathom", "breakwater", "current", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["tradewind-system-overview", "tradewind-runbook", "fathom-recovery-plan", "breakwater-recovery-plan", "current-recovery-plan"]
---

# Tradewind Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Tradewind is recovered after the loss of its production environment or a data centre or region. Tradewind handles letters of credit, documentary collections, guarantees and supply-chain finance for commercial clients. It is a **confidential** document. Recovery objectives and test results are held here so that the *Tradewind System Overview* and *Tradewind Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Tradewind RTO (recovery time objective) | 269 minutes |
| Tradewind RPO (recovery point objective) | 44 minutes |

The Tradewind RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Tradewind RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Tradewind is a vendor package on Drydock with a warm standby in the second primary data centre. The database is replicated asynchronously. If the system is down, trade finance staff issue instruments manually under dual control and key urgent messages in the SWIFT Gateway interface.

## Dependencies

Tradewind can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- SWIFT Gateway for message connectivity
- Breakwater for sanctions screening
- Fathom for credit approvals
- Current for settlement payments
- Anchor for accounting

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Tradewind database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 25 January 2026
- **Scope:** restoring Tradewind and its SWIFT message interface in the second primary data centre.
- **Result:** Tradewind recovered in 277 minutes, over the objective (277 minutes against 269 minutes).
- **Observation:** Recovery ran past the objective because the SWIFT interface needed its session keys refreshed by hand, and the keys were held by only one team.

## Open gaps

1. SWIFT session key refresh is manual and depends on a small group of staff.
2. Manual issuance capacity is limited to a few instruments per hour.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
