---
title: "Skyward System Overview"
id: cloud-platform-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Infrastructure and Cloud"
version: "3.0"
effective: 2026-02-17
review: 2027-02-17
summary: "What Skyward does, how it provides the public-cloud landing zone and which platforms run on it."
systems: [cloud-platform, gull, tributary, estuary, api-gateway]
products: [mobile-app, online-banking]
policies: [bcm-standard, change-mgmt-standard, data-classification, cloud-standard, third-party-risk-policy, cryptography-standard]
refers_to: [cloud-platform-recovery-plan]
related: [cloud-platform-runbook, cloud-platform-recovery-plan, gull-system-overview, tributary-system-overview, estuary-system-overview]
---

# Skyward System Overview

## Purpose

Skyward is the bank's public-cloud landing zone, in two Canadian regions. It provides the accounts, networking, guardrails, identity integration and managed Kubernetes clusters on which the digital channels, the data platform, the AI platform and the API gateway run. The bank's *Cloud Security and Adoption Standard* is enforced through it. If it is unavailable in one region, workloads must run in the other. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner; accepts risk for the platform |
| Head of Infrastructure and Cloud | Owns the landing zone and the cloud platform team |
| Chief Information Security Officer | Owns the cloud security guardrails |
| Head of Infrastructure and Cloud | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Application engineering teams** who deploy on the platform.
- **Data and Analytics teams** running Tributary and Estuary.
- **Digital Banking** teams running Gull and Shorefront back ends.
- **Cyber Security** who manage guardrails and monitor posture.

## Architecture and hosting

Skyward is built and maintained in-house, hosted across two Canadian regions of a public cloud provider. Skyward is built in-house on a public cloud provider's infrastructure. Each region contains a hub network, a set of workload accounts separated by environment and a shared services layer for logging, secrets and certificate management. Guardrails are enforced as code: policies prevent public storage, require encryption with keys managed under the *Cryptography and Key Management Standard* and restrict regions to the two Canadian ones. Managed Kubernetes clusters host containers, with delivery through Shipwright.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Gull | Out | Hosting for the mobile app back end |
| Tributary | Out | Hosting for the data platform |
| Estuary | Out | Hosting for the AI platform |
| Causeway | Out | Hosting for Causeway |

## Data

Skyward itself holds configuration, policy definitions, audit logs and keys; the workloads on it hold client data. All client data must stay in the Canadian regions and be encrypted with bank-controlled keys, under the *Cloud Security and Adoption Standard*.

## Support and change

Infrastructure and Cloud operates the platform. Individual application teams are responsible for their own workloads on it, and the cloud provider is a third party under the *Third-Party Risk Management Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Skyward Operations Runbook*.

## Resilience

Because multiple tier 1 and tier 2 systems depend on Skyward, it is built so a whole region can be lost without a platform rebuild. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Skyward Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
