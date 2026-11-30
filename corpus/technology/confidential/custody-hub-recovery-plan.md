---
title: "Custody Hub Disaster Recovery and Resilience Plan"
id: "custody-hub-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Operations Centres"
version: "3.3"
effective: 2026-01-22
review: 2027-01-23
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Custody Hub."
systems: ["custody-hub", "ballast", "galleon", "clearpoint"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["custody-hub-system-overview", "custody-hub-runbook", "ballast-recovery-plan", "galleon-recovery-plan", "clearpoint-recovery-plan"]
---

# Custody Hub Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Custody Hub is recovered after the loss of its production environment or a data centre or region. Custody Hub is the shared securities custody platform for wealth and capital markets. It manages custody accounts, corporate actions and the settlement interfaces to the CDS and DTC depositories, and it keeps the positions that Ballast, Galleon and Clearpoint reconcile against. It is a **confidential** document. Recovery objectives and test results are held here so that the *Custody Hub System Overview* and *Custody Hub Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Custody Hub RTO (recovery time objective) | 139 minutes |
| Custody Hub RPO (recovery point objective) | 83 seconds |

The Custody Hub RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Custody Hub RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Custody Hub is built in-house and runs on Drydock across the two primary data centres, with its database replicated continuously. Depository connectivity to CDS and DTC is provisioned from both sites, so a site loss does not require new circuits, only a switch of the active session. Securities Operations keep access to the depository portals as the manual fallback for urgent settlement instructions, and the cutover is rehearsed with Wealth Operations and Capital Markets Operations each year.

## Dependencies

Custody Hub can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud services and storage in both primary data centres
- Depository connectivity for CDS and DTC, including the session credentials held in the Helm privileged vault
- Ballast and Galleon for settlement instructions
- Clearpoint for capital markets trade and position data
- Slipway for message and file transfer

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Custody Hub database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 13 June 2026
- **Scope:** failover of Custody Hub to the second primary data centre, including depository interfaces.
- **Result:** Custody Hub recovered in 133 minutes, inside the objective (133 minutes against 139 minutes).
- **Observation:** Depository connections were re-established from the second site without a vendor call. Two corporate action notices received during the test window were captured on the manual log and entered afterwards.

## Open gaps

1. Depository session credentials are rotated manually and the failover copy is sometimes a rotation behind.
2. Corporate action notices received during an outage are logged by hand; a replay path from the notice feed is not yet built.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
