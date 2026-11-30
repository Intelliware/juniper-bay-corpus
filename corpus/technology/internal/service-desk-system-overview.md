---
title: "Deckhand System Overview"
id: service-desk-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of IT Service Management"
version: "1.0"
effective: 2026-07-11
review: 2027-07-11
summary: "What Deckhand does, how it manages incidents, problems, changes and the configuration database and which systems it connects to."
systems: [service-desk, lookout, helm-iam, bcm-tool]
policies: [bcm-standard, change-mgmt-standard, data-classification, incident-mgmt-standard, change-mgmt-standard, third-party-risk-policy]
refers_to: [service-desk-recovery-plan]
related: [service-desk-runbook, service-desk-recovery-plan, lookout-system-overview, helm-iam-system-overview, bcm-tool-system-overview]
---

# Deckhand System Overview

## Purpose

Deckhand is the IT service management platform. It records incidents, problems, changes and service requests, holds the configuration management database and provides the workflow behind the Change Advisory Board and the incident management process. If it is unavailable, the bank falls back to a manual incident log and email approvals for emergency changes. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner; accepts risk for the platform |
| Head of IT Service Management | Owns the platform, the processes and the configuration database |
| Head of Technology Resilience | Uses Deckhand and Lifeboat for resilience reporting |
| Head of IT Service Management | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Service desk agents** who log and triage incidents.
- **Support and engineering teams** who work tickets.
- **Change Advisory Board members** who review and approve changes.
- **All employees**, who raise requests through the employee portal.

## Architecture and hosting

Deckhand is a SaaS product hosted by the vendor. The bank configures workflows, forms and approval rules and integrates it with Helm for single sign-on and access request fulfilment, with Lookout for security incident tickets and with Lifeboat for business continuity records. A discovery service populates the configuration database from the bank's infrastructure.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lookout | Both | Security alerts that raise incident tickets; ticket status back |
| Helm | Both | Single sign-on in; access request tickets out and fulfilment status back |
| Lifeboat | Both | Business service and system data for continuity records; incident impact data |

## Data

Deckhand holds tickets, change records, configuration items and attachments. The content is classified **Confidential – Internal**, and agents are told not to attach client data. Records are retained under the *Records Management and Retention Policy*.

## Support and change

IT Service Management administers the product. The vendor operates the platform, with a service level agreement managed under the *Third-Party Risk Management Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Deckhand Operations Runbook*.

## Resilience

As a tier 2 service Deckhand is not on any client path, but its loss degrades incident coordination, so a manual fallback is rehearsed. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Deckhand Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
