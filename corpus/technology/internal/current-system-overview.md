---
title: "Current System Overview"
id: current-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-07-07
review: 2027-07-07
summary: "What Current, the payments hub, does, how it is built and run, and which payment and fraud systems it connects to."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway, swift-gateway, beacon, breakwater, tidewater, portside]
products: [domestic-wire, international-wire, eft, rtr-payments, lynx-payments, request-for-payment]
policies: [bcm-standard, change-mgmt-standard, data-classification, payments-risk-policy, pci-standard]
refers_to: [current-recovery-plan]
related: [current-runbook, current-recovery-plan, lynx-gateway-system-overview, rtr-gateway-system-overview, acss-gateway-system-overview]
---

# Current System Overview

## Purpose

Current is the payments hub. Every wire, high-value Lynx payment, EFT file and Real-Time Rail payment passes through it: it receives instructions from channels and clients, validates and enriches them as ISO 20022 messages, screens and scores them, routes them to the right rail gateway and posts the result to the accounts. If Current is unavailable, business clients can't send wires or EFT files and incoming payments queue at the gateways. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Payments Operations | Runs queues, repairs and returns; owns the payment cut-off calendar |
| Head of Payments Technology | Product and routing rules for the payment services |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Payments Operations analysts** working repair, return and investigation queues.
- **Business clients** indirectly, through business online banking and file upload channels.
- **Fraud and sanctions analysts** who receive held payments from Beacon and Breakwater.
- **Branch and contact-centre staff**, through read-only payment status views.

## Architecture and hosting

Current is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Current runs as a clustered message-processing engine with separate pools for inbound, outbound and batch work. Instructions are normalised to ISO 20022 on entry, passed through screening and fraud scoring, then handed to the rail gateway chosen by the routing table: Lynx Gateway for high-value payments, RTR Gateway for real-time payments, ACSS Gateway for EFT and cheque items and SWIFT Gateway for international wires. A durable queue sits in front of each gateway so that a slow rail never blocks the others.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lynx Gateway | Both | Outgoing high-value instructions; settlement confirmations and incoming Lynx messages |
| RTR Gateway | Both | Real-time payment requests, acceptances, rejections and request-for-payment messages |
| ACSS Gateway | Both | Outgoing and incoming EFT files and item data |
| SWIFT Gateway | Both | International wire messages and status confirmations |
| Beacon | Both | Payment details out for scoring; allow, hold or decline decisions back |
| Breakwater | Both | Payment parties out for screening; clear or hold decisions back |
| Tidewater | Both | Funds checks, debits and credits on client accounts |
| Portside | Out | Payment activity for the business and commercial online channel |

## Data

Current holds payment instructions, message payloads, routing decisions and the repair and return history for in-flight and recently settled payments. This is personal and commercial information classified **Confidential – Client** under the *Data Classification and Handling Standard*. Message history is retained under the *Records Management and Retention Policy* and archived to the data platform.

## Support and change

Application Engineering provides first and second line support with the vendor as third line. Payments Operations has a 24-hour desk because the Real-Time Rail never closes. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Current Operations Runbook*.

## Resilience

Current is on the critical path for every payment service, so it is held to the tightest standard the bank applies to a platform running on the private cloud. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Current Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
