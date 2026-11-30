---
title: "Crow's Nest System Overview"
id: collab-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Infrastructure and Cloud"
version: "2.5"
effective: 2026-04-13
review: 2027-04-13
summary: "What Crow's Nest, the workforce collaboration suite, provides, how it is hosted and what it connects to."
systems: [collab, helm-iam, records, comms-surveillance, network]
policies: [cloud-standard, data-classification, records-retention, bcm-standard]
refers_to: [collab-recovery-plan]
related: [collab-runbook, helm-iam-system-overview, comms-surveillance-system-overview, records-system-overview, intranet-system-overview]
---

# Crow's Nest System Overview

## Purpose

Crow's Nest is the bank's workforce productivity and collaboration suite: email and calendars, chat and channels, online meetings and calling, document creation and file sharing. It is used by nearly all of the bank's employees and is the default place where internal work is discussed, which makes it important for operations, for supervision and for records. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner |
| Head of Infrastructure and Cloud | Technology owner and service owner |
| Chief Information Security Officer | Security configuration and data loss prevention rules |
| Head of IT Service Management | Support model and service levels |
| Chief Compliance Officer | Owner of the supervision and capture requirements |

## Architecture and hosting

Crow's Nest is a software-as-a-service suite hosted by a provider in Canadian regions, reached over a dedicated connection on **Tideline Network** with an internet fallback. Identity is federated with **Helm**: sign-in, multi-factor authentication and conditional access are enforced there. Mail first passes the bank's mail security gateway. The tenant is configured by Infrastructure and Cloud under the *Cloud Security and Adoption Standard*, with retention and sensitivity labels applied from the *Data Classification and Handling Standard*.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Helm | In | Identity, groups and conditional access |
| Archive Bay | Out | Records declared from collaboration spaces and legal holds |
| Earshot | Out | Journal copy of email, chat and meeting messages for in-scope staff |
| Deckhand | Both | Support requests and incident links |

## Users

All employees and contractors with an account. Access to external guests, external sharing and recording of meetings follows rules set by the Chief Information Security Officer, and use is covered by the *Code of Business Conduct and Ethics* and the *Social Media and External Communications Policy*.

## Data

Crow's Nest holds a broad mix of business content, including **Confidential – Client** data. Sensitivity labels drive encryption and sharing limits, and retention periods follow the *Records Management and Retention Policy*. Chat messages aren't a substitute for records; important decisions are recorded in Archive Bay.

## Support and change

The provider releases changes continuously. Infrastructure and Cloud reviews roadmap items in a monthly service review and stages features through pilot groups before a wide rollout. Local configuration changes go through the Change Advisory Board. Daily operation is in the *Crow's Nest Operations Runbook*.

## Resilience

The provider's own recovery arrangements are supplemented by Juniper Bay's continuity channel, mail queuing and journalling. Objectives, the design and the latest test are in the confidential *Crow's Nest Disaster Recovery and Resilience Plan*.
