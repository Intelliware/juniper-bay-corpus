---
title: "Wharf System Overview"
id: acquirer-host-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-04-30
review: 2027-04-30
summary: "What Wharf does, how merchant acquiring runs on it and which systems it connects to."
systems: [acquirer-host, switchyard, anchor, beacon]
products: [merchant-services, business-chequing]
policies: [bcm-standard, change-mgmt-standard, data-classification, pci-standard, third-party-risk-policy]
refers_to: [acquirer-host-recovery-plan]
related: [acquirer-host-runbook, acquirer-host-recovery-plan, switchyard-system-overview, anchor-system-overview, beacon-system-overview]
---

# Wharf System Overview

## Purpose

Wharf is the merchant acquiring platform. It manages merchant terminals, authorizes merchant card transactions through Switchyard and the card networks, settles funds to merchant accounts and produces merchant statements. If it is unavailable, merchants served by the bank can't take card payments and settlement to their accounts is delayed. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Merchant Acquiring | Merchant pricing, onboarding rules and settlement terms |
| Head of Payments Operations | Settlement monitoring and merchant exceptions |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Merchant Acquiring staff** who onboard merchants and manage terminals.
- **Merchant Services support** who answer merchants about settlement and chargebacks.
- **Merchants** through their terminals, gateway links and the merchant portal.

## Architecture and hosting

Wharf is a licensed vendor package, hosted in the vendor's hosting facility under a managed service agreement. Wharf is a vendor package that the vendor hosts in its own facility under a managed service agreement, with dedicated links to the bank. The vendor runs the terminal management and authorization front end; the bank owns the merchant configuration, pricing tables and settlement instructions. Authorizations pass through Switchyard to reach the card networks and issuers; Wharf returns the response to the terminal. Settlement files are produced daily and sent to the bank.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Switchyard | Both | Merchant authorization requests and responses; on-us routing |
| Anchor | Out | Daily settlement, fee and interchange postings |
| Beacon | Both | Merchant transaction data for fraud scoring; merchant risk alerts |

## Data

Wharf holds merchant master data, terminal inventories, transaction records and settlement details. Merchant and cardholder information is **Confidential – Client** and the platform is in scope for PCI DSS. The vendor's access to production data is governed by the *Third-Party Risk Management Policy*.

## Support and change

The vendor provides first-level platform support under the service agreement; Application Engineering is the bank's technical owner and manages the vendor relationship day to day alongside the vendor risk team. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Wharf Operations Runbook*.

## Resilience

Because the platform is vendor-hosted, its resilience depends on both the vendor's recovery capability and the bank's links to it. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Wharf Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
