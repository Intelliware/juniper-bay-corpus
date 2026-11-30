---
title: "Creditor Link System Overview"
id: "creditor-link-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.4"
effective: 2026-09-16
review: 2027-09-17
summary: "What Creditor Link does (insurance), how it is built and run, and which systems it connects to."
systems: ["creditor-link", "private-cloud", "keelson", "mooring-servicing", "cardinal", "claimsdesk"]
products: ["creditor-mortgage", "creditor-loc", "card-balance-protection"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
related: ["keelson-system-overview", "mooring-servicing-system-overview", "cardinal-system-overview", "claimsdesk-system-overview"]
---

# Creditor Link System Overview

## Purpose

Creditor insurance enrolment and premium feeds from loan, mortgage and card systems. It is a **resilience tier 3** system: an outage is disruptive but can be worked around for a business day or more.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Insurance | Business owner; accepts risk for the platform |
| Head of Creditor Insurance | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Insurance operations staff.
- Lending operations staff.
- Finance staff for premium reconciliation.
- Compliance staff.

## Architecture and hosting

Creditor Link is built in-house on **Drydock**. It receives enrolment and premium information from lending, mortgage and card systems, calculates premiums and creates claim-ready records for ClaimsDesk.

Creditor Link is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Insurance** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Keelson | In | Enrolment and balance data for loans and lines |
| Mooring Servicing | In | Enrolment and balance data for mortgages |
| Cardinal | In | Enrolment and balance data for cards |
| ClaimsDesk | Out | Enrolment records for claims |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Creditor Link holds enrolment and premium records. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Insurance Platforms). Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Creditor Link Operations Runbook* (not applicable to this lower-criticality platform; the service desk and application team follow the standard incident process).

## Resilience

As a tier 3 platform, Creditor Link does not have a stand-alone recovery plan. Its recovery expectations are those set for its tier in the *Business Continuity and Disaster Recovery Standard*, and its business continuity arrangements are recorded in Lifeboat by the owning business.
