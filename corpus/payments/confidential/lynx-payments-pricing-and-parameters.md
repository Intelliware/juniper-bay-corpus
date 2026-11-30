---
title: "Lynx high-value payments: Pricing and Risk Parameters"
id: lynx-payments-pricing-and-parameters
division: payments
classification: "confidential:payments"
doc_type: pricing-parameters
owner: "Head of Wires Products, Payments"
version: "2.0"
effective: 2026-02-16
review: 2027-02-16
summary: "Routing threshold, pricing, instruction cut-off and queue escalation parameters for Lynx high-value payments."
systems: [current, lynx-gateway, treasury-ops, anchor]
products: [lynx-payments]
related: [lynx-payments-operating-guide, domestic-wire-pricing-and-parameters, payments-wires-and-high-value-payments-overview, payments-incident-review-01]
---

# Lynx high-value payments: Pricing and Risk Parameters

## Purpose

This document holds the confidential pricing and risk parameters for Lynx high-value payments. Lynx is Payments Canada's high-value system and Juniper Bay Payments reaches it through Lynx Gateway. The *Lynx high-value payments: Staff Operating Guide* sets out the procedure; this document holds the figures.

## Routing

| Parameter | Value |
|---|---|
| Payments of this value or more are routed to Lynx by default | CAD 1,425,000 |
| Client may elect Lynx below that value | Yes, for time-critical payments |

Payments below the threshold travel as domestic wires. Current applies the rule automatically and the Wires and High-Value Payments unit can override it with a recorded reason.

## Pricing

| Parameter | Value |
|---|---|
| Standard outgoing Lynx payment fee | CAD 58.00 |
| Floor price | CAD 41.00 |
| Relationship manager discount authority | 20 percent |
| Head of Wires Products, Payments authority | Down to the floor |

Incoming Lynx payments are not charged.

## Instruction cut-off and queue escalation

| Parameter | Value |
|---|---|
| Internal cut-off for client instructions | 5:45 p.m. ET |
| Escalation to Treasury if a payment waits in the Lynx queue | More than 45 minutes |

The cut-off sits ahead of the Lynx closing window to leave time for fraud review, release approvals and sanctions screening. Treasury uses Sounding Line to monitor the Lynx settlement position; an escalated payment may be waiting for liquidity, which is Treasury's decision and not Payments'.

## Controls that always apply

Release approvals for high-value payments follow the *High-Value Payment Approval Limits*, and fraud review follows *Payments Fraud Detection Rules and Thresholds*. A sanctions-held payment is never released under any of the above, and the person who creates a payment cannot approve it.

## Changes

The Head of Wires Products owns this document. The routing threshold and cut-off need the Head of Payments Operations and the Head of Payments Technology. Price changes need the Chief Financial Officer, Juniper Bay Payments. The Payments Risk Committee is informed of any change.
