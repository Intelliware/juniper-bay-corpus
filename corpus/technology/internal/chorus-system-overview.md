---
title: "Chorus System Overview"
id: "chorus-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-08-18
review: 2027-08-19
summary: "What Chorus does (contact centre), how it is built and run, and which systems it connects to."
systems: ["chorus", "network", "helm-iam", "lighthouse", "salvage", "mooring-idp", "verity"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["chorus-recovery-plan"]
related: ["chorus-runbook", "lighthouse-system-overview", "salvage-system-overview", "mooring-idp-system-overview", "verity-system-overview"]
---

# Chorus System Overview

## Purpose

Chorus is the contact-centre platform: telephony, IVR, call routing, call recording and the agent desktop for the Retail, Wealth and Collections contact centres. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Contact Centres | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Contact-centre agents in the retail, wealth and collections centres.
- Supervisors and workforce management teams.
- Quality assurance and compliance staff who review recordings.
- Clients, who use the IVR and call routing.

## Architecture and hosting

Chorus is a software-as-a-service contact-centre platform operated by the provider across two Canadian regions. It provides telephony, IVR, skills-based routing, call recording and the agent desktop. Callers authenticate through **Mooring**, and the agent desktop opens the client record in Lighthouse. Dialler campaigns for collections come from Salvage.

Chorus is delivered as software as a service. The provider operates the platform and its infrastructure in Canada; Juniper Bay owns configuration, integrations, access and the provider relationship. It sits in the **Contact centre** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lighthouse | Both | Screen pop and interaction logging |
| Salvage | Both | Dialler campaigns out, call outcomes back |
| Mooring | Out | Caller authentication |
| Verity | Both | Voice and identity checks for higher-risk requests |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Chorus holds call recordings, call metadata, IVR session data and agent performance data. Recordings are classified **Confidential – Client** and retained under the *Records Management and Retention Policy*.

## Support and change

Application Engineering (Contact Centre Platforms) manages configuration; the provider operates the platform. The Contact Centre duty manager is the business contact during incidents. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Chorus Operations Runbook*.

## Resilience

Chorus's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Chorus Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
