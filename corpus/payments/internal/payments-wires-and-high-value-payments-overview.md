---
title: "Wires and High-Value Payments: Unit Overview"
id: payments-wires-and-high-value-payments-overview
division: payments
classification: internal
doc_type: unit-overview
owner: "Head of Wires and High-Value Payments"
version: "1.4"
effective: 2026-04-01
review: 2027-04-01
summary: "What the Wires and High-Value Payments unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [current, swift-gateway, lynx-gateway, treasury-ops, breakwater, beacon]
products: [domestic-wire, international-wire, lynx-payments]
related: [payments-wires-and-high-value-payments-procedure, domestic-wire-operating-guide, international-wire-operating-guide, lynx-payments-operating-guide, payments-operating-model]
---

# Wires and High-Value Payments: Unit Overview

## Mandate

The Wires and High-Value Payments unit moves large, time-critical payments for clients: domestic wires, international wires and Lynx payments. It owns the wire service end to end from instruction to confirmation, including repairs, recalls and returns. It works with Fraud Operations and Sanctions Screening Operations on controls and with Group Treasury on settlement liquidity.

## Services

- **Domestic wires** over the domestic wire service, same-day with a 4:00 p.m. ET cut-off.
- **International wires** through SWIFT Gateway, same-day with a 2:00 p.m. ET cut-off.
- **Lynx payments** through Lynx Gateway for high-value payments.
- **Repairs, recalls and returns** for payments that fail validation or need to be amended.
- **Client enquiries** about status and confirmation.

## Teams

| Team | Role |
|---|---|
| Wire Processing | Monitors payments in Current, handles exceptions and releases |
| Repair and Returns | Fixes invalid messages, handles recalls and returned wires |
| High-Value and Lynx Desk | Handles Lynx payments, liaises with Treasury on settlement |
| Client Service | Responds to client and relationship manager enquiries |
| Wires Products | Owns product rules, parameters and the operating guides |

## Key processes

1. **Receipt and validation.** Instructions arrive from Portside, the branch channel or SWIFT, and Current validates the ISO 20022 content.
2. **Screening and fraud review.** Breakwater screens every wire and Beacon scores it; wires that meet hold criteria wait in a queue for Fraud Operations or Sanctions Screening Operations.
3. **Release.** Payments Operations approves release according to value; the approval limits are in the *High-Value Payment Approval Limits* document, held in the restricted payments library.
4. **Settlement and confirmation.** Current sends the message to the rail and posts the ledger entries to Anchor.
5. **Exceptions.** Repair and returns follow the *Wire Repair and Returns Runbook*.

## Service levels

Wires received before the cut-off are released the same business day unless they are held for review. The unit aims to answer client enquiries on the same business day. Parameters and limits are owned by Wires Products and stored in the pricing and parameters documents for each product.

## Hours and contacts

The unit is staffed from early morning to early evening on business days; Payments Operations covers monitoring outside those hours. Contact the Wires and High-Value Payments Client Service team through the service desk, or the Head of Wires and High-Value Payments for escalations. Relationship managers should route client calls through Client Service.
