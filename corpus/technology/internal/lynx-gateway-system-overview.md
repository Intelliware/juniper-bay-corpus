---
title: "Lynx Gateway System Overview"
id: lynx-gateway-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-09-19
review: 2027-09-19
summary: "What Lynx Gateway does, how it connects the bank to Payments Canada's high-value system and what depends on it."
systems: [lynx-gateway, current, anchor]
products: [lynx-payments, domestic-wire]
policies: [bcm-standard, change-mgmt-standard, data-classification, payments-risk-policy, cryptography-standard]
refers_to: [lynx-gateway-recovery-plan]
related: [lynx-gateway-runbook, lynx-gateway-recovery-plan, current-system-overview, anchor-system-overview]
---

# Lynx Gateway System Overview

## Purpose

Lynx Gateway connects the bank to Payments Canada's Lynx high-value payment system. It signs and sends outgoing high-value payments, receives incoming ones, manages the bank's settlement position messages and handles the participant's session with the system. If it is unavailable the bank can't send or receive large-value payments, including those used for settlement with other institutions. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform and for participant obligations |
| Head of Payments Operations | Day-to-day payment release, queue management and Lynx participant contact |
| Head of Wires and High-Value Payments | Product rules and approval limits for high-value payments |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Wires and High-Value Payments staff** who release and monitor payments.
- **Treasury Operations**, who watch the settlement position and fund the participant account.
- **Payments Operations shift leads** during end-of-day and exception handling.

## Architecture and hosting

Lynx Gateway is a licensed vendor package, hosted on-premises in the two primary data centres. Lynx Gateway is a licensed vendor package running on two on-premises nodes, one in each primary data centre, behind a dedicated network segment into Payments Canada. Hardware security modules sign outgoing messages, under the *Cryptography and Key Management Standard*. The gateway validates the ISO 20022 envelope, applies the participant's cut-off calendar and keeps an idempotent store so a resent message is never settled twice.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Current | Both | Outgoing high-value payments from Current; incoming payments, status reports and settlement confirmations back |
| Anchor | Out | Daily settlement postings and the participant account balance for the general ledger |

## Data

The gateway holds message copies, signing keys in hardware security modules, participant session state and the daily settlement position. Payload data is **Confidential – Client**. Key material is never exported from the modules.

## Support and change

Application Engineering provides support with the vendor as third line. Payments Canada's participant services desk is the external escalation point for network issues. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Lynx Gateway Operations Runbook*.

## Resilience

As the gateway for the bank's largest-value payments, it is among the platforms with the shortest recovery expectations. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Lynx Gateway Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
