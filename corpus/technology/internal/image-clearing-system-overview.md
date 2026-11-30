---
title: "Cheque Image Exchange System Overview"
id: image-clearing-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Operations Centres"
version: "1.1"
effective: 2026-03-23
review: 2027-03-23
summary: "What the Cheque Image Exchange does, how it captures and exchanges cheque images and what depends on it."
systems: [image-clearing, acss-gateway, teller-one, gull]
products: [everyday-chequing, business-chequing, mobile-app]
policies: [bcm-standard, change-mgmt-standard, data-classification, payments-risk-policy, records-retention]
refers_to: [image-clearing-recovery-plan]
related: [image-clearing-runbook, image-clearing-recovery-plan, acss-gateway-system-overview, teller-one-system-overview, gull-system-overview]
---

# Cheque Image Exchange System Overview

## Purpose

Cheque Image Exchange is the platform for cheque image capture, remote deposit and the exchange of cheque images with other institutions. It captures images at branches and through the mobile app, checks their quality and amounts, balances them against deposit totals and exchanges them for clearing. If it is unavailable, cheques can still be accepted on paper, but they can't be cleared or credited electronically. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of Operations Centres | Runs the capture and exception queues |
| Head of EFT and Clearing | Clearing rules, return handling and exchange schedule |
| Head of Operations Centres | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Operations Centres staff** who repair rejected images and balance batches.
- **Branch tellers** through Teller One's scanner.
- **Clients** who deposit cheques by photograph in the Gull mobile app.

## Architecture and hosting

Cheque Image Exchange is a licensed vendor package, hosted on-premises in the two primary data centres. Cheque Image Exchange is a licensed vendor package on-premises. Capture endpoints at branches and from Gull send images to an intake tier that checks image quality, reads the amount and account using recognition, and holds low-confidence items in an exception queue for keying. A clearing tier packages approved items for the ACSS Gateway's exchange and receives the other institutions' items. Images are stored in an archive tier with fixed retention.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| ACSS Gateway | Both | Outgoing item data and images for exchange; incoming exchanged items and returns |
| Teller One | Both | Branch cheque deposits and scanner batches; deposit credit status |
| Gull | In | Mobile remote deposit images and deposit status |

## Data

The platform holds cheque images, recognised amounts and payee and account details. The images are classified **Confidential – Client** and are retained under the *Records Management and Retention Policy*. Access to images is limited to Operations Centres staff with a business reason.

## Support and change

Operations Centres runs the platform day to day with Application Engineering and the vendor providing technical support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Cheque Image Exchange Operations Runbook*.

## Resilience

As a tier 2 system, the platform is not on the critical path for same-day payments but affects clearing and fraud exposure for deposited items. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Cheque Image Exchange Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
