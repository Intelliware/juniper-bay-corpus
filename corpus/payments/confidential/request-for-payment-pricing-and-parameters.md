---
title: "Request for payment: Pricing and Risk Parameters"
id: request-for-payment-pricing-and-parameters
division: payments
classification: "confidential:payments"
doc_type: pricing-parameters
owner: "Head of Real-time Products, Payments"
version: "1.1"
effective: 2026-04-01
review: 2027-04-01
summary: "Price floor, request volume caps, decline-rate suspension trigger and expiry rules for Request for payment."
systems: [current, rtr-gateway, beacon]
products: [request-for-payment]
related: [request-for-payment-operating-guide, rtr-payments-pricing-and-parameters, payments-real-time-payments-overview]
---

# Request for payment: Pricing and Risk Parameters

## Purpose

This document holds the confidential pricing and risk parameters for Request for payment, the real-time service that lets a business ask a payer for funds over the Real-Time Rail. The public fee is CAD 0.50 per request. Process guidance is in the *Request for payment: Staff Operating Guide*.

## Pricing

| Parameter | Value |
|---|---|
| Floor price per request | CAD 0.30 |
| Relationship manager discount authority | 15 percent |
| Head of Real-time Products, Payments authority | Up to 40 percent, never below the floor |

## Volume and value caps

| Parameter | Value |
|---|---|
| Maximum requests per client per day | 2,500 |
| Maximum value of one request | CAD 30,000 |
| Default expiry of a request | 7 days |
| Longest expiry the client may choose | 21 days |

A client that needs more than 2,500 requests a day, for example a utility or an insurer, is approved by the Head of Real-time Products with the Head of Fraud Operations after a review of its payer base.

## Misuse trigger

Request for payment can be abused to send unwanted or deceptive requests. Fraud Operations watches the share of a client's requests that are declined or ignored by payers over a rolling 7 days.

| Trigger | Action |
|---|---|
| Decline or ignore rate above 35 percent | Suspension of new requests and a review of the client's use case |
| Three or more payer complaints in a day | Same-day review by Fraud Operations |

## Interaction with payments limits

A request that is accepted becomes a normal Real-Time Rail payment from the payer's side and is subject to the payer's own limits and fraud controls. The client's limits in *Real-time payments (Real-Time Rail): Pricing and Risk Parameters* are unaffected.

## Changes

The Head of Real-time Products owns the document. Changes to caps and triggers need the Head of Fraud Operations; changes to price need the Chief Financial Officer, Juniper Bay Payments. They are reported to the Payments Risk Committee and reviewed in April.
