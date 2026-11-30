---
title: "RTR Gateway System Overview"
id: rtr-gateway-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-07-20
review: 2027-07-20
summary: "What RTR Gateway does, how it connects the bank to the Real-Time Rail around the clock and what depends on it."
systems: [rtr-gateway, current, beacon]
products: [rtr-payments, request-for-payment, email-money-transfer]
policies: [bcm-standard, change-mgmt-standard, data-classification, payments-risk-policy]
refers_to: [rtr-gateway-recovery-plan]
related: [rtr-gateway-runbook, rtr-gateway-recovery-plan, current-system-overview, beacon-system-overview]
---

# RTR Gateway System Overview

## Purpose

RTR Gateway connects the bank to Payments Canada's Real-Time Rail. It sends and receives instant, irrevocable payments and request-for-payment messages in real time, 24 hours a day, every day of the year. It answers each inbound message inside the rail's response window. If it is unavailable, real-time payments and email money transfers fail or time out. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Real-Time Payments | Product rules, limits and rail participation obligations |
| Head of Payments Operations | 24-hour operations and exception handling |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Real-Time Payments staff** who monitor traffic and investigate exceptions.
- **Payments Operations** on the 24-hour desk.
- **Clients** indirectly, through online banking, the mobile app and business channels.

## Architecture and hosting

RTR Gateway is built and maintained in-house, hosted on the Drydock private cloud in the two primary data centres. RTR Gateway is built in-house as a set of stateless message services on the Drydock private cloud, with a small stateful tier holding message status and the rail position. It is deliberately active in both data centres at once, because a platform that must answer within seconds, around the clock, can't depend on a failover pause. Each inbound message is validated, checked with Beacon for fraud, and answered with an accept or reject within the rail's time budget.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Current | Both | Outgoing real-time payments and requests; incoming payments for posting; accept and reject responses |
| Beacon | Both | Real-time scoring of every outgoing and incoming payment; allow or decline decisions inside the response window |

## Data

The gateway holds message status, the idempotency store and the participant's prefunded position for the rail. Payload data is **Confidential – Client**. Message payloads are kept online for the dispute window and then archived.

## Support and change

Application Engineering owns a 24-hour on-call rota. Real-Time Payments staff are the business first call, and Payments Canada's participant services desk is the external escalation point. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *RTR Gateway Operations Runbook*.

## Resilience

The rail never closes, so there is no overnight window in which to recover; the gateway is built to run from both data centres at once. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *RTR Gateway Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
