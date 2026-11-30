---
title: "Logbook System Overview"
id: audit-mgmt-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.7"
effective: 2026-04-06
review: 2027-04-06
summary: "What Logbook, the internal audit management system, does, how it is hosted and what it connects to."
systems: [audit-mgmt, oprisk-grc]
policies: [internal-audit-charter, records-retention, data-classification, cloud-standard]
related: [oprisk-grc-system-overview, internal-audit-charter, board-portal-system-overview, records-system-overview, vendor-risk-system-overview]
---

# Logbook System Overview

## Purpose

Logbook is Internal Audit's management system. It holds the audit universe and the risk-based annual plan, supports each engagement through planning, fieldwork, workpapers and review, records findings and management responses, and tracks the issues until they are verified as closed. It also produces the reports presented to the Audit Committee of the Board. It supports the independence and reporting lines in the *Internal Audit Charter*. It is a **resilience tier 4** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Auditor | Business owner |
| Head of Audit Methodology and Quality | Process owner; templates and quality review |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

Internal Audit staff, who see engagements they are assigned to. Business and control owners are given limited access to respond to findings and update action plans. The Audit Committee receives reports from the system through Quarterdeck rather than direct access.

## Architecture and hosting

Logbook is a software-as-a-service application hosted by the vendor in Canada, with sign-on through Helm. Access is segregated so that Internal Audit's working papers cannot be seen by the audited areas or by other technology administrators. A separate administrator group, independent of the first and second lines, holds the configuration rights, which protects the independence of the function.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Bulwark | Both | Risk and control data read for audit planning; audit issues shared with the risk function's issue register |

## Data

Logbook contains workpapers that may include extracts of client or employee data and security assessments. It is classified under the *Data Classification and Handling Standard* at the higher handling level, and test data copied into workpapers is minimised and masked where possible. Retention follows the *Records Management and Retention Policy* and the Internal Audit Charter.

## Support and change

Releases follow the vendor's schedule and are tested by Audit Methodology. Support requests are handled by a named group so that nobody outside Internal Audit sees engagement details. The vendor is managed under the *Third-Party Risk Management Policy*.

## Resilience

Logbook depends on the vendor's recovery arrangements, reviewed annually by Technology Resilience. As a tier 4 system it has no separate disaster recovery plan; auditors can continue fieldwork offline and sync their work when service returns.
