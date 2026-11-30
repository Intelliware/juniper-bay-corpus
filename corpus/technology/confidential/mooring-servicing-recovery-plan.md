---
title: "Mooring Servicing Disaster Recovery and Resilience Plan"
id: "mooring-servicing-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-01-16
review: 2027-01-17
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Mooring Servicing."
systems: ["mooring-servicing", "bayline", "tidewater", "anchor", "salvage"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["mooring-servicing-system-overview", "mooring-servicing-runbook", "bayline-recovery-plan", "tidewater-recovery-plan", "anchor-recovery-plan"]
---

# Mooring Servicing Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Mooring Servicing is recovered after the loss of its production environment or a data centre or region. Mooring Servicing services the bank's mortgage book after funding: scheduled and prepaid payments, renewals, property-tax collection and remittance, and default management hand-offs. It is a **confidential** document. Recovery objectives and test results are held here so that the *Mooring Servicing System Overview* and *Mooring Servicing Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Mooring Servicing RTO (recovery time objective) | 137 minutes |
| Mooring Servicing RPO (recovery point objective) | 29 seconds |

The Mooring Servicing RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Mooring Servicing RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Mooring Servicing is a vendor package on the Bedrock mainframe, replicated between the two primary data centres with the same site switch used for Tidewater and Keelson. Its recovery sequence follows Bedrock: partition first, then regions, then batch from checkpoint. Payment files received during the outage are held at Slipway and replayed.

## Dependencies

Mooring Servicing can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Bedrock mainframe (see the *Bedrock Disaster Recovery and Resilience Plan*)
- Tidewater for payment debits
- Bayline for funded loans
- Slipway for file transfer and events
- Anchor for general-ledger postings

## Recovery sequence

1. The incident manager declares a site disaster and authorizes the site switch.
2. Infrastructure and Cloud promotes the replicated storage and brings up the Bedrock partition at the surviving site.
3. Application Engineering starts the Mooring Servicing regions, validates the batch checkpoint and confirms control totals.
4. Slipway and Causeway routes are repointed and dependent systems are told the service is back.
5. The batch scheduler is released from its last checkpoint, and reconciliation against Anchor is run.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 23 May 2026
- **Scope:** a site switch of the Mooring Servicing partition and a rerun of the daily payment and property-tax batch at the second primary data centre.
- **Result:** Mooring Servicing recovered in 134 minutes, inside the objective (134 minutes against 137 minutes).
- **Observation:** Recovery met the objective. The payment batch rerun was validated against the prior day's control totals with no differences.

## Open gaps

1. Property-tax remittance files to municipalities are recreated manually if the outage spans a remittance deadline. A tested automated path does not exist.
2. Contact-centre read-only access to servicing balances during failover is not yet included in the exercise.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
