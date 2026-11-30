---
title: "Bulwark System Overview"
id: oprisk-grc-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-05-11
review: 2027-05-11
summary: "What Bulwark, the governance, risk and compliance platform, does, how it is hosted and what it connects to."
systems: [oprisk-grc, service-desk, vendor-risk, crewlist, privacy-tool]
policies: [operational-risk-framework, regulatory-compliance-mgmt, enterprise-risk-mgmt-framework, cloud-standard]
related: [operational-risk-framework, vendor-risk-system-overview, complaints-system-overview, audit-mgmt-system-overview, bcm-tool-system-overview]
---

# Bulwark System Overview

## Purpose

Bulwark is the governance, risk and compliance platform for the second line of defence and for the first-line risk teams. It holds the risk and control library, supports risk and control self-assessments (RCSAs), records operational loss events and near misses, tracks issues and remediation actions, holds key risk indicators and their thresholds, and manages policy attestations by employees. It is the system of record for the *Operational Risk Management Framework* and supports the *Regulatory Compliance Management Framework*. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Risk Officer | Business owner |
| Head of Operational Risk | Framework owner and primary administrator |
| Head of Regulatory Compliance Management | Compliance obligations and control testing |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

Operational risk officers in every division, control owners, business managers who complete assessments, Internal Audit (read-only) and, for attestations, every employee. Reports to the Operational Risk Committee and the Enterprise Risk Committee are produced from Bulwark.

## Architecture and hosting

Bulwark is a software-as-a-service platform hosted by the vendor in Canada. Application Engineering and Operational Risk configure workflows, forms and reports. Users sign in through Helm. A data export feeds the risk data mart in Tributary for enterprise reporting. The vendor operates the platform and provides a tested backup and recovery service.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Deckhand | Both | Technology incidents and issues link to loss events and control failures |
| Convoy | Both | Third-party issues and risk ratings exchanged |
| Crewlist | In | Organisation, roles and managers for assessments and attestations |
| Fairway and Cloak | In | Complaints and privacy breach records that create loss events |
| Logbook | Both | Audit issues and remediation actions |

## Data

Bulwark holds risk assessments, loss event details and issues. Loss events can contain personal information or client references, so free text is restricted and reviewed. Data is classified under the *Data Classification and Handling Standard*. Key risk indicator thresholds are set by the Operational Risk Committee and are not in this document.

## Support and change

Releases follow the vendor's quarterly cycle and are tested by Operational Risk. Material changes to workflows are approved by the Head of Operational Risk and the Change Advisory Board. The vendor is managed under the *Third-Party Risk Management Policy*.

## Resilience

Bulwark depends on the vendor's recovery arrangements, which Technology Resilience reviews annually. As a tier 3 system it has no separate Juniper Bay disaster recovery plan; assessment deadlines are extended if an outage occurs near a reporting date.
