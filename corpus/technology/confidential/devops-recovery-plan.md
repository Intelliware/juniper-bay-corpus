---
title: "Shipwright Disaster Recovery and Resilience Plan"
id: devops-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-04-18
review: 2027-04-18
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Shipwright."
systems: [devops, cloud-platform, private-cloud, service-desk]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [devops-system-overview, devops-runbook, cloud-platform-recovery-plan, private-cloud-recovery-plan, service-desk-recovery-plan]
---

# Shipwright Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Shipwright is recovered after the loss of its production environment or of a data centre or region. Shipwright runs in the public cloud across two Canadian regions; the plan covers the repositories, the pipeline controller, the registry and the build runners. It is a **confidential** document. Recovery objectives and test results are held here so that the *Shipwright System Overview* and *Shipwright Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Shipwright RTO (recovery time objective) | 168 minutes |
| Shipwright RPO (recovery point objective) | 2 hours 35 minutes |

The Shipwright RTO runs from the moment the incident manager declares a disaster to the point at which engineers can commit, build and deploy through the platform in the surviving region. The Shipwright RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Repositories replicate to the second region on a short interval, and the artifact registry replicates in the same way. The pipeline controller and runners are defined as code and are redeployed in the surviving region. Because Shipwright is the tool normally used to redeploy platforms, a minimal break-glass deployment path exists for tier 1 fixes, using pre-staged scripts and artifacts approved under the *Technology Change Management Standard* emergency path.

## Dependencies

Shipwright can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Skyward and its second region (see the *Skyward Disaster Recovery and Resilience Plan*)
- Helm for single sign-on
- Deckhand for change records, with the manual fallback if it is also down
- The secrets manager
- The pre-staged break-glass deployment kit

## Recovery sequence

1. The incident manager declares the disaster and the Head of Application Engineering decides whether tier 1 fixes are in flight.
2. The cloud platform team confirms the surviving region's capacity.
3. The platform team promotes the replicated repositories and registry.
4. The pipeline controller and runners are redeployed from the code definitions.
5. Pipelines are re-enabled in priority order and recent builds are verified against the registry.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 22 November 2025
- **Scope:** a regional failover of the repositories, registry and pipeline controller to the second region with builds run from the replicated source.
- **Result:** Shipwright recovered in 172 minutes, over the objective (172 minutes against 168 minutes).
- **Observation:** The recovery ran over the objective because runner images were not replicated and had to be rebuilt in the surviving region.

## Open gaps

1. Runner images aren't replicated; the image pipeline should publish to both regions.
2. The break-glass deployment kit has not been used in an exercise since it was last updated.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is planned for the first half of FY2027, with runner images replicated.
