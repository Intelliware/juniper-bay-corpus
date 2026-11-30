---
title: "Fairway System Overview"
id: complaints-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.1"
effective: 2026-04-13
review: 2027-04-13
summary: "What Fairway, the complaint handling system, does, how it is hosted and what it connects to."
systems: [complaints, lighthouse, chorus, oprisk-grc]
policies: [complaint-handling-policy, fair-treatment, privacy-policy, cloud-standard]
related: [complaint-handling-policy, lighthouse-system-overview, chorus-system-overview, oprisk-grc-system-overview, fair-treatment]
---

# Fairway System Overview

## Purpose

Fairway records and manages client complaints from first contact to resolution. It captures complaints from branches, the contact centre, digital channels, mail and the ombudsman and regulators; classifies them by product, root cause and severity; routes them to a handler; tracks the stages and deadlines set in the *Complaint Handling Policy*; and produces the complaint reporting that goes to the Consumer Protection and Complaints Oversight unit, the Financial Consumer Agency of Canada and the securities regulators' self-regulatory organization. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Compliance Officer | Business owner |
| Head of Consumer Protection and Complaints Oversight | Process owner; reporting and root cause analysis |
| Head of the Contact Centre | Frontline complaint intake |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

Complaint handlers in each division, branch and contact-centre staff who log complaints, divisional complaint leads, Compliance analysts and the Ombudsman office. Access is by division, with senior handlers able to see escalated cases.

## Architecture and hosting

Fairway is a software-as-a-service application hosted by the vendor in Canada. Workflows are configured separately for retail, wealth, insurance and commercial complaints, because the regulatory timelines and reporting differ. Letters to clients are generated from templates approved by Compliance. Single sign-on is through Helm.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lighthouse | Both | Client and account context in; complaint history shown in the client view |
| Chorus | In | Complaints logged during calls, with the call reference |
| Bulwark | Out | Complaints that indicate control failures or conduct issues |

## Data

Fairway holds personal information, financial details and, often, sensitive circumstances such as vulnerability or hardship. It is treated as **Confidential – Client** under the *Data Classification and Handling Standard* and is subject to the *Fair Treatment of Customers and Vulnerable Clients Policy*. Complaint records are retained under the *Records Management and Retention Policy*.

## Support and change

Regulatory reporting changes are scheduled by Compliance with Application Engineering. Releases from the vendor are tested before production. The vendor is managed under the *Third-Party Risk Management Policy*.

## Resilience

Fairway depends on the vendor's recovery arrangements, reviewed annually by Technology Resilience. As a tier 3 system it has no separate Juniper Bay disaster recovery plan; during an outage, complaints are logged on a controlled offline form and keyed in later so regulatory deadlines are still met.
