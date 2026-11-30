---
title: "Mariner KYC System Overview"
id: kyc-hub-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-01-22
review: 2027-01-22
summary: "What Mariner KYC does, how it holds client due diligence records and which systems it connects to."
systems: [kyc-hub, lighthouse, undertow, verity, compass, fathom]
products: [digital-onboarding, everyday-chequing, business-chequing]
policies: [bcm-standard, change-mgmt-standard, data-classification, kyc-standard, aml-atf-policy, privacy-policy]
refers_to: [kyc-hub-recovery-plan]
related: [kyc-hub-runbook, kyc-hub-recovery-plan, lighthouse-system-overview, undertow-system-overview, verity-system-overview]
---

# Mariner KYC System Overview

## Purpose

Mariner KYC is the client due diligence and know-your-client record. It holds identification details, beneficial ownership, risk ratings and periodic review dates for personal and business clients and drives review workflows. It supports the *Know Your Client Standard*. If it is unavailable, new accounts can be opened only under a documented contingency, and risk ratings and review tasks stall. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Anti-Money Laundering Officer | Business owner; accepts risk for the platform |
| Head of Compliance Systems | Rules for risk rating and review frequency |
| Head of Operations Centres | KYC remediation and review operations |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Branch and contact-centre staff** who verify identity and view the client's KYC status.
- **KYC Operations** who run periodic reviews and remediation.
- **Commercial bankers** who collect beneficial ownership information.
- **The Financial Intelligence Unit**, who use risk ratings in investigations.

## Architecture and hosting

Mariner KYC is built and maintained in-house, hosted on the Drydock private cloud in the two primary data centres. Mariner KYC is built in-house. A record service stores client due diligence data and its change history; a rating engine calculates a risk rating from client type, geography, product usage and screening outcomes; and a workflow tier schedules and tracks reviews. Onboarding systems write records on account opening, and Lighthouse reads status for client-facing staff.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lighthouse | Both | KYC status and risk rating to the client view; client profile updates in |
| Undertow | Both | Risk ratings out; alert outcomes and flags back |
| Verity | Both | Identity verification results in; review triggers out |
| Compass | Both | Commercial client ownership and relationship data |
| Fathom | Out | KYC status and refresh flags for commercial lending files |

## Data

Mariner KYC holds identity documents, source of funds and wealth declarations, beneficial ownership structures, risk ratings and review history. This is some of the bank's most sensitive personal information, classified **Confidential – Client** under the *Data Classification and Handling Standard*, and is subject to the *Enterprise Privacy Policy*.

## Support and change

Application Engineering develops and supports the platform; Compliance Systems owns the rating rules. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Mariner KYC Operations Runbook*.

## Resilience

Mariner KYC is on the account opening path, so its recovery has to keep pace with the branch and digital onboarding processes. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Mariner KYC Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
