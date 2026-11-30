---
title: "Keelson Disaster Recovery and Resilience Plan"
id: "keelson-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.3"
effective: 2026-05-13
review: 2027-05-14
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Keelson."
systems: ["keelson", "tidewater", "pilot", "salvage", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["keelson-system-overview", "keelson-runbook", "tidewater-recovery-plan", "pilot-recovery-plan", "salvage-recovery-plan"]
---

# Keelson Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Keelson is recovered after the loss of its production environment or a data centre or region. Keelson services the bank's consumer lending: personal loans, lines of credit and overdraft balances. It bills, receives payments, accrues interest and produces borrower statements. It was built in-house and has been extended for each new lending product since the 1990s. It is a **confidential** document. Recovery objectives and test results are held here so that the *Keelson System Overview* and *Keelson Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Keelson RTO (recovery time objective) | 113 minutes |
| Keelson RPO (recovery point objective) | 37 seconds |

The Keelson RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Keelson RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Keelson runs on the Bedrock mainframe alongside Tidewater and Mooring Servicing, replicated between the two primary data centres. Because Keelson is built in-house, Application Engineering owns the application-level recovery steps: restoring the transaction regions, validating the open-batch checkpoint and confirming the interest and billing files are consistent. Infrastructure and Cloud owns the site switch itself.

## Dependencies

Keelson can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Bedrock mainframe storage replication (see the *Bedrock Disaster Recovery and Resilience Plan*)
- Tidewater, because payments and disbursements post to deposit accounts
- Pilot for credit limit changes
- Slipway for outbound events
- Anchor for general-ledger postings

## Recovery sequence

1. The incident manager declares a site disaster and authorizes the site switch.
2. Infrastructure and Cloud promotes the replicated storage and brings up the Bedrock partition at the surviving site.
3. Application Engineering starts the Keelson regions, validates the batch checkpoint and confirms control totals.
4. Slipway and Causeway routes are repointed and dependent systems are told the service is back.
5. The batch scheduler is released from its last checkpoint, and reconciliation against Anchor is run.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 11 April 2026
- **Scope:** a site switch of Keelson's production partition to the second primary data centre during a weekend window, including the monthly billing cycle restart.
- **Result:** Keelson recovered in 121 minutes, over the objective (121 minutes against 113 minutes).
- **Observation:** The recovery exceeded the objective. Online servicing returned inside the objective, but the billing cycle restart required a manual fix to a work file that had not been replicated.

## Open gaps

1. Two intermediate work files are not in the replicated storage group. The fix is scheduled for the first FY2027 release.
2. The run book for the billing cycle restart is held by one team and needs a second trained group.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
