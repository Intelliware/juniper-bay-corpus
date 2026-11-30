---
title: "Tiller Disaster Recovery and Resilience Plan"
id: "tiller-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-06-11
review: 2027-06-12
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Tiller."
systems: ["tiller", "ballast", "compass", "galleon"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["tiller-system-overview", "tiller-runbook", "ballast-recovery-plan", "compass-recovery-plan", "galleon-recovery-plan"]
---

# Tiller Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Tiller is recovered after the loss of its production environment or a data centre or region. Tiller manages model portfolios and rebalancing for the Harbour managed portfolios and discretionary accounts. It is a **confidential** document. Recovery objectives and test results are held here so that the *Tiller System Overview* and *Tiller Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Tiller RTO (recovery time objective) | 211 minutes |
| Tiller RPO (recovery point objective) | 32 minutes |

The Tiller RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Tiller RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Tiller is built in-house and runs on Drydock with a warm standby in the second primary data centre. The model portfolio parameters and holdings snapshots are backed up nightly and replicated asynchronously. Portfolio managers pause rebalancing during an outage and work from the last holdings report. No orders are generated until the models and holdings have been validated.

## Dependencies

Tiller can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud in both primary data centres
- Ballast for holdings and for order submission
- Compass for proposals and advisor data
- Galleon for asset management orders
- Estuary for the models and features used in some portfolios

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Tiller database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 6 December 2025
- **Scope:** restoring Tiller's portfolio engine in the second primary data centre and rerunning a rebalancing batch.
- **Result:** Tiller recovered in 219 minutes, over the objective (219 minutes against 211 minutes).
- **Observation:** Recovery ran a few minutes past the objective because the rebalancing parameters had to be restored from the previous night's backup and checked against the approved model portfolios.

## Open gaps

1. Parameter backups run nightly, so a mid-day parameter change can be lost.
2. The fallback holdings report for portfolio managers is not refreshed intraday.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
