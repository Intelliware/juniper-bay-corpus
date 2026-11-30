---
title: "Provision Disaster Recovery and Resilience Plan"
id: ifrs9-engine-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Data and Analytics (including AI)"
version: "4.1"
effective: 2026-05-25
review: 2027-05-25
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Provision."
systems: [ifrs9-engine, tributary, ledgerline, riskrate]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [ifrs9-engine-system-overview, ifrs9-engine-runbook, tributary-recovery-plan, ledgerline-recovery-plan, riskrate-recovery-plan]
---

# Provision Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Provision is recovered after the loss of its production environment or of a data centre or region. Provision runs on the Drydock private cloud; the plan covers the data preparation layer, the staging and calculation engines and the results store. It is a **confidential** document. Recovery objectives and test results are held here so that the *Provision System Overview* and *Provision Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Provision RTO (recovery time objective) | 227 minutes |
| Provision RPO (recovery point objective) | 2 hours 50 minutes |

The Provision RTO runs from the moment the incident manager declares a disaster to the point at which the monthly run can be restarted and results can be produced and sent to Ledgerline. The Provision RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The calculation engine runs as a batch workload that can be started at either data centre, and its inputs are regenerated each run from Tributary and RiskRate, so what is protected is the model repository, the results store and the run configuration. These replicate to the second site on a schedule, which gives the recovery point. A restart of the monthly run begins at the last completed stage using checkpointed intermediate data.

## Dependencies

Provision can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud (see the *Drydock Disaster Recovery and Resilience Plan*)
- Tributary for exposure data (see the *Tributary Disaster Recovery and Resilience Plan*)
- RiskRate for ratings
- The model repository and approved version records
- Ledgerline for onward results

## Recovery sequence

1. The incident manager declares the disaster and Finance confirms where the monthly calendar stands.
2. Infrastructure and Cloud starts the platform at the surviving site and restores the results store.
3. Data and Analytics validates the model repository against the approved version list.
4. The run is restarted from the last completed stage.
5. Results are reviewed by Credit Risk and Finance before they are sent to Ledgerline.

The technology owner, the Head of Data and Analytics (including AI), leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 17 October 2026
- **Scope:** a recovery of the platform at the second data centre during business day 4 of a monthly run, restarting the scenario calculation from its last checkpoint.
- **Result:** Provision recovered in 231 minutes, over the objective (231 minutes against 227 minutes).
- **Observation:** The recovery ran slightly over the objective because the checkpointed data of the last stage was found to be incomplete and the stage was re-run.

## Open gaps

1. Checkpoint completeness is not verified automatically before restart; a verification step is planned.
2. The replication schedule leaves a window of up to the recovery point in which a completed stage may be lost.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, timed to a quarter-end run.
