---
title: "Real-time payments (Real-Time Rail): Pricing and Risk Parameters"
id: rtr-payments-pricing-and-parameters
division: payments
classification: "confidential:payments"
doc_type: pricing-parameters
owner: "Head of Real-time Products, Payments"
version: "2.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Volume pricing floors, limit exceptions, new-client limits and change authority for Real-Time Rail payments."
systems: [current, rtr-gateway, beacon, portside]
products: [rtr-payments]
related: [rtr-payments-operating-guide, request-for-payment-pricing-and-parameters, payments-real-time-payments-overview, payments-risk-committee-minutes-2026-01]
---

# Real-time payments (Real-Time Rail): Pricing and Risk Parameters

## Purpose

This document holds the confidential pricing and risk parameters for Real-time payments (Real-Time Rail). The public service guide states the outgoing fee (CAD 1.50), free incoming payments and the standard published limits. Staff follow the *Real-time payments (Real-Time Rail): Staff Operating Guide* and refer here for the numbers behind exceptions.

## Volume pricing

| Parameter | Value |
|---|---|
| Floor price for an outgoing payment | CAD 0.85 |
| Volume at which the floor can be considered | Above 50,000 payments per month |
| Relationship manager discount authority | 25 percent |
| Head of Real-time Products, Payments discount authority | down to the floor |

## Limits for new clients

For the first 30 days after activation a client's Real-Time Rail limits are CAD 5,000 per payment and CAD 17,500 per day, whatever its published tier. Fraud Operations reviews the client's first 30 days of activity before the published limits apply.

## Limit exceptions above the published tiers

The published limits for standard and verified high-volume clients are in the *Juniper Bay Payments Real-Time Rail Service Guide*. A client may exceptionally be approved above them:

| Parameter | Value |
|---|---|
| Maximum per-payment exception | CAD 150,000 |
| Maximum daily limit for a verified high-volume client | CAD 1,600,000 |
| Approval | Head of Real-time Products and Head of Fraud Operations, both required |

In January 2026 the Payments Risk Committee approved up to 12 clients at once for the per-payment exception (see *Payments Risk Committee: Minutes, 2026-01*). Each exception expires after 12 months and must be re-approved.

## Fraud controls that always apply

Whatever the limit, the fraud controls in *Payments Fraud Detection Rules and Thresholds* apply, including step-up authentication for new beneficiaries. A limit exception never switches off confirmation of payee or Beacon scoring.

## Changes

The Head of Real-time Products owns this document. Price changes need the Chief Financial Officer, Juniper Bay Payments. Limit changes need the Head of Fraud Operations and, above the exception ceiling, the Payments Risk Committee. The annual review is in February.
