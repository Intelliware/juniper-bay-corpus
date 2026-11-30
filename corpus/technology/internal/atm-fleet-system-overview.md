---
title: "Shoreline ATM System Overview"
id: "atm-fleet-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Infrastructure and Cloud"
version: "2.4"
effective: 2026-02-09
review: 2027-02-10
summary: "What Shoreline ATM does (self-service), how it is built and run, and which systems it connects to."
systems: ["atm-fleet", "switchyard", "network", "vaultline", "tidewater"]
products: ["debit-card"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["atm-fleet-recovery-plan"]
related: ["atm-fleet-runbook", "switchyard-system-overview", "vaultline-system-overview", "tidewater-system-overview"]
---

# Shoreline ATM System Overview

## Purpose

Shoreline ATM is the software and monitoring platform for the bank's 3,900 ATMs: terminal drivers, screens, configuration, software distribution and fault monitoring. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Infrastructure and Cloud | Product and process rules for the business line |
| Head of Infrastructure and Cloud | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- ATM operations staff who monitor the fleet.
- Cash centre planners, who see cash levels.
- Field technicians, who receive fault tickets.
- Clients, who use the 3,900 ATMs.

## Architecture and hosting

Shoreline ATM is a vendor package run on premises in the two primary data centres. Management servers run active and standby and handle terminal configuration, software distribution and monitoring. Transactions are routed to **Switchyard** for authorization. The machines connect over the Tideline Network and carrier circuits.

Shoreline ATM runs on premises in the two primary data centres on dedicated infrastructure operated by Infrastructure and Cloud. It sits in the **Self-service** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Switchyard | Both | Transaction authorization routing |
| Vaultline | Out | Cash levels and replenishment data |
| Tidewater | Both | Balance inquiries and deposits through authorization |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

The management platform holds terminal configuration, fault and transaction logs. Transaction data is classified **Confidential – Client** and card data is handled under the *Payment Card Data Security Standard*.

## Support and change

Infrastructure and Cloud (ATM Engineering) supports the platform. Field maintenance is provided by a contracted service provider under the *Third-Party Risk Management Policy*. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Shoreline ATM Operations Runbook*.

## Resilience

Shoreline ATM's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Shoreline ATM Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
