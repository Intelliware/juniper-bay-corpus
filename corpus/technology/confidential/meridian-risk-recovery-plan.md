---
title: "Meridian Disaster Recovery and Resilience Plan"
id: meridian-risk-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Data and Analytics (including AI)"
version: "1.9"
effective: 2026-09-21
review: 2027-09-21
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Meridian."
systems: [meridian-risk, crestline, equities-oms, ledgerline, tributary, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [meridian-risk-system-overview, meridian-risk-runbook, crestline-recovery-plan, tributary-recovery-plan, capital-calc-recovery-plan]
---

# Meridian Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Meridian, the enterprise market and counterparty risk engine, is recovered after a disruption. Meridian produces the daily value-at-risk, stressed VaR, FRTB capital, CVA and counterparty exposure figures that Market Risk uses to monitor limits and that Finance and Treasury use in regulatory reporting. It is a **confidential** document; the *Meridian System Overview* and *Meridian Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Meridian RTO (recovery time objective) | 347 minutes |
| Meridian RPO (recovery point objective) | 27 minutes |

The RTO ends when the intraday exposure view and the daily risk run can be started. It is longer than for the trading platforms because Meridian is a batch-oriented analytics engine, and Market Risk can fall back on Crestline's own sensitivity ladders for a limited period. The RPO reflects the last completed position load.

## Recovery design

Meridian is built in-house on Drydock with a compute grid, a position store and a results store. The results store is replicated to the secondary data centre every few minutes; the compute grid is rebuilt from deployment pipelines at the secondary site and scales up on demand. Historical market data, which VaR uses for its scenario windows, is taken from Tributary and does not need restoring from Meridian.

## Dependencies

- Crestline and Spinnaker for position feeds
- Tributary for historical market data and counterparty reference data
- Ledgerline, which receives results for reporting
- Drydock capacity at the secondary site and Shipwright deployment pipelines
- Helm for access

## Recovery sequence

1. The incident manager declares a disaster after consulting the Chief Risk Officer's delegate in Market Risk.
2. Market Risk moves to the interim process, using trading platform sensitivities against limits.
3. Infrastructure and Cloud restores the results store; Application Engineering rebuilds the compute grid from the pipelines.
4. The latest position files are reloaded and the intraday exposure view is checked against Crestline.
5. The daily risk run is restarted, with Ledgerline informed of any delay to the reporting extract.

## Last recovery test

- **Date:** 4 April 2026
- **Scope:** rebuilding Meridian at the secondary data centre and running a full daily risk run on a test day's positions.
- **Result:** recovery took 339 minutes, inside the objective (339 minutes against 347 minutes).
- **Observation:** the grid rebuild was reliable, but loading historical scenarios from Tributary was slow and took most of the time.

## Open gaps

1. The scenario history load is being pre-staged at the secondary site.
2. The interim Market Risk process has not been rehearsed with the new FRTB reporting steps.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is scheduled for the second half of FY2027.
