---
title: "Cardinal System Overview"
id: "cardinal-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.0"
effective: 2025-12-22
review: 2026-12-23
summary: "What Cardinal does (cards), how it is built and run, and which systems it connects to."
systems: ["cardinal", "switchyard", "private-cloud", "pilot", "beacon", "lighthouse", "anchor", "rewards-ledger"]
products: ["cash-back-card", "travel-rewards-card", "low-rate-card", "secured-card", "credit-card"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["cardinal-recovery-plan"]
related: ["cardinal-runbook", "pilot-system-overview", "switchyard-system-overview", "beacon-system-overview", "lighthouse-system-overview"]
---

# Cardinal System Overview

## Purpose

Cardinal issues and manages the bank's credit cards: accounts, the authorizations interface, statements, rewards balances and chargeback and dispute handling. It is a vendor package hosted by the vendor. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Cards | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Cards Operations teams handling disputes, fraud outcomes and account maintenance.
- Contact-centre agents through Chorus and Lighthouse.
- Clients, through Gull, Shorefront and statements.
- Collections staff via Salvage.

## Architecture and hosting

Cardinal is a licensed vendor package hosted by the vendor in Canada. The bank connects over dedicated links from the Tideline Network. Authorizations arrive at **Switchyard**, which asks Cardinal for the account status and balance. Cardinal produces statements and rewards balances and exchanges daily files with Anchor and Rewards Ledger.

Cardinal is a vendor package hosted and operated by the vendor in Canada. Juniper Bay owns the connections, configuration and the relationship. It sits in the **Cards** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Pilot | Both | Application decisions and credit limit review requests |
| Switchyard | Both | Real-time authorization requests and account status |
| Beacon | Out | Account events for fraud scoring |
| Lighthouse | Out | Card account summaries for the client view |
| Anchor | Out | Daily posting files |
| Rewards Ledger | Out | Earn files and balance changes |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Cardinal holds cardholder identity data, card numbers (tokenized outside the vendor boundary), balances, statements and dispute records. The platform is in scope of the *Payment Card Data Security Standard*. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Card Platforms) manages the vendor relationship and the interfaces; the vendor provides production support and runs its infrastructure. The *Third-Party Risk Management Policy* governs the relationship. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Cardinal Operations Runbook*.

## Resilience

Cardinal's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Cardinal Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
