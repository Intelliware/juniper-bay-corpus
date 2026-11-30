---
title: "Galleon Disaster Recovery and Resilience Plan"
id: "galleon-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-05-19
review: 2027-05-20
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Galleon."
systems: ["galleon", "tiller", "custody-hub", "market-data-hub", "fund-admin"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["galleon-system-overview", "galleon-runbook", "tiller-recovery-plan", "custody-hub-recovery-plan", "market-data-hub-recovery-plan"]
---

# Galleon Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Galleon is recovered after the loss of its production environment or a data centre or region. Galleon is the investment management platform for Juniper Bay Asset Management: order management, compliance rules and the fund accounting interface. It is a **confidential** document. Recovery objectives and test results are held here so that the *Galleon System Overview* and *Galleon Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Galleon RTO (recovery time objective) | 251 minutes |
| Galleon RPO (recovery point objective) | 36 minutes |

The Galleon RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Galleon RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Galleon is vendor-hosted. The vendor operates the failover to its secondary Canadian site. Juniper Bay Asset Management then verifies the compliance rule library, the price feed from Ticker and the file interface to Navigator Fund Services before trading resumes. Portfolio managers hold trade ideas until pre-trade compliance checks are running.

## Dependencies

Galleon can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The vendor's primary and secondary Canadian sites
- Ticker for prices and reference data
- Tiller for managed portfolio orders
- Custody Hub for settlement instructions
- Navigator Fund Services for fund accounting

## Recovery sequence

1. The incident manager confirms the vendor has declared a failover, or requests one under the service agreement.
2. The vendor brings the service up at its secondary site and confirms to Application Engineering.
3. Application Engineering re-establishes the file, message and network connections.
4. Business operations validate control totals and replay held items.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 21 February 2026
- **Scope:** the vendor's failover of Galleon to the secondary Canadian site.
- **Result:** Galleon recovered in 263 minutes, over the objective (263 minutes against 251 minutes).
- **Observation:** The vendor's failover completed but the compliance rules library reload took longer than the vendor's stated time. Trading stayed paused until Compliance signed off the rules.

## Open gaps

1. The compliance rules library reload is the slowest step of the vendor's failover.
2. The manual pre-trade compliance checklist covers equities only; fixed income is not yet documented.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
