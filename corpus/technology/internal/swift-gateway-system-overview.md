---
title: "SWIFT Gateway System Overview"
id: swift-gateway-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Infrastructure and Cloud"
version: "1.1"
effective: 2026-07-09
review: 2027-07-09
summary: "What SWIFT Gateway does, how it connects the bank to the SWIFT network and what depends on it."
systems: [swift-gateway, current, tradewind, clearpoint]
products: [international-wire, letters-of-credit, fx-services]
policies: [bcm-standard, change-mgmt-standard, data-classification, payments-risk-policy, cryptography-standard, info-security-policy]
refers_to: [swift-gateway-recovery-plan]
related: [swift-gateway-runbook, swift-gateway-recovery-plan, current-system-overview, tradewind-system-overview, clearpoint-system-overview]
---

# SWIFT Gateway System Overview

## Purpose

SWIFT Gateway connects the bank to the SWIFT network for international wires, payment confirmations, nostro statements and trade finance messages. It signs and delivers outgoing messages, receives incoming messages and tracks acknowledgements. If it is unavailable, international wires and trade finance messages can't be sent or received. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Wires and High-Value Payments | Product rules and cut-offs for international wires |
| Group Head, Capital Markets | Business owner for the treasury and trade message flows |
| Head of Infrastructure and Cloud | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Wires and High-Value Payments staff** who monitor international wires.
- **Trade Finance operations** for letters of credit and guarantee messages.
- **Capital Markets operations** for confirmations on the Tradewind trading platform.
- **Payments Operations** for investigations and message repair.

## Architecture and hosting

SWIFT Gateway is a licensed vendor package, hosted on-premises in the two primary data centres. SWIFT Gateway is a licensed vendor package running on-premises in the two primary data centres inside a secure zone mandated by the network's customer security programme. It handles message formatting and translation, digital signatures, message tracking and the connection to the network through dedicated interface appliances. Current orchestrates payments through it; Tradewind and Clearpoint use it for trade and settlement messages.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Current | Both | Outgoing international wire messages; incoming wires and status confirmations |
| Tradewind | Both | Trade and treasury confirmations and settlement instructions |
| Clearpoint | Both | Securities settlement and custody messages |

## Data

The gateway holds message copies, delivery acknowledgements and keys in hardware security modules. Messages carry client names, account numbers and amounts, and are classified **Confidential – Client**. Operator access is limited and logged under the *Access Control Standard*.

## Support and change

Infrastructure and Cloud runs the secure zone and appliances; Application Engineering supports the message interfaces. The network's service bureau is the external escalation point. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *SWIFT Gateway Operations Runbook*.

## Resilience

The platform sits in a segregated secure zone with its own controls, which shapes how and where it can be recovered. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *SWIFT Gateway Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
