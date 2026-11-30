---
title: "Estuary Disaster Recovery and Resilience Plan"
id: estuary-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Data and Analytics (including AI)"
version: "1.0"
effective: 2026-09-15
review: 2027-09-15
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Estuary."
systems: [estuary, tributary, beacon, pilot, wavelength]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [estuary-system-overview, estuary-runbook, tributary-recovery-plan, beacon-recovery-plan, pilot-recovery-plan]
---

# Estuary Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Estuary is recovered after the loss of its production environment or of a data centre or region. Estuary runs in two Canadian regions of the public cloud; the plan covers the feature store, the registry, model serving and the LLM gateway. It is a **confidential** document. Recovery objectives and test results are held here so that the *Estuary System Overview* and *Estuary Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Estuary RTO (recovery time objective) | 210 minutes |
| Estuary RPO (recovery point objective) | 1 hour 40 minutes |

The Estuary RTO runs from the moment the incident manager declares a disaster to the point at which model endpoints and the feature store are being served from the surviving region. The Estuary RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The model registry and artifact store replicate to the second region. Serving endpoints are deployed in both regions, with the second region warm for the real-time models used by Beacon and Pilot. The online feature store rebuilds from the offline store after failover, so recovery focuses on materialization time, not data restoration. The LLM gateway has an alternate route to a second model provider. Consumers of real-time models carry a cached copy of their last approved model as a defined fallback.

## Dependencies

Estuary can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Skyward public cloud and its second region (see the *Skyward Disaster Recovery and Resilience Plan*)
- Tributary for offline features (see the *Tributary Disaster Recovery and Resilience Plan*)
- Shipwright for redeployment
- Beacon and Pilot, which consume models
- The LLM providers and the alternate route

## Recovery sequence

1. The incident manager declares the disaster and Beacon and Pilot are told to use cached models.
2. The cloud platform team confirms the second region's capacity.
3. Data and Analytics promotes the replicated registry and artifact store.
4. Serving endpoints are scaled up in the second region and the online feature store is rebuilt.
5. The LLM gateway is switched to its alternate route and Model Risk Management confirms model versions.

The technology owner, the Head of Data and Analytics (including AI), leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 10 October 2026
- **Scope:** a failover of serving and the registry to the second region, with an online feature store rebuild and a switch to the alternate LLM route.
- **Result:** Estuary recovered in 214 minutes, over the objective (214 minutes against 210 minutes).
- **Observation:** Serving recovered within a reasonable time, and the feature store rebuild was the longest step and took the overall time over the objective.

## Open gaps

1. The online feature store rebuild takes longer than the objective as feature volume has grown; a replicated online store is being evaluated.
2. The alternate LLM route has less capacity than the primary and has not been load tested.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027.
