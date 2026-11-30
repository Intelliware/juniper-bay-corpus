---
title: "Lynx high-value payments: Staff Operating Guide"
id: lynx-payments-operating-guide
division: payments
classification: internal
doc_type: product-guide
owner: "Head of Wires Products, Payments"
version: "2.1"
effective: 2026-03-15
review: 2027-03-15
summary: "Staff guide to setting up and servicing high-value payments over Lynx, including instruction, release and settlement coordination."
systems: [current, lynx-gateway, treasury-ops, beacon, breakwater]
products: [lynx-payments]
refers_to: [lynx-payments-pricing-and-parameters]
related: [lynx-payments-pricing-and-parameters, payments-wires-and-high-value-payments-overview, domestic-wire-operating-guide, payments-incident-review-01]
---

# Lynx high-value payments: Staff Operating Guide

## What the product is

Lynx is Payments Canada's high-value payment system. Juniper Bay Payments, through Juniper Bay Bank, is a direct participant and sends payments over Lynx Gateway in native ISO 20022. Lynx suits very large, time-critical payments such as securities settlement funding, treasury transfers and large commercial settlements. Payments settle in real time with finality, subject to the participant's liquidity in the system.

The public terms of the service are available on request from the relationship manager. Pricing, the value at which payments route over Lynx, the cut-off for instructions and queue handling rules are in the confidential *Lynx high-value payments: Pricing and Risk Parameters*; staff must not quote them.

## Eligibility checks

1. A payments account in good standing, with client due diligence in Mariner KYC current.
2. Authorized signers with high-value authority recorded in Portside.
3. A client profile that justifies the expected value and counterparties.
4. For capital markets clients, confirmation that the Lynx payment is related to the client's trading or settlement activity.

## How to set up

1. Submit the high-value payments request in Portside Admin and route it to Wires Products.
2. Wires Products sets the client's limits and routing rules. Time-critical payments below the usual routing value can be elected by the client.
3. Agree the instruction channel: Portside, file or the relationship manager's desk with call-back.
4. Explain that every high-value payment is screened, scored for fraud and subject to approval before release.

## Servicing

- **Instruction and release.** Current routes eligible payments to Lynx Gateway after screening and fraud review. Release approvals depend on value and follow the *High-Value Payment Approval Limits*. The person who created the payment cannot approve it.
- **Queue and liquidity.** Lynx payments may wait in a queue for liquidity. The High-Value and Lynx Desk coordinates with Group Treasury, who watch the settlement position in Sounding Line.
- **Status enquiries.** Use the Current reference. A payment shown as queued is not lost; do not suggest resending.
- **Errors.** A wrongly sent Lynx payment cannot be cancelled once settled; the High-Value and Lynx Desk will request a return from the receiver.
- **Outages.** Follow the *Payment Incident Runbook*; the unit decides with Payments Operations whether to use domestic wires as a fallback.

## Escalation

| Situation | Contact |
|---|---|
| Payment waiting in queue | High-Value and Lynx Desk, then Treasury |
| Approver unavailable | Payments Operations shift lead; use the delegation rules |
| Suspected fraud | Fraud Operations |
| Sanctions alert | Level 2 Review; sanctions-held payments cannot be released by approvers |
| Product exceptions | Head of Wires Products |

## Systems

Portside, Current, Lynx Gateway, Beacon, Breakwater, Sounding Line (Treasury) and Anchor.
