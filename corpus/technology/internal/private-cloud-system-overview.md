---
title: "Drydock System Overview"
id: private-cloud-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Infrastructure and Cloud"
version: "2.2"
effective: 2026-08-21
review: 2027-08-21
summary: "What Drydock does, how it provides the private cloud in the two primary data centres and which platforms run on it."
systems: [private-cloud, esb, current, fathom]
policies: [bcm-standard, change-mgmt-standard, data-classification, cloud-standard, cryptography-standard]
refers_to: [private-cloud-recovery-plan]
related: [private-cloud-runbook, private-cloud-recovery-plan, esb-system-overview, current-system-overview, fathom-system-overview]
---

# Drydock System Overview

## Purpose

Drydock is the private cloud in the two primary data centres. It provides virtualization, the container platform and storage on which the bank's tier 1 and tier 2 packages and in-house systems run, among them Current, Beacon, Breakwater, Slipway, Helm and Lookout. If a Drydock cluster or storage array fails, every platform on it is affected, so it sits near the bottom of nearly every recovery sequence. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner; accepts risk for the platform |
| Head of Technology Resilience | Runs the resilience exercise programme and reports on test results |
| Head of Enterprise Architecture | Sets hosting patterns and capacity principles |
| Head of Infrastructure and Cloud | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Operates clusters, storage and backups |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Application engineering and platform teams** who request capacity and deploy on it.
- **Infrastructure operations** who run the clusters and storage.
- **Vendor and in-house application teams** whose systems are hosted.
- **Capacity planners** who forecast demand.

## Architecture and hosting

Drydock is built and maintained in-house, hosted on-premises in the two primary data centres. Drydock is built and operated in-house. Each data centre has compute clusters on a virtualization layer, a container platform for newer workloads and tiered storage arrays with synchronous replication between the two sites for tier 1 data and asynchronous replication for tier 2. A self-service portal provisions virtual machines and namespaces within approved patterns. Backup runs to a separate system with an immutable copy.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Slipway | Out | Hosting for Slipway clusters |
| Current | Out | Hosting for the payments hub |
| Fathom | Out | Hosting for commercial lending |
| Beacon, Breakwater, Helm, Lookout and other hosted systems | Out | Virtual machines, containers and storage |

## Data

Drydock holds the virtual disks and volumes of the systems it hosts, so it contains every kind of data in the bank. It is operated as **Confidential – Client** at the platform level; administrator access is through Helm privileged access and is recorded. Backups are encrypted with keys under the *Cryptography and Key Management Standard*.

## Support and change

Infrastructure and Cloud operates the platform around the clock. Hosted application teams are responsible for their own application-level recovery. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Drydock Operations Runbook*.

## Resilience

Drydock is the platform whose recovery paces many others, so it is recovered early and tested at the data-centre level. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Drydock Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
