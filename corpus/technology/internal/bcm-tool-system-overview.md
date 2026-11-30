---
title: "Lifeboat System Overview"
id: bcm-tool-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Technology Resilience"
version: "2.0"
effective: 2026-04-27
review: 2027-04-27
summary: "What Lifeboat, the business continuity and operational resilience planning system, does, how it is hosted and what it connects to."
systems: [bcm-tool, service-desk, oprisk-grc]
policies: [bcm-standard, operational-resilience-framework, cloud-standard, data-classification]
related: [bcm-standard, operational-resilience-framework, service-desk-system-overview, oprisk-grc-system-overview, technology-technology-resilience-procedure]
---

# Lifeboat System Overview

## Purpose

Lifeboat is the planning and tracking system for business continuity and operational resilience. Technology Resilience and the business continuity coordinators in each division use it to record business impact analyses, identify and map critical operations and the people, processes, technology, facilities and third parties they rely on, maintain business continuity and recovery plans, schedule and record exercises, and track gaps until they are closed. It implements the planning requirements of the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Operating and Technology Officer | Business owner |
| Head of Technology Resilience | Process owner and administrator |
| Divisional business continuity coordinators | Maintain their division's plans and impact analyses |
| Head of Application Engineering | Technology support |

## Users

Technology Resilience analysts, coordinators in each division, incident managers who consult plans during a major incident, Operational Risk and Internal Audit. Reports on exercise results and open gaps go to the Technology and Cyber Risk Committee, the Operational Risk Committee and the Risk Committee of the Board.

## Architecture and hosting

Lifeboat is a software-as-a-service application hosted by the vendor in Canada, with sign-on through Helm. It has a library of impact analysis questionnaires, a dependency map that links critical operations to the application inventory, plan templates, an exercise calendar and a gap register. Applications and their resilience tiers are synchronised from the configuration database in Deckhand, so that the tier of each system in Lifeboat agrees with the inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Deckhand | In | Application inventory, tiers and ownership from the configuration database |
| Bulwark | Out | Resilience gaps and overdue exercises as operational risk issues |

The confidential recovery objectives and test results for each system are held in each system's own disaster recovery plan; Lifeboat holds the registers that track them and does not duplicate the figures in its general reports.

## Data

Lifeboat holds continuity plans with contact details of staff and the vendors' emergency contacts, and descriptions of critical operations. Contact data is personal information; plans are classified at the level of the most sensitive content under the *Data Classification and Handling Standard*. A printable and offline copy of the incident management team's contact list is kept up to date for use in a major incident.

## Support and change

Releases follow the vendor's schedule. Changes to templates are approved by the Head of Technology Resilience. Support requests go through Deckhand.

## Resilience

Because Lifeboat holds the plans used in a crisis, Technology Resilience keeps exported copies of critical plans outside the system. Lifeboat itself is tier 3 and has no separate disaster recovery plan.
