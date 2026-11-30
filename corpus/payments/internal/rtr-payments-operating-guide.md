---
title: "Real-time payments (Real-Time Rail): Staff Operating Guide"
id: rtr-payments-operating-guide
division: payments
classification: internal
doc_type: product-guide
owner: "Head of Real-time Products, Payments"
version: "2.2"
effective: 2026-03-01
review: 2027-03-01
summary: "Staff guide to setting up and servicing Real-Time Rail payments for clients, including limits, finality and mistaken payments."
systems: [current, rtr-gateway, beacon, portside, gull]
products: [rtr-payments]
refers_to: [rtr-payments-pricing-and-parameters]
related: [rtr-payments-pricing-and-parameters, payments-real-time-payments-overview, payments-real-time-payments-procedure, request-for-payment-operating-guide]
---

# Real-time payments (Real-Time Rail): Staff Operating Guide

## What the product is

Real-time payments are instant, final, ISO 20022 payments over Payments Canada's Real-Time Rail, available 24 hours a day, every day. The outgoing fee is CAD 1.50. Incoming payments are free to the receiver. Each payment carries remittance data, so receivers can match it to invoices.

The published limits for standard and verified high-volume clients are in the public *Juniper Bay Payments Real-Time Rail Service Guide*. Tiers above those, and the limits for newly activated clients, are in the confidential *Real-time payments (Real-Time Rail): Pricing and Risk Parameters*. Do not quote them.

## Eligibility checks

1. Payments account in good standing and complete client due diligence in Mariner KYC.
2. Authorized signers recorded, with dual authorization enabled where the client wants a second approver.
3. A registered alias, if the client wants to receive by alias.
4. For high-volume tiers, an application through the relationship manager, with business case and expected volumes.

## How to set up

1. Activate the service in Portside Admin or, for personal and small business use, through Gull.
2. Confirm the client's limits and tell them the published ones. New clients have lower limits at first, then move to the published tier after a period of review by Fraud Operations.
3. Explain **finality**: a confirmed payment cannot be cancelled by the sender or by us.
4. Explain **confirmation of payee**: the client sees the name held by the receiving institution before approving. If the name does not match, stop and check.
5. Tell the client what to do if something goes wrong: call at once.

## Servicing

- **Status:** a confirmed payment shows as settled in seconds. If the client sees no confirmation, do not tell them to resend; check Current first.
- **Declines:** a decline comes from the receiving institution, from limits or from fraud scoring. Staff may explain limit declines but not fraud rules.
- **Mistaken or fraudulent payments:** follow the *Real-Time Rail Mistaken Payment Return Request Procedure* at once, since funds may move on within minutes.
- **Outages:** if the Real-Time Rail or our connection is down, advise clients to use wires and see the *Payment Incident Runbook* for communication.

## Fraud controls

Beacon scores every payment. Payments to new beneficiaries may require extra authentication. Staff must not reveal thresholds or advise clients how to avoid controls.

## Escalation

Real-Time Operations (24/7) for payment issues, Fraud Operations for scams, Real-time Products for limit exceptions, and the Head of Real-Time Payments for service-level concerns.
