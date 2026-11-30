---
title: "Request for payment: Staff Operating Guide"
id: request-for-payment-operating-guide
division: payments
classification: internal
doc_type: product-guide
owner: "Head of Real-time Products, Payments"
version: "1.4"
effective: 2026-04-15
review: 2027-04-15
summary: "Staff guide to setting up and servicing Request for payment, the real-time request service built on the Real-Time Rail."
systems: [current, rtr-gateway, beacon, portside]
products: [request-for-payment]
refers_to: [request-for-payment-pricing-and-parameters]
related: [request-for-payment-pricing-and-parameters, rtr-payments-operating-guide, payments-real-time-payments-overview]
---

# Request for payment: Staff Operating Guide

## What the product is

Request for payment lets a business send a payer a request over the Real-Time Rail. The payer sees the request in their banking app, can approve it and pays in real time. The public fee is CAD 0.50 per request. It suits invoices, utilities, insurance premiums and instalment collection, and replaces the slower follow-up of paper invoices and pre-authorized debit.

## Eligibility checks

1. The client is eligible for real-time payments and has a payments account in good standing.
2. A clear business use case: who the payers are, how they know the business and what the request is for.
3. For clients that expect large volumes of requests, a review of the payer base by Real-time Products.
4. Complete client due diligence in Mariner KYC.

Request for payment is not for unsolicited requests to people who do not know the sender.

## How to set up

1. Activate the service through Portside Admin; Request for payment is attached to the client's real-time payments profile.
2. Explain the standard behaviour: requests expire after a default period, the payer can decline or ignore a request and a payment made from a request is final.
3. Explain that daily volume and value caps apply and that the client may not be able to send above them. The caps and expiry terms are in *Request for payment: Pricing and Risk Parameters*, a confidential document.
4. Help the client design clear request text and a recognizable name. Clear names reduce declines and payer complaints.

## Servicing

- **Status:** requests move through sent, viewed, paid, declined and expired. Staff can see them in Current.
- **Cancelling a request:** the sender can cancel an unpaid request before expiry.
- **Complaints from payers:** a payer who says a request was unwanted should be referred to Real-Time Operations. Do not dismiss complaints, since they can signal misuse.
- **Fee queries:** the public fee applies per request sent.

## Misuse and suspension

Fraud Operations monitors how many requests are declined or ignored and the number of payer complaints. A client can be suspended while the use case is reviewed. If a client asks why, say that the service is under review and refer to the relationship manager. Do not reveal the triggers.

## Escalation

Real-Time Operations for operational problems, Fraud Operations for suspected misuse, Real-time Products for exceptions to caps, and the Head of Real-Time Payments for service concerns.
