---
title: "Portside System Overview"
id: "portside-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.4"
effective: 2026-03-03
review: 2027-03-04
summary: "What Portside does (cash management), how it is built and run, and which systems it connects to."
systems: ["portside", "private-cloud", "mooring-idp", "current", "tidewater", "beacon"]
products: ["cash-management", "business-chequing"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["portside-recovery-plan"]
related: ["portside-runbook", "current-system-overview", "tidewater-system-overview", "mooring-idp-system-overview", "beacon-system-overview"]
---

# Portside System Overview

## Purpose

Portside is the business online banking and cash management portal: payments, payroll files, positive pay, account reporting and user administration for business clients. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Business and Commercial Banking | Business owner; accepts risk for the platform |
| Head of Cash Management and Payments Products | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Business clients: finance staff and owners using the portal.
- Business banking support teams.
- Treasury sales and relationship managers.
- Fraud and payments operations staff.

## Architecture and hosting

Portside is a vendor package on **Drydock** serving business clients over the internet. Clients sign in through **Mooring**, submit payments and files, and view account reports. Payments flow to Current for processing and are screened by Beacon. Balances and transactions are read from Tidewater.

Portside is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Cash management** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Current | Out | Payment instructions and payroll files |
| Tidewater | In | Balances and transactions |
| Mooring | In | Client authentication |
| Beacon | Both | Fraud scoring for payments |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Portside holds business client user profiles, payment templates and files and account reports. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Business Banking Platforms) with vendor support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Portside Operations Runbook*.

## Resilience

Portside's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Portside Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
