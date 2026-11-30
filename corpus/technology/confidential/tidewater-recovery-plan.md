---
title: "Tidewater Disaster Recovery and Resilience Plan"
id: "tidewater-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-07-25
review: 2027-07-26
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Tidewater."
systems: ["tidewater", "anchor", "lighthouse", "current", "pilot", "ledgerline"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["tidewater-system-overview", "tidewater-runbook", "anchor-recovery-plan", "lighthouse-recovery-plan", "current-recovery-plan"]
---

# Tidewater Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Tidewater is recovered after the loss of its production environment or a data centre or region. Tidewater is the system of record for every deposit account the bank holds and for the interest accrued on it. The Tidewater runbook covers the transaction regions that serve branches, the ATM network and digital channels, and the nightly batch that accrues interest, assesses fees and produces the ledger extract. It is a **confidential** document. Recovery objectives and test results are held here so that the *Tidewater System Overview* and *Tidewater Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Tidewater RTO (recovery time objective) | 95 minutes |
| Tidewater RPO (recovery point objective) | 43 seconds |

The Tidewater RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Tidewater RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Tidewater runs on the Bedrock mainframe in the two primary data centres. Storage is replicated between the sites with a replication lag that is monitored continuously, and the standby logical partition is kept warm with the vendor package installed and configured at the production release level. Failover is a controlled site switch run by Infrastructure and Cloud with Application Engineering. Online regions are brought up first, then the Causeway and Slipway routes are repointed, then the batch scheduler is released from its last checkpoint.

## Dependencies

Tidewater can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Bedrock mainframe environment and its storage replication (see the *Bedrock Disaster Recovery and Resilience Plan*)
- Slipway event streaming for balance-change events
- Causeway routes for digital channels
- Tideline Network links between the two primary data centres
- Helm privileged access for the recovery team

## Recovery sequence

1. The incident manager declares a site disaster and authorizes the site switch.
2. Infrastructure and Cloud promotes the replicated storage and brings up the Bedrock partition at the surviving site.
3. Application Engineering starts the Tidewater regions, validates the batch checkpoint and confirms control totals.
4. Slipway and Causeway routes are repointed and dependent systems are told the service is back.
5. The batch scheduler is released from its last checkpoint, and reconciliation against Anchor is run.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 16 May 2026
- **Scope:** a controlled site switch of the production Tidewater region from the primary data centre to the second primary data centre, with the nightly batch replayed from the last checkpoint.
- **Result:** Tidewater recovered in 88 minutes, inside the objective (88 minutes against 95 minutes).
- **Observation:** Online transaction service resumed inside the objective. The batch restart took longer than planned because one job-scheduler dependency was still pointed at the original site.

## Open gaps

1. The batch scheduler's site configuration is changed by hand during failover. Automating it is in the FY2027 plan.
2. Replay of balance-change events to Slipway after failover has not been tested at full overnight volume.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
