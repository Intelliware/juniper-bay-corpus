---
title: "Tributary Disaster Recovery and Resilience Plan"
id: tributary-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Data and Analytics (including AI)"
version: "1.1"
effective: 2026-01-22
review: 2027-01-22
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Tributary."
systems: [tributary, esb, ledgerline, meridian-risk, wavelength, estuary]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [tributary-system-overview, tributary-runbook, esb-recovery-plan, ledgerline-recovery-plan, meridian-risk-recovery-plan]
---

# Tributary Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Tributary is recovered after the loss of its production environment or of a data centre or region. Tributary runs in two Canadian regions of the public cloud; the plan covers the ingestion layer, transformation pipelines, storage and the catalogue. It is a **confidential** document. Recovery objectives and test results are held here so that the *Tributary System Overview* and *Tributary Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Tributary RTO (recovery time objective) | 198 minutes |
| Tributary RPO (recovery point objective) | 3 hours 20 minutes |

The Tributary RTO runs from the moment the incident manager declares a disaster to the point at which the overnight pipelines can run and certified datasets can be served to reporting. The Tributary RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Storage is replicated asynchronously to the second region, and the catalogue and metadata store replicate in the same way. Pipelines are defined as code in Shipwright and can be redeployed in the second region, so recovery redeploys compute rather than restoring it. Core extracts are retained at source for several days so a recovery can re-ingest the gap in the replication. The recovery is paced by the regulatory return calendar maintained by Finance.

## Dependencies

Tributary can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Skyward public cloud and its second region (see the *Skyward Disaster Recovery and Resilience Plan*)
- Shipwright for redeploying pipelines (see the *Shipwright Disaster Recovery and Resilience Plan*)
- Slipway for the event feeds
- Source system extracts retained for re-ingest
- Helm for roles used in the serving layer

## Recovery sequence

1. The incident manager declares the disaster and Finance and Risk reporting confirm the return dates in the next 5 days.
2. The cloud platform team confirms the second region's capacity and promotes the replicated storage.
3. Data Engineering redeploys pipelines through Shipwright and restores the catalogue.
4. Missing extracts are re-ingested from the source systems.
5. Certified datasets are rebuilt and quality checks are run before publication.

The technology owner, the Head of Data and Analytics (including AI), leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 25 October 2026
- **Scope:** a regional failover to the second region with a re-ingest of two days' extracts and a rebuild of a certified finance dataset.
- **Result:** Tributary recovered in 202 minutes, over the objective (202 minutes against 198 minutes).
- **Observation:** The recovery took longer than planned because the rebuild of the certified datasets ran serially, and one pipeline's configuration still referenced the original region.

## Open gaps

1. Certified dataset builds run in series and should run in parallel; the pipeline design change is in progress.
2. Several pipelines carry hard-coded region settings, which are being replaced.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, after the pipeline changes.
