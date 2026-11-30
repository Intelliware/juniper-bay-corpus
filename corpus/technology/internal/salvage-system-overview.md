---
title: "Salvage System Overview"
id: "salvage-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.4"
effective: 2026-01-15
review: 2027-01-16
summary: "What Salvage does (collections), how it is built and run, and which systems it connects to."
systems: ["salvage", "private-cloud", "keelson", "cardinal", "mooring-servicing", "lighthouse", "chorus"]
products: ["hardship-programme", "personal-loan", "credit-card"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["salvage-recovery-plan"]
related: ["salvage-runbook", "keelson-system-overview", "cardinal-system-overview", "mooring-servicing-system-overview", "lighthouse-system-overview"]
---

# Salvage System Overview

## Purpose

Salvage runs collections and recoveries for retail lending: delinquency queues, contact strategies, hardship arrangements and placement with collection agencies. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Collections and Recoveries | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Collections officers and team leaders in the Retail collections centres.
- Contact-centre agents on outbound collections campaigns through Chorus.
- Hardship specialists who set up arrangements under the Financial Hardship Programme.
- Collection agencies, through secure file exchange.

## Architecture and hosting

Salvage is a vendor package on **Drydock**. Delinquency feeds arrive overnight from Keelson, Cardinal and Mooring Servicing. A strategy engine assigns accounts to queues and treatment paths, and a dialler file is sent to Chorus before the morning shift. Agency placements and recalls move by managed file transfer.

Salvage is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Collections** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Keelson | In | Delinquency feed for personal loans, lines and overdrafts |
| Cardinal | In | Delinquency feed for cards |
| Mooring Servicing | In | Arrears and default feed for mortgages |
| Lighthouse | Out | Contact notes and arrangements for the client view |
| Chorus | Out | Dialler campaign files and call outcomes back |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Salvage holds contact history, arrears and hardship arrangement details. It is classified **Confidential – Client** and contains information that may relate to vulnerable clients, handled under the *Fair Treatment of Customers and Vulnerable Clients Policy*.

## Support and change

Application Engineering (Retail Platforms) with the vendor. Strategy changes are owned by Collections and approved under the *Retail Credit Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Salvage Operations Runbook*.

## Resilience

Salvage's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Salvage Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
