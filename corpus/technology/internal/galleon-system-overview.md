---
title: "Galleon System Overview"
id: "galleon-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.4"
effective: 2026-08-22
review: 2027-08-23
summary: "What Galleon does (asset management), how it is built and run, and which systems it connects to."
systems: ["galleon", "market-data-hub", "tiller", "custody-hub", "fund-admin"]
products: ["jb-mutual-funds", "jb-etfs"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["galleon-recovery-plan"]
related: ["galleon-runbook", "tiller-system-overview", "custody-hub-system-overview", "market-data-hub-system-overview", "fund-admin-system-overview"]
---

# Galleon System Overview

## Purpose

Galleon is the investment management platform for Juniper Bay Asset Management: order management, compliance rules and the fund accounting interface. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Wealth Management | Business owner; accepts risk for the platform |
| Chief Investment Officer, Juniper Bay Asset Management | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Portfolio managers at Juniper Bay Asset Management.
- Traders and operations staff.
- Compliance staff, who maintain rules.
- Fund accounting staff.

## Architecture and hosting

Galleon is a licensed vendor package hosted by the vendor. It supports order management, pre- and post-trade compliance rules and the interface to fund accounting. Market prices arrive from Ticker.

Galleon is a vendor package hosted and operated by the vendor in Canada. Juniper Bay owns the connections, configuration and the relationship. It sits in the **Asset management** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tiller | In | Orders from managed portfolios |
| Custody Hub | Out | Settlement instructions |
| Ticker | In | Prices and reference data |
| Navigator Fund Services | Out | Trades and positions for fund accounting |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Galleon holds orders, positions and compliance rules. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Wealth Platforms) manages the vendor relationship. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Galleon Operations Runbook*.

## Resilience

Galleon's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Galleon Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
