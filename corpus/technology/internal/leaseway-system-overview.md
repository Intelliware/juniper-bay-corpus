---
title: "Leaseway System Overview"
id: "leaseway-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.0"
effective: 2025-11-06
review: 2026-11-07
summary: "What Leaseway does (equipment finance), how it is built and run, and which systems it connects to."
systems: ["leaseway", "fathom", "anchor", "sextant"]
products: ["equipment-finance"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
related: ["fathom-system-overview", "anchor-system-overview", "sextant-system-overview"]
---

# Leaseway System Overview

## Purpose

Equipment finance and leasing origination and servicing. It is a **resilience tier 3** system: an outage is disruptive but can be worked around for a business day or more.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Business and Commercial Banking | Business owner; accepts risk for the platform |
| Head of Equipment Finance | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Equipment finance originators and credit analysts.
- Lease servicing staff.
- Vendor and dealer partners through the portal.
- Finance staff for accounting.

## Architecture and hosting

Leaseway is a software-as-a-service platform for equipment finance and leasing. It covers origination, documentation, asset tracking, billing and end-of-term processing. The provider operates the platform in Canada and Juniper Bay configures products and integrations.

Leaseway is delivered as software as a service. The provider operates the platform and its infrastructure in Canada; Juniper Bay owns configuration, integrations, access and the provider relationship. It sits in the **Equipment finance** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Fathom | Both | Credit approvals for equipment finance |
| Anchor | Out | Lease accounting |
| Sextant | Out | Security registrations on leased assets |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Leaseway holds client details, asset and lease contract data. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Commercial Platforms) manages the provider relationship under the *Third-Party Risk Management Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Leaseway Operations Runbook* (not applicable to this lower-criticality platform; the service desk and application team follow the standard incident process).

## Resilience

As a tier 3 platform, Leaseway does not have a stand-alone recovery plan. Its recovery expectations are those set for its tier in the *Business Continuity and Disaster Recovery Standard*, and its business continuity arrangements are recorded in Lifeboat by the owning business.
