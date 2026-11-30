---
title: "Skyward Disaster Recovery and Resilience Plan"
id: cloud-platform-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Infrastructure and Cloud"
version: "2.0"
effective: 2026-07-14
review: 2027-07-14
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Skyward."
systems: [cloud-platform, gull, tributary, estuary, api-gateway]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [cloud-platform-system-overview, cloud-platform-runbook, gull-recovery-plan, tributary-recovery-plan, estuary-recovery-plan]
---

# Skyward Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Skyward is recovered after the loss of its production environment or of a data centre or region. Skyward spans two Canadian regions; the plan covers the loss of a region, loss of the hub network and loss of the cluster control plane. It is a **confidential** document. Recovery objectives and test results are held here so that the *Skyward System Overview* and *Skyward Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Skyward RTO (recovery time objective) | 90 minutes |
| Skyward RPO (recovery point objective) | 36 seconds |

The Skyward RTO runs from the moment the incident manager declares a disaster to the point at which platform services and the clusters are available in the surviving region and the hub network connections are carrying traffic. The Skyward RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Each region has a full copy of the hub network, shared services and cluster capacity, defined as code and deployed from Shipwright. Platform state such as policy and configuration is stored in a repository outside the cloud as well. Hosted workloads decide their own recovery strategy: stateless services run in both regions and stateful ones replicate by their own means. Skyward's own recovery is to confirm that the surviving region can carry the load and to scale clusters there.

## Dependencies

Skyward can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The cloud provider's service in the surviving region
- Tideline Network hub links to the primary data centres (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Shipwright, which holds the code that rebuilds platform components (see the *Shipwright Disaster Recovery and Resilience Plan*)
- Helm for privileged access
- The key management service and the bank's key custodians

## Recovery sequence

1. The incident manager declares a regional disaster.
2. The cloud platform team confirms the surviving region's capacity and quota.
3. Clusters in the surviving region are scaled to the failover size.
4. Workload owners execute their own recovery steps in dependency order, guided by the incident manager.
5. Network routing and DNS are updated to point to the surviving region.

The technology owner, the Head of Infrastructure and Cloud, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 8 August 2026
- **Scope:** a regional failover exercise in which the surviving region carried the digital channel back ends, the data platform ingestion and the API gateway.
- **Result:** Skyward recovered in 86 minutes, inside the objective (86 minutes against 90 minutes).
- **Observation:** Platform components were recovered inside the objective. Two workloads needed a quota increase in the surviving region, which required a provider request.

## Open gaps

1. Capacity quotas in the second region are set for normal load, not failover load; the provider has been asked to pre-approve higher quotas.
2. Rebuilding the platform from code in a third region has not been exercised.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 with pre-approved quotas.
