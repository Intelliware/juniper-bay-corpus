---
title: "Shoreline ATM Disaster Recovery and Resilience Plan"
id: "atm-fleet-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Infrastructure and Cloud"
version: "1.2"
effective: 2025-11-06
review: 2026-11-07
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Shoreline ATM."
systems: ["atm-fleet", "switchyard", "vaultline", "tidewater"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["atm-fleet-system-overview", "atm-fleet-runbook", "switchyard-recovery-plan", "vaultline-recovery-plan", "tidewater-recovery-plan"]
---

# Shoreline ATM Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Shoreline ATM is recovered after the loss of its production environment or a data centre or region. Shoreline ATM is the software and monitoring platform for the bank's 3,900 ATMs: terminal drivers, screens, configuration, software distribution and fault monitoring. It is a **confidential** document. Recovery objectives and test results are held here so that the *Shoreline ATM System Overview* and *Shoreline ATM Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Shoreline ATM RTO (recovery time objective) | 109 minutes |
| Shoreline ATM RPO (recovery point objective) | 61 seconds |

The Shoreline ATM RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Shoreline ATM RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Shoreline ATM software is a vendor package run on premises in the two primary data centres. The management servers run active and standby, and ATMs hold the address of both hosts. Authorizations go through Switchyard, which has its own recovery plan. During a failure of the management platform, machines keep serving cash with the last parameters downloaded.

## Dependencies

Shoreline ATM can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- On-premises hosting in the primary data centres
- Switchyard authorizations
- Tideline Network connectivity to ATM sites
- Vaultline for replenishment data
- Tidewater for balance data

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud starts the standby servers in the second primary data centre.
3. The standby host takes over and connected devices and interfaces are verified.
4. Operations confirms transactions and reconciliations are flowing.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 21 March 2026
- **Scope:** failover of the ATM management and monitoring platform to the second primary data centre, and a check that 3,900 ATMs reconnected to the standby host.
- **Result:** Shoreline ATM recovered in 97 minutes, inside the objective (97 minutes against 109 minutes).
- **Observation:** Machines reconnected in batches and all were reporting inside the objective. Some older machines needed a configuration refresh.

## Open gaps

1. Older machines require a manual configuration refresh after failover.
2. Monitoring of third-party ATM sites depends on carrier networks.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
