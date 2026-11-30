---
title: "Payments Operating Model"
id: payments-operating-model
division: payments
classification: internal
doc_type: operating-model
owner: "President, Juniper Bay Payments"
version: "2.1"
effective: 2026-07-01
review: 2027-07-01
summary: "How Juniper Bay Payments is organized: units, reporting lines, forums, working relationships with Technology, Risk and Compliance, and the main systems."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway, swift-gateway, switchyard, acquirer-host, beacon, breakwater, undertow]
policies: [payments-risk-policy, fraud-mgmt-policy, pci-standard, aml-atf-policy]
refers_to: [payments-strategy-fy2027]
related: [payments-overview, payments-risk-committee-terms-of-reference, payments-payments-operations-overview, payments-strategy-fy2027]
---

# Payments Operating Model

## Purpose

This document describes how Juniper Bay Payments Inc. is organized and how it works with the rest of Juniper Bay Financial Group. Payments is the group's payments subsidiary for business clients. It is a direct participant in Lynx and the Real-Time Rail through Juniper Bay Bank, and it serves the group's retail, commercial and wealth clients as the processor behind their payments. The priorities for the year ahead are in *Payments Strategy FY2027*.

## Structure

The President, Juniper Bay Payments leads the division. Eight units deliver the services:

| Unit | Head | What it does |
|---|---|---|
| Wires and High-Value Payments | Head of Wires and High-Value Payments | Domestic and international wires, Lynx payments, wire repair and returns |
| EFT and Clearing | Head of EFT and Clearing | Pre-authorized debits, direct deposit credits, cheque image clearing, ACSS exchange |
| Real-Time Payments | Head of Real-Time Payments | Real-Time Rail payments and Request for payment |
| Card Issuing Processing | Head of Card Issuing Processing | Processing for the group's debit and credit cards, authorizations and card network settlement |
| Merchant Acquiring | Head of Merchant Acquiring | Card acceptance for merchants, terminals, settlement and merchant risk |
| Fraud Operations | Head of Fraud Operations | Fraud detection, case investigation, fraud rules and loss reporting |
| Sanctions Screening Operations | Head of Sanctions Screening Operations | Screening of payments against sanctions lists, alert review, list management |
| Payments Operations | Head of Payments Operations | The operations centre: monitoring, repair, release approvals, incidents and reconciliation |

Product ownership sits in the Payments Product team under the Head of Payments Product, with product heads for wires, EFT, real-time, person-to-person, bill payments and cards. The Chief Operating Officer, Juniper Bay Payments, the Chief Financial Officer, Juniper Bay Payments and the Head of Payments Technology also report to the President.

## Reporting lines

- The Head of Payments Operations and the unit heads for Wires, EFT, Real-Time, Cards and Acquiring report to the Chief Operating Officer, Juniper Bay Payments.
- The Head of Fraud Operations reports to the President and has a direct line to the Chief Risk Officer on fraud thresholds.
- The Head of Sanctions Screening Operations reports to the Head of Sanctions and Payments Compliance on policy and to the Chief Operating Officer on operations.
- The Head of Payments Technology reports to the President, with a dotted line to the Chief Operating and Technology Officer. Technology staff are part of the Application Engineering area of Technology.

## Forums

| Forum | Frequency | Purpose |
|---|---|---|
| *Payments Risk Committee* | Monthly | Risk appetite, limits, incidents and programmes; see its terms of reference |
| Fraud Rules Committee | Quarterly | Approves fraud thresholds and rules |
| Sanctions Tuning Committee | Quarterly | Approves screening threshold changes |
| Daily operations call | Daily | Volumes, queues, open incidents and changes |
| Change forum | Weekly | Changes to Payments systems, linked to the Technology Change Advisory Board |

## Working with other functions

- **Technology.** Payments Technology runs delivery and support for the payments systems with Infrastructure and Cloud and Cyber Security. Changes follow the *Technology Change Management Standard*; incidents follow the *Technology and Cyber Incident Management Standard*.
- **Risk.** The first line owns payments risk; the second line is the Chief Risk Officer's organization, which approves the *Payments Risk Policy* and the *Fraud Risk Management Policy*.
- **Compliance and AML.** The Chief Anti-Money Laundering Officer owns the AML/ATF programme. Undertow monitors payments for suspicious activity and Breakwater screens them for sanctions.
- **Treasury.** Group Treasury manages liquidity for the Lynx and Real-Time Rail settlement positions.

## Main systems

Current is the payments hub for ISO 20022 message processing and orchestration. It connects to Lynx Gateway, RTR Gateway, ACSS Gateway and SWIFT Gateway for the rails, to Beacon for fraud scoring and to Breakwater for sanctions screening. Switchyard handles card authorizations, and Wharf is the merchant acquiring platform. Business clients reach Payments through Portside.
