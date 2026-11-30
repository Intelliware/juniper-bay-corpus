---
title: "Cloak System Overview"
id: privacy-tool-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.4"
effective: 2026-03-30
review: 2027-03-30
summary: "What Cloak, the privacy management system, does, how it is hosted and what it connects to."
systems: [privacy-tool, tributary, oprisk-grc]
policies: [privacy-policy, data-governance-policy, data-classification, cloud-standard]
related: [privacy-policy, tributary-system-overview, oprisk-grc-system-overview, data-governance-policy, records-system-overview]
---

# Cloak System Overview

## Purpose

Cloak is the Privacy Office's management system. It keeps the inventory of how personal information is used across the bank (the record of processing), supports privacy impact assessments for new initiatives, receives and tracks client and employee access and correction requests, and records privacy breaches and the assessment of whether they create a real risk of significant harm. It supports the bank's obligations under PIPEDA and Quebec's Law 25 and the *Enterprise Privacy Policy*. It is a **resilience tier 4** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Privacy Officer | Business owner |
| Head of the Privacy Office | Process owner and primary administrator |
| Head of Data Governance | Link between the data inventory and Tributary |
| Head of Application Engineering | Technology owner |

## Users

Privacy Office analysts, divisional privacy leads, project teams that complete assessments, the Legal team for breach assessment and, for access requests, the contact-centre staff who log them. Data subjects don't have direct access; requests come through the established channels.

## Architecture and hosting

Cloak is a software-as-a-service application hosted by the vendor in Canada. It has an inventory module with mapped systems, purposes, data categories and retention; an assessment module with questionnaires and risk scoring; a case module for requests and breaches with statutory clocks; and a reporting module. Application Engineering configures forms, workflows and integrations with Helm for sign-on.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tributary | In | Data catalogue entries and lineage, used to seed and check the inventory |
| Bulwark | Out | Privacy incidents and control issues as operational risk events |

Access requests that need data from other systems are fulfilled by system owners, with the results attached to the case.

## Data

Cloak holds details of privacy requests and breaches, which can include personal information about individuals and descriptions of the affected data. Access to breach cases is limited to a named case team. Data is classified under the *Data Classification and Handling Standard*.

## Support and change

Releases follow the vendor's schedule. Changes to statutory clocks or to the breach risk assessment questions are Privacy Office changes approved by the Chief Privacy Officer. Support requests go through Deckhand.

## Resilience

Cloak relies on the vendor's resilience arrangements, reviewed annually by Technology Resilience. As a tier 4 system it has no separate disaster recovery plan. During an outage, the Privacy Office logs breaches and requests in a controlled register so that statutory deadlines are met, and keys them in later.
