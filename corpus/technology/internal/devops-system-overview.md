---
title: "Shipwright System Overview"
id: devops-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-05-15
review: 2027-05-15
summary: "What Shipwright is, how it provides source control, builds and deployment pipelines and which platforms it delivers to."
systems: [devops, cloud-platform, private-cloud, service-desk]
policies: [bcm-standard, change-mgmt-standard, data-classification, sdlc-standard, change-mgmt-standard, vuln-mgmt-standard]
refers_to: [devops-recovery-plan]
related: [devops-runbook, devops-recovery-plan, cloud-platform-system-overview, private-cloud-system-overview, service-desk-system-overview]
---

# Shipwright System Overview

## Purpose

Shipwright is the software delivery platform. It provides source control, continuous integration and delivery pipelines, the artifact registry and security scanning for the bank's engineering teams. Every change to the bank's in-house systems and cloud platforms is built and deployed through it. If it is unavailable, planned releases stop; urgent fixes need a documented manual path. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner; accepts risk for the platform |
| Chief Information Security Officer | Owns the secure development controls under the *Secure Software Development Standard* |
| Head of Application Engineering | Technology owner and platform operations |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Software engineers** across all divisions.
- **Release managers** who run the deployment calendar.
- **Cyber Security** who review scan results.
- **Platform teams** who deploy infrastructure as code.

## Architecture and hosting

Shipwright is built and maintained in-house, hosted in the Skyward public-cloud landing zone, in two Canadian regions. Shipwright is built in-house on the Skyward public cloud. Source repositories sit behind single sign-on from Helm; pipelines run on elastic build runners; every build produces artifacts stored in a registry with signed provenance; and scanning stages check dependencies, code, container images and infrastructure definitions. Deployment stages push to Skyward and to Drydock, and change records are created in Deckhand.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Skyward | Both | Deployments to Skyward; infrastructure as code definitions |
| Drydock | Out | Deployments to Drydock workloads |
| Deckhand | Both | Change records created and updated by pipelines; approval status back |

## Data

Shipwright holds source code, build logs, signed artifacts and scan results. Source code is classified **Confidential – Internal**. Secrets are held in the secrets manager, not in repositories, and secret scanning blocks commits that contain credentials.

## Support and change

Application Engineering runs the platform with a platform team on call. Engineering teams own their own pipelines. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Shipwright Operations Runbook*.

## Resilience

A tier 2 platform whose loss does not stop client services but can block urgent fixes, so a documented break-glass path is part of its recovery plan. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Shipwright Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
