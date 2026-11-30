---
title: "Estatewise System Overview"
id: "estatewise-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "3.3"
effective: 2026-05-17
review: 2027-05-18
summary: "What Estatewise does (trust), how it is built and run, and which systems it connects to."
systems: ["estatewise", "ballast", "anchor"]
products: ["estate-services"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
related: ["ballast-system-overview", "anchor-system-overview"]
---

# Estatewise System Overview

## Purpose

Estate and trust administration for Juniper Bay Trust Company: trust accounting, beneficiaries and distributions. It is a **resilience tier 3** system: an outage is disruptive but can be worked around for a business day or more.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Wealth Management | Business owner; accepts risk for the platform |
| Head of Trust Services | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Trust officers and estate administrators.
- Trust accounting staff.
- Beneficiaries, through correspondence.
- Wealth operations.

## Architecture and hosting

Estatewise is a software-as-a-service platform for the administration of estates and trusts at Juniper Bay Trust Company. It records beneficiaries, trust accounting and distributions and exchanges data with Ballast for holdings.

Estatewise is delivered as software as a service. The provider operates the platform and its infrastructure in Canada; Juniper Bay owns configuration, integrations, access and the provider relationship. It sits in the **Trust** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Ballast | Both | Holdings and cash for trust accounts |
| Anchor | Out | Trust accounting postings |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Estatewise holds will, beneficiary and trust data. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Wealth Platforms) with provider support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Estatewise Operations Runbook* (not applicable to this lower-criticality platform; the service desk and application team follow the standard incident process).

## Resilience

As a tier 3 platform, Estatewise does not have a stand-alone recovery plan. Its recovery expectations are those set for its tier in the *Business Continuity and Disaster Recovery Standard*, and its business continuity arrangements are recorded in Lifeboat by the owning business.
