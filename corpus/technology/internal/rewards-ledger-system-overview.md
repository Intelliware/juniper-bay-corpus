---
title: "Rewards Ledger System Overview"
id: "rewards-ledger-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.3"
effective: 2026-09-10
review: 2027-09-11
summary: "What Rewards Ledger does (cards), how it is built and run, and which systems it connects to."
systems: ["rewards-ledger", "cloud-platform", "cardinal", "gull", "quay"]
products: ["travel-rewards-card", "cash-back-card"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
related: ["cardinal-system-overview", "gull-system-overview", "quay-system-overview"]
---

# Rewards Ledger System Overview

## Purpose

Points earning, redemption and partner fulfilment for the card rewards programmes. It is a **resilience tier 3** system: an outage is disruptive but can be worked around for a business day or more.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Cards | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Cards and rewards product teams who manage earn and redemption rules.
- Contact-centre agents who answer points questions.
- Clients, through the rewards screens in Gull.
- Partner fulfilment teams.

## Architecture and hosting

Rewards Ledger is built in-house on **Skyward**, the public cloud landing zone in two Canadian regions. It is a set of services and a relational ledger that records every points earn, redemption, expiry and adjustment as an immutable entry. Earn files arrive from Cardinal each night; redemption requests arrive from Gull and the Quay partner experiences.

Rewards Ledger is hosted on **Skyward**, the public-cloud landing zone in two Canadian regions (see the *Skyward System Overview*). It sits in the **Cards** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Cardinal | Both | Earn files in; redemption and balance updates out |
| Gull | Both | Points balance display and redemption requests |
| Quay | Out | Point-to-investment conversion offers |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Rewards Ledger holds points balances and transaction histories linked to client identifiers. It is classified **Confidential – Client**. It holds no card numbers.

## Support and change

Application Engineering (Card Platforms) provides support. Cloud operations is shared with Infrastructure and Cloud under the *Cloud Security and Adoption Standard*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Rewards Ledger Operations Runbook* (not applicable to this lower-criticality platform; the service desk and application team follow the standard incident process).

## Resilience

As a tier 3 platform, Rewards Ledger does not have a stand-alone recovery plan. Its recovery expectations are those set for its tier in the *Business Continuity and Disaster Recovery Standard*, and its business continuity arrangements are recorded in Lifeboat by the owning business.
