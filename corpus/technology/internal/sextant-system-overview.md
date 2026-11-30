---
title: "Sextant System Overview"
id: "sextant-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.2"
effective: 2025-12-24
review: 2026-12-25
summary: "What Sextant does (collateral), how it is built and run, and which systems it connects to."
systems: ["sextant", "private-cloud", "bayline", "fathom", "anchor"]
products: ["cre-lending", "commercial-term-loan", "fixed-mortgage"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["sextant-recovery-plan"]
related: ["sextant-runbook", "bayline-system-overview", "fathom-system-overview", "anchor-system-overview"]
---

# Sextant System Overview

## Purpose

Sextant keeps the bank's collateral and security records: property valuations, PPSA registrations, lien positions and renewal tracking for retail and commercial lending. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Business and Commercial Banking | Business owner; accepts risk for the platform |
| Head of Commercial Credit Operations | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Collateral operations staff.
- Commercial and retail credit underwriters.
- Real estate and corporate banking relationship teams.
- Legal and documentation staff.

## Architecture and hosting

Sextant is a licensed vendor package on **Drydock**. It records collateral, property valuations and security registrations, and submits and renews PPSA registrations and other charges with the provincial registries. It exchanges data with Bayline for mortgage collateral and with Fathom for commercial security.

Sextant is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Collateral** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Bayline | Both | Property valuations and charges for mortgages |
| Fathom | Both | Security packages for commercial facilities |
| Anchor | Out | Registration fees |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Sextant holds property and asset details, valuations and registrations tied to named borrowers. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Lending Platforms) with vendor support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Sextant Operations Runbook*.

## Resilience

Sextant's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Sextant Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
