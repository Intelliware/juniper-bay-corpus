---
title: "Plimsoll Disaster Recovery and Resilience Plan"
id: capital-calc-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Data and Analytics (including AI)"
version: "1.6"
effective: 2026-10-05
review: 2027-10-05
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Plimsoll."
systems: [capital-calc, riskrate, meridian-risk, ledgerline, tributary, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [capital-calc-system-overview, capital-calc-runbook, meridian-risk-recovery-plan, riskrate-recovery-plan, ledgerline-recovery-plan]
---

# Plimsoll Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Plimsoll, the regulatory capital calculation engine, is recovered after a disruption. Plimsoll produces risk-weighted assets, CET1, Tier 1 and total capital ratios, the leverage ratio and TLAC measures. A prolonged outage would endanger the monthly and quarterly regulatory submissions and internal capital reporting, which is why it is a tier 2 system with a recovery objective measured in hours. The plan is **confidential**; the *Plimsoll System Overview* and *Plimsoll Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Plimsoll RTO (recovery time objective) | 373 minutes |
| Plimsoll RPO (recovery point objective) | 43 minutes |

The RTO ends when a full capital calculation can be run. The RPO relates to the last completed input load; Plimsoll's inputs are retained in Tributary, so any load inside the window is replayed.

## Recovery design

Plimsoll is built in-house on Drydock. The calculation service, a rules engine that applies the regulatory approach by exposure class, is rebuilt from pipeline-managed images at the secondary data centre. The results and lineage store is replicated to the secondary site every few minutes. Reference data on risk weights and regulatory parameters is held under change control in the repository and redeployed with the code.

## Dependencies

- RiskRate for credit risk parameters and ratings
- Meridian for market risk and CVA capital inputs
- Ledgerline for balance sheet and exposure data
- Tributary for the input datasets and result archive
- Shipwright for redeploying the application and rules
- Drydock capacity at the secondary site

## Recovery sequence

1. The incident manager declares a disaster after consulting the Head of Capital Management.
2. Infrastructure and Cloud restores the results store and compute capacity.
3. Application Engineering redeploys Plimsoll and its rules from Shipwright.
4. Inputs are replayed from Tributary and a reconciliation run is compared with the last signed-off result.
5. Capital Management signs off the outputs before Ledgerline or the regulatory team uses them.

## Last recovery test

- **Date:** 18 July 2026
- **Scope:** full redeployment at the secondary site and a month-end capital run on test data.
- **Result:** recovery took 361 minutes, inside the objective (361 minutes against 373 minutes).
- **Observation:** the run reproduced prior results exactly, but the redeployment pipeline needed a manual approval that was not in the checklist.

## Open gaps

1. The redeployment approval is being automated for declared disasters.
2. The recovery has not been tested in a quarter-end reporting week, when volumes are higher.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is scheduled for the first half of FY2027.
