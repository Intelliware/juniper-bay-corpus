---
title: "Signal Hill System Overview"
id: recruit-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "4.1"
effective: 2026-09-22
review: 2027-09-22
summary: "What Signal Hill does, how it supports recruiting and how it hands new hires to Crewlist."
systems: [recruit, crewlist]
policies: [bcm-standard, change-mgmt-standard, data-classification, privacy-policy, background-screening, accessibility-policy, third-party-risk-policy]
related: [crewlist-system-overview]
---

# Signal Hill System Overview

## Purpose

Signal Hill is the applicant tracking and recruiting system. It holds job requisitions, applications, interview schedules and offers, and hands new hire data to Crewlist when an offer is accepted. It is a **resilience tier 4** system, with the lowest recovery expectations, since recruiting activity can pause for some days without harm to clients or the bank's operations.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Human Resources Officer | Business owner; accepts risk for the platform |
| Head of Talent Acquisition | Recruiting processes and requisition rules |
| Head of Inclusion and Accessibility | Accessibility of the candidate experience under the *Accessibility Policy* |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Manages the network links used by the integration |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Recruiters and sourcers**.
- **Hiring managers**, who review candidates and give feedback.
- **Candidates**, who apply through the careers site.
- **Background screening teams**, who receive consent and candidate data under the *Background Screening Standard*.

## Architecture and hosting

Signal Hill is a SaaS product hosted by the vendor. The bank configures requisition workflows, templates and the careers site and integrates it with Crewlist for the hand-over of new hires. Single sign-on for staff uses the workforce identity platform; candidates have their own accounts with the vendor.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crewlist | Out | New hire records on offer acceptance; requisition and position data in |

## Data

Signal Hill holds candidate applications, résumés, interview notes and offers. This is personal information, classified **Confidential – Internal**, with retention limits set under the *Records Management and Retention Policy* and consent handled under the *Enterprise Privacy Policy*.

## Support and change

Application Engineering administers the integration and the vendor operates the service under a service agreement. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the service desk knowledge base.

## Resilience

Signal Hill needs no tested recovery exercise; the vendor's own continuity commitments apply, and recruiting continues by email and spreadsheet if the service is out for more than a day. Recovery arrangements are recorded in Lifeboat under the *Business Continuity and Disaster Recovery Standard* and reviewed each year by the technology owner.
