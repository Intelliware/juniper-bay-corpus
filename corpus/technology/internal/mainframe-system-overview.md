---
title: "Bedrock System Overview"
id: mainframe-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Infrastructure and Cloud"
version: "2.1"
effective: 2026-04-13
review: 2027-04-13
summary: "What Bedrock is, how the mainframe environment hosts the core banking systems and which systems run on it."
systems: [mainframe, tidewater, keelson, mooring-servicing]
products: [everyday-chequing, fixed-mortgage, personal-loan]
policies: [bcm-standard, change-mgmt-standard, data-classification, bcm-standard, change-mgmt-standard]
refers_to: [mainframe-recovery-plan]
related: [mainframe-runbook, mainframe-recovery-plan, tidewater-system-overview, keelson-system-overview, mooring-servicing-system-overview]
---

# Bedrock System Overview

## Purpose

Bedrock is the mainframe environment. It hosts Tidewater, Keelson and Mooring Servicing, which together are the system of record for the bank's deposits, consumer loans and mortgage servicing. It provides processing, storage, batch scheduling and transaction processing regions. If Bedrock is unavailable, the bank's core systems of record are unavailable. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner; accepts risk for the platform |
| Group Head, Personal Banking | Business owner of the systems it hosts |
| Head of Application Engineering | Owns the applications that run on it |
| Head of Infrastructure and Cloud | Technology owner; development and third-line support |
| Head of Technology Resilience | Runs the exercise programme for site switch rehearsals |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Mainframe operations** who run the batch and regions.
- **Application support teams** for Tidewater, Keelson and Mooring Servicing.
- **Capacity and performance analysts**.
- **The Mainframe Modernization programme** team planning the migration off the platform.

## Architecture and hosting

Bedrock is a licensed vendor package, hosted in the two primary data centres. Bedrock is a vendor package on mainframe systems in the two primary data centres, run as a coupled pair. Each site has logical partitions for production transaction regions, batch and test, and storage is replicated between sites with monitored lag. A workload scheduler controls batch with dependency and checkpoint restart. Application traffic reaches the transaction regions through Slipway and Causeway.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tidewater | Out | Hosts the deposit platform's regions and batch |
| Keelson | Out | Hosts the consumer lending servicing regions and batch |
| Mooring Servicing | Out | Hosts mortgage servicing regions and batch |

## Data

Bedrock holds the datasets of the systems it hosts, which are among the bank's most sensitive records and are classified **Confidential – Client**. Privileged mainframe access is granted by session through Helm; the *Mainframe Modernization: Programme Charter* governs the plan to reduce dependence on the platform.

## Support and change

Infrastructure and Cloud runs mainframe operations around the clock. Application Engineering supports the applications. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Bedrock Operations Runbook*.

## Resilience

Mainframe recovery is the longest dependency chain in the bank's recovery plans, which is why its own plan is rehearsed more often than most. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Bedrock Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
