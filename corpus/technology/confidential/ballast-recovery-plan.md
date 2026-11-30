---
title: "Ballast Disaster Recovery and Resilience Plan"
id: "ballast-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "2.3"
effective: 2026-08-23
review: 2027-08-24
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Ballast."
systems: ["ballast", "compass", "tiller", "quay", "anchor", "custody-hub"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["ballast-system-overview", "ballast-runbook", "compass-recovery-plan", "tiller-recovery-plan", "quay-recovery-plan"]
---

# Ballast Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Ballast is recovered after the loss of its production environment or a data centre or region. Ballast is the brokerage back office: books and records, trade settlement, positions, statements and tax slips for wealth and direct investing accounts. It is a **confidential** document. Recovery objectives and test results are held here so that the *Ballast System Overview* and *Ballast Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Ballast RTO (recovery time objective) | 131 minutes |
| Ballast RPO (recovery point objective) | 71 seconds |

The Ballast RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Ballast RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Ballast is a vendor package hosted by the vendor in Canada, with a primary and a secondary site. The vendor tests failover with Juniper Bay each year. Juniper Bay owns the file and message connections, the Anchor postings and the contingency procedure for order entry through Quay and Compass.

## Dependencies

Ballast can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The vendor's primary and secondary Canadian sites
- Custody Hub for settlement instructions and confirmations
- Quay for direct investing order routing
- Compass for advisor positions and valuations
- Anchor for accounting postings
- Tideline Network links to the vendor

## Recovery sequence

1. The incident manager confirms the vendor has declared a failover, or requests one under the service agreement.
2. The vendor brings the service up at its secondary site and confirms to Application Engineering.
3. Application Engineering re-establishes the file, message and network connections.
4. Business operations validate control totals and replay held items.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 27 June 2026
- **Scope:** the vendor's failover of Ballast to its secondary Canadian site with a trade settlement day simulated.
- **Result:** Ballast recovered in 129 minutes, inside the objective (129 minutes against 131 minutes).
- **Observation:** The vendor's secondary site took the service inside the objective. Settlement files to Custody Hub were resent after reconnection, and the position reconciliation closed with no breaks.

## Open gaps

1. The tax slip production season is outside the annual exercise calendar.
2. The vendor's failover contact tree is out of date and is being refreshed.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
