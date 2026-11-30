---
title: "Crewlist System Overview"
id: crewlist-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-05-28
review: 2027-05-28
summary: "What Crewlist does, how it holds employee records and which HR and access systems it connects to."
systems: [crewlist, helm-iam, payroll, anchor]
policies: [bcm-standard, change-mgmt-standard, data-classification, privacy-policy, third-party-risk-policy, access-control-standard]
related: [helm-iam-system-overview, payroll-system-overview, anchor-system-overview]
---

# Crewlist System Overview

## Purpose

Crewlist is the bank's human capital management system. It is the record of employees: personal and employment details, organization structure, compensation, performance reviews and learning. Joiner, mover and leaver events from it drive access in Helm and pay in Payline. If it is unavailable, HR can't process changes and downstream systems operate on the last data received. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Human Resources Officer | Business owner; accepts risk for the platform |
| Head of HR Operations | Employee data standards and HR processes |
| Head of Total Rewards | Compensation and benefits rules |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Manages the network links used by the integrations |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **HR Operations and HR business partners**.
- **Managers**, who approve changes and run performance cycles.
- **Employees**, who view and update their own information.
- **Talent Acquisition**, who hand over new hires from Signal Hill.

## Architecture and hosting

Crewlist is a SaaS product hosted by the vendor. The bank configures workflows, security roles and integrations. A nightly integration sends employee changes to Helm for access provisioning and to Payline for payroll; an organization feed goes to Anchor for cost centre mapping; and new hire data comes from Signal Hill. Single sign-on uses Helm.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Helm | Out | Joiner, mover and leaver events and organization structure; single sign-on in |
| Payline | Out | Employee, compensation, time and absence and bank details for each pay cycle |
| Anchor | Out | Cost centre and organization mappings |

## Data

Crewlist holds employee personal information, including social insurance numbers, home addresses, compensation, performance and absence information. The data is classified **Confidential – Internal** and is subject to the *Enterprise Privacy Policy*. Role-based access limits who can see compensation and sensitive records.

## Support and change

Application Engineering administers the integrations; the vendor operates the service under a service agreement managed under the *Third-Party Risk Management Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the service desk knowledge base.

## Resilience

Crewlist is a **resilience tier 3** system. Employees can still be paid and can still access systems on the last data received, so a short outage is tolerable. Recovery arrangements are recorded in Lifeboat under the *Business Continuity and Disaster Recovery Standard* and reviewed each year by the technology owner.
