---
title: "Undertow Disaster Recovery and Resilience Plan"
id: undertow-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-08-14
review: 2027-08-14
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Undertow."
systems: [undertow, tidewater, current, ballast, breakwater, kyc-hub]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [undertow-system-overview, undertow-runbook, tidewater-recovery-plan, current-recovery-plan, ballast-recovery-plan]
---

# Undertow Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Undertow is recovered after the loss of its production environment or of a data centre or region. Undertow runs on the Drydock private cloud; the plan covers the monitoring engine, the case management tier and the reporting tier. It is a **confidential** document. Recovery objectives and test results are held here so that the *Undertow System Overview* and *Undertow Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Undertow RTO (recovery time objective) | 163 minutes |
| Undertow RPO (recovery point objective) | 2 hours 5 minutes |

The Undertow RTO runs from the moment the incident manager declares a disaster to the point at which the nightly monitoring run can be started and case management and reporting are available. The Undertow RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The platform runs in the first data centre with a warm standby in the second. The database replicates asynchronously on a short interval, and the nightly feeds can be re-extracted from source systems, which is how the system covers the replication gap. Because monitoring is a batch process, the recovery priority is the case and reporting tiers first, then catching up the monitoring run for the missed period. Reporting deadlines are tracked by the FIU throughout.

## Dependencies

Undertow can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud (see the *Drydock Disaster Recovery and Resilience Plan*)
- Tidewater and Current for the source feeds
- Mariner KYC for client risk rating data (see the *Mariner KYC Disaster Recovery and Resilience Plan*)
- Breakwater for match enrichment
- The secure channel to FINTRAC

## Recovery sequence

1. The incident manager declares the disaster and the Head of the Financial Intelligence Unit confirms reporting deadlines due in the next 72 hours.
2. Infrastructure and Cloud promotes the standby database and starts the case and reporting tiers.
3. Application Engineering re-extracts missed feeds from Tidewater, Current and Ballast.
4. The monitoring run is started and executed for the missed period.
5. FIU confirms report submission and logs the gap in the monitoring record.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 7 March 2026
- **Scope:** a switch to the standby environment with a missed nightly run replayed from re-extracted feeds, and a test submission to FINTRAC's test environment.
- **Result:** Undertow recovered in 159 minutes, inside the objective (159 minutes against 163 minutes).
- **Observation:** The case tier recovered inside the objective. The catch-up run took longer than planned and had to be split across two windows.

## Open gaps

1. The catch-up monitoring run for more than two missed nights has not been tested.
2. The FINTRAC test environment submission is not available on short notice, so reporting recovery is rehearsed on paper.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is planned for the second half of FY2027 and will include a multi-night catch-up.
