---
title: "Tideline Network System Overview"
id: network-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Infrastructure and Cloud"
version: "2.0"
effective: 2026-05-21
review: 2027-05-21
summary: "What the Tideline Network is, how it connects data centres, branches and the internet and which systems depend on it."
systems: [network, atm-fleet, teller-one]
policies: [bcm-standard, change-mgmt-standard, data-classification, info-security-policy, cryptography-standard]
refers_to: [network-recovery-plan]
related: [network-runbook, network-recovery-plan, atm-fleet-system-overview, teller-one-system-overview]
---

# Tideline Network System Overview

## Purpose

The Tideline Network is the enterprise network: the data-centre fabric, the branch wide-area network, the internet edge and the protection against distributed denial-of-service attacks. It carries traffic between the two primary data centres, to branches and ATMs, to the cloud regions, to Payments Canada and the card networks and to the internet. If it fails, other systems can be healthy yet unreachable. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner; accepts risk for the platform |
| Head of Infrastructure and Cloud | Owns the network and network operations |
| Chief Information Security Officer | Owns the perimeter and segmentation standards |
| Head of Infrastructure and Cloud | Technology owner; development and third-line support |
| Head of Technology Resilience | Runs resilience exercises that involve network paths |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Network operations** who run and monitor the network.
- **Branch and ATM staff** who depend on branch connectivity.
- **All application teams** whose systems use network services.
- **Cyber Security**, who manage firewalls and segmentation.

## Architecture and hosting

Tideline Network is built and maintained in-house, hosted on-premises in the two primary data centres. The Tideline Network is built and operated in-house. The data-centre fabric is a leaf-and-spine design with redundant links between the two primary data centres on diverse physical routes. Branch connectivity uses a primary circuit and a backup circuit from different carriers, with automatic failover. The internet edge has redundant providers and a scrubbing service for volumetric attacks. Dedicated segments carry traffic to Payments Canada, the card networks and the secure SWIFT zone.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Shoreline ATM | Out | Connectivity for the ATM network |
| Teller One | Out | Branch connectivity for teller workstations |
| Data centres, cloud hubs and external partners | Both | Inter-site links, cloud hub connections and dedicated partner circuits |

## Data

The network carries all of the bank's traffic, which is encrypted in transit under the *Cryptography and Key Management Standard*. The network itself holds configuration, routing and flow data, classified **Confidential – Internal**. Flow logs are sent to Lookout.

## Support and change

Infrastructure and Cloud runs network operations around the clock. Carriers and equipment vendors are third-line support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Tideline Network Operations Runbook*.

## Resilience

Almost every other recovery plan assumes the network is available, so the plan for it concentrates on diverse paths rather than failover time. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Tideline Network Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
