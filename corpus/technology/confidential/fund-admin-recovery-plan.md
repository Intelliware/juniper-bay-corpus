---
title: "Navigator Fund Services Disaster Recovery and Resilience Plan"
id: "fund-admin-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Operations Centres"
version: "3.0"
effective: 2026-03-07
review: 2027-03-08
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Navigator Fund Services."
systems: ["fund-admin", "galleon", "ballast", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["fund-admin-system-overview", "fund-admin-runbook", "galleon-recovery-plan", "ballast-recovery-plan", "anchor-recovery-plan"]
---

# Navigator Fund Services Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Navigator Fund Services is recovered after the loss of its production environment or a data centre or region. Navigator Fund Services is the mutual fund and ETF unitholder recordkeeping platform with the NAV calculation interface and distribution processing. It is a **confidential** document. Recovery objectives and test results are held here so that the *Navigator Fund Services System Overview* and *Navigator Fund Services Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Navigator Fund Services RTO (recovery time objective) | 293 minutes |
| Navigator Fund Services RPO (recovery point objective) | 52 minutes |

The Navigator Fund Services RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Navigator Fund Services RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Navigator Fund Services is vendor-hosted and run by the Operations Centres. The vendor maintains a secondary Canadian site and fails over under the service agreement. Dealers can submit orders by file or by phone to the fund operations desk. NAV files are re-sent from fund accounting once the service is back.

## Dependencies

Navigator Fund Services can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The vendor's primary and secondary Canadian sites
- Galleon for positions and trades
- Ballast for unitholder orders from brokerage accounts
- Anchor for accounting postings
- Dealer networks and their order files

## Recovery sequence

1. The incident manager confirms the vendor has declared a failover, or requests one under the service agreement.
2. The vendor brings the service up at its secondary site and confirms to Application Engineering.
3. Application Engineering re-establishes the file, message and network connections.
4. Business operations validate control totals and replay held items.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 9 May 2026
- **Scope:** the vendor's failover of unitholder recordkeeping to its secondary site.
- **Result:** Navigator Fund Services recovered in 287 minutes, inside the objective (287 minutes against 293 minutes).
- **Observation:** The vendor restored unitholder recordkeeping at its secondary site inside the objective. Dealer order files queued during the test were processed before the next pricing cycle.

## Open gaps

1. Phone capacity on the fund operations desk is not sized for a full day of dealer orders.
2. The NAV file contingency has not been rehearsed alongside fund accounting.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
