---
title: "Quay System Overview"
id: "quay-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-07-02
review: 2027-07-03
summary: "What Quay does (wealth), how it is built and run, and which systems it connects to."
systems: ["quay", "cloud-platform", "mooring-idp", "ballast", "gull", "market-data-hub"]
products: ["direct-investing"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["quay-recovery-plan"]
related: ["quay-runbook", "ballast-system-overview", "gull-system-overview", "mooring-idp-system-overview", "market-data-hub-system-overview"]
---

# Quay System Overview

## Purpose

Quay is the direct investing platform: web and mobile self-directed trading, order routing and market data display for Juniper Direct Investing clients. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Wealth Management | Business owner; accepts risk for the platform |
| Head of Direct Investing | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Direct investing clients on web and mobile.
- Direct investing client service staff.
- Market data and operations teams.
- Compliance staff who monitor trading.

## Architecture and hosting

Quay is built in-house on **Skyward** in two Canadian regions. Clients sign in with Mooring, view market data from Ticker, place orders that are routed to the exchanges and recorded in Ballast. Containerized services scale up for market open.

Quay is hosted on **Skyward**, the public-cloud landing zone in two Canadian regions (see the *Skyward System Overview*). It sits in the **Wealth** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Ballast | Both | Orders and fills out; positions in |
| Gull | Both | Mobile experience and shared sessions |
| Mooring | In | Authentication |
| Ticker | In | Real-time and reference market data |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Quay holds client orders, watch lists and preferences. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Direct Investing Platforms) provides 24x7 support during market hours. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Quay Operations Runbook*.

## Resilience

Quay's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Quay Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
