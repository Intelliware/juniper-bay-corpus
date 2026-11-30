---
title: "Drydock Disaster Recovery and Resilience Plan"
id: private-cloud-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Infrastructure and Cloud"
version: "2.2"
effective: 2026-04-17
review: 2027-04-17
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Drydock."
systems: [private-cloud, esb, current, fathom]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [private-cloud-system-overview, private-cloud-runbook, esb-recovery-plan, current-recovery-plan, fathom-recovery-plan]
---

# Drydock Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Drydock is recovered after the loss of its production environment or of a data centre or region. Drydock spans both primary data centres; the plan covers loss of a cluster, loss of a storage array and loss of an entire data centre. It is a **confidential** document. Recovery objectives and test results are held here so that the *Drydock System Overview* and *Drydock Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Drydock RTO (recovery time objective) | 35 minutes |
| Drydock RPO (recovery point objective) | 52 seconds |

The Drydock RTO runs from the moment the incident manager declares a disaster to the point at which the virtualization control plane and storage at the surviving site are ready for hosted tier 1 workloads to be started under their own plans. The Drydock RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Tier 1 volumes replicate synchronously between sites, so a data-centre loss leaves a current copy at the surviving site. The surviving compute clusters keep reserved headroom for tier 1 workloads, but not for tier 2, which are restarted afterward as capacity allows. Recovery proceeds in layers: network and storage, then the virtualization control plane, then tier 1 workloads in an order set by the incident manager, then tier 2. Each hosted system's own plan takes over at the point its platform is available.

## Dependencies

Drydock can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Tideline Network inter-site links and the data-centre fabric (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Power and cooling at the surviving data centre, managed by facilities
- Helm and the break-glass route for privileged access (see the *Helm Disaster Recovery and Resilience Plan*)
- The backup system and its immutable copy
- Hardware vendor support contracts

## Recovery sequence

1. The incident manager declares a data-centre disaster and confirms the tier 1 recovery order.
2. Infrastructure and Cloud confirms network and power at the surviving site.
3. Storage is promoted to the surviving arrays and consistency is verified.
4. The virtualization control plane is brought up and tier 1 workloads become schedulable in the agreed order.
5. Tier 2 workloads are restarted as headroom allows and application owners take over validation.

The technology owner, the Head of Infrastructure and Cloud, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 4 July 2026
- **Scope:** a controlled loss of one data centre's compute and storage, with tier 1 workloads restarted at the other site in the agreed order.
- **Result:** Drydock recovered in 40 minutes, over the objective (40 minutes against 35 minutes).
- **Observation:** The platform recovery ran over the objective because the control plane needed a manual quorum reset and two clusters came up with stale host records.

## Open gaps

1. The control plane quorum reset is manual; automation is in the FY2027 plan.
2. Reserved headroom at each site covers tier 1 only; tier 2 recovery time depends on capacity that has not been sized.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is planned for the first half of FY2027, with the control plane automation in place.
