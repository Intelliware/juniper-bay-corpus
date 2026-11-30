---
title: "Tradewind System Overview"
id: "tradewind-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-01-18
review: 2027-01-19
summary: "What Tradewind does (trade finance), how it is built and run, and which systems it connects to."
systems: ["tradewind", "private-cloud", "swift-gateway", "fathom", "breakwater", "current", "anchor"]
products: ["letters-of-credit", "supply-chain-finance"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["tradewind-recovery-plan"]
related: ["tradewind-runbook", "fathom-system-overview", "breakwater-system-overview", "current-system-overview", "anchor-system-overview"]
---

# Tradewind System Overview

## Purpose

Tradewind handles letters of credit, documentary collections, guarantees and supply-chain finance for commercial clients. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Business and Commercial Banking | Business owner; accepts risk for the platform |
| Head of Trade Finance | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Trade finance operations staff.
- Relationship managers.
- Compliance and sanctions operations, who review alerts.
- Clients indirectly, through documents and SWIFT messages.

## Architecture and hosting

Tradewind is a vendor package on **Drydock**. It issues and amends letters of credit and guarantees, processes documentary collections and supports supply-chain finance programmes. SWIFT messages move through the SWIFT Gateway and are screened by Breakwater.

Tradewind is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Trade finance** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Fathom | In | Credit approvals for trade facilities |
| Breakwater | Both | Sanctions screening requests and results |
| Current | Out | Payment instructions for settlements |
| Anchor | Out | Fee and commitment accounting |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Tradewind holds client trade documents, counterparties and pricing details. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Trade Platforms) with vendor support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Tradewind Operations Runbook*.

## Resilience

Tradewind's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Tradewind Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
