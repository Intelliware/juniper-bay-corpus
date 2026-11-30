---
title: "Infrastructure and Cloud: Unit Overview"
id: "technology-infrastructure-and-cloud-overview"
division: "technology"
classification: "internal"
doc_type: "unit-overview"
owner: "Head of Infrastructure and Cloud"
version: "2.0"
effective: 2026-02-16
review: 2027-02-16
summary: "What the Infrastructure and Cloud unit does: mandate, services, teams, processes, systems and contacts."
systems: [mainframe, private-cloud, cloud-platform, network, atm-fleet]
related: [cloud-standard, technology-infrastructure-and-cloud-procedure, mainframe-modernization-charter, cloud-migration-wave-3-charter]
---

# Infrastructure and Cloud: Unit Overview

## Mandate

Infrastructure and Cloud provides the compute, storage, network and hosting platforms that Juniper Bay's applications run on. It operates the Bedrock mainframe, the Drydock private cloud, the Skyward public cloud landing zone, Tideline Network and the Shoreline ATM fleet infrastructure.

## Services

- **Mainframe operations.** Bedrock platform management, capacity and operating system lifecycle.
- **Private cloud.** Virtualised compute and storage in the data centres on Drydock.
- **Public cloud.** The Skyward landing zone: account provisioning, guardrails, shared services and cost reporting.
- **Network.** Data centre, branch, wide-area and internet connectivity, DNS and load balancing.
- **End-user and branch technology.** Workstations, branch hardware and ATM devices.
- **Data centre services.** Facilities, power and the failover capability between the primary data centres.

## Teams

| Team | Responsibility |
|---|---|
| Mainframe Platform | Bedrock operating system, storage, middleware |
| Cloud Platform | Skyward and Drydock engineering |
| Network Engineering | Tideline Network, DNS, perimeter |
| Site Reliability | Monitoring, capacity and automation |
| Branch and Device Engineering | Branch and ATM devices |
| Data Centre Operations | Facilities and hardware |

## Key processes

Account vending (see the *Public Cloud Account Provisioning Procedure*); capacity planning each quarter; patching in coordinated maintenance windows; hardware lifecycle; cloud cost reviews; participation in the Change Advisory Board and recovery tests.

## Service levels

Standard requests such as new virtual servers are fulfilled within five working days; cloud accounts within two working days where the request is complete. Severity 1 incidents are answered by an on-call engineer within 15 minutes.

## Contacts

Application teams use the Deckhand service catalogue. Architecture queries go to the cloud architect in Enterprise Architecture. Urgent faults go to the service desk, which pages the on-call teams.
