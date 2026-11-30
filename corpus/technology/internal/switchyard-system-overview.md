---
title: "Switchyard System Overview"
id: switchyard-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-08-08
review: 2027-08-08
summary: "What Switchyard does, how it authorizes card and debit transactions and which systems it connects."
systems: [switchyard, cardinal, atm-fleet, tidewater, beacon, acquirer-host]
products: [debit-card, credit-card, cash-back-card, travel-rewards-card]
policies: [bcm-standard, change-mgmt-standard, data-classification, pci-standard, cryptography-standard]
refers_to: [switchyard-recovery-plan]
related: [switchyard-runbook, switchyard-recovery-plan, cardinal-system-overview, atm-fleet-system-overview, tidewater-system-overview]
---

# Switchyard System Overview

## Purpose

Switchyard is the card and debit authorization switch. It receives ATM, point-of-sale and e-commerce authorization requests from the card networks and from the bank's own channels, applies authorization rules, checks balances or credit limits with the issuing systems and returns approve or decline decisions in under a second. If it is unavailable, cards can't be used at ATMs or in stores or online. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Card Issuing Processing | Authorization rules, stand-in limits and network relationships |
| Head of Retail Card Services | Product owner for debit and credit cards |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Card Issuing Processing staff** who manage the authorization rules.
- **Payments Operations** who monitor approval rates and network connectivity.
- **Clients** indirectly, whenever they use a card.

## Architecture and hosting

Switchyard is a licensed vendor package, hosted on-premises in the two primary data centres. Switchyard is a licensed vendor package running on-premises in two data centres as an active pair. A network-facing tier terminates connections to the card networks, a decision tier applies velocity, geography and merchant-category rules and a stand-in tier approves or declines within preset limits if a back-end system doesn't answer. Hardware security modules process PIN and cryptogram verification in line with the *Payment Card Data Security Standard*.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Cardinal | Both | Credit authorization requests, limit and balance responses and authorization holds |
| Shoreline ATM | Both | ATM transactions, cash dispense confirmations and terminal status |
| Tidewater | Both | Debit balance checks, holds and postings |
| Beacon | Both | Real-time card transaction scoring; approve, step-up or decline decisions |
| Wharf | Both | Authorizations for Juniper Bay merchants and on-us transactions |

## Data

Switchyard holds transaction logs, authorization decisions and card tokens. Full card numbers are encrypted in line with the *Cryptography and Key Management Standard*, and the platform is in scope for PCI DSS. Data is classified **Confidential – Client**.

## Support and change

Application Engineering provides support with the vendor. Card network operations desks are external escalation points for connectivity. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Switchyard Operations Runbook*.

## Resilience

Card authorization is one of the most visible services the bank offers, and the stand-in design means short outages of a back-end system need not stop card use. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Switchyard Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
