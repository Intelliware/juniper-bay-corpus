---
title: "Ballast System Overview"
id: "ballast-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "3.4"
effective: 2025-12-26
review: 2026-12-27
summary: "What Ballast does (wealth), how it is built and run, and which systems it connects to."
systems: ["ballast", "custody-hub", "compass", "tiller", "quay", "anchor"]
products: ["full-service-brokerage", "direct-investing", "registered-plans"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["ballast-recovery-plan"]
related: ["ballast-runbook", "compass-system-overview", "tiller-system-overview", "quay-system-overview", "anchor-system-overview"]
---

# Ballast System Overview

## Purpose

Ballast is the brokerage back office: books and records, trade settlement, positions, statements and tax slips for wealth and direct investing accounts. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Wealth Management | Business owner; accepts risk for the platform |
| Head of Wealth Operations | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Wealth operations and settlement staff.
- Advisors, who use statements and positions.
- Tax operations staff.
- Finance and compliance teams.

## Architecture and hosting

Ballast is a licensed vendor package hosted by the vendor in Canada. It maintains books and records for brokerage accounts, processes trade settlement, produces statements and tax slips and feeds positions to other systems. Juniper Bay connects through managed file transfer and message queues.

Ballast is a vendor package hosted and operated by the vendor in Canada. Juniper Bay owns the connections, configuration and the relationship. It sits in the **Wealth** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Compass | Out | Positions and valuations |
| Tiller | Both | Holdings out; managed portfolio orders in |
| Quay | Both | Orders and fills from direct investing |
| Anchor | Out | Daily accounting postings |
| Custody Hub | Both | Settlement instructions and confirmations |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Ballast holds account, position, trade and tax data. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Wealth Platforms) manages the vendor, which provides production support. The *Third-Party Risk Management Policy* applies. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Ballast Operations Runbook*.

## Resilience

Ballast's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Ballast Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
