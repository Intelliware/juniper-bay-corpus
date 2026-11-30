---
title: "Merchant Acquiring: Unit Overview"
id: payments-merchant-acquiring-overview
division: payments
classification: internal
doc_type: unit-overview
owner: "Head of Merchant Acquiring"
version: "1.2"
effective: 2026-04-01
review: 2027-04-01
summary: "What the Merchant Acquiring unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [acquirer-host, switchyard, anchor, beacon, acss-gateway]
policies: [pci-standard, third-party-risk-policy]
related: [payments-merchant-acquiring-procedure, pci-dss-compliance-mapping, payments-operating-model, payments-overview]
---

# Merchant Acquiring: Unit Overview

## Mandate

Merchant Acquiring lets businesses accept card payments in store, online and by phone. The unit signs merchants, provides terminals and online gateways, authorizes and settles transactions, handles chargebacks and monitors merchants for risk. The service is sold to businesses as Merchant Services by Business and Commercial Banking and delivered by Juniper Bay Payments.

## Services

- **Terminal and gateway provision** and management of terminals in the field.
- **Authorization and capture** of card payments through Wharf and Switchyard.
- **Settlement** to the merchant's account the next business day.
- **Merchant statements** and reporting.
- **Chargeback and dispute handling** with the card networks.
- **Merchant risk and compliance support**, including cardholder data security requirements.

## Teams

| Team | Role |
|---|---|
| Merchant Onboarding | Reviews applications, sets up merchants and terminals |
| Merchant Risk | Monitors merchants for fraud, excessive chargebacks and illegal activity |
| Settlement | Operates the daily settlement file and reconciliation |
| Chargebacks | Handles disputes and representments |
| Merchant Support | Answers merchant calls and manages terminal faults |
| Acquiring Products | Owns product rules and the operating guide |

## Key processes

1. **Onboarding.** Applications go through know-your-client checks, a business model review and sanctions screening before a merchant account is created.
2. **Authorization.** Transactions flow from terminals to Wharf, then through Switchyard to the card networks and issuers.
3. **Settlement.** Wharf builds the daily settlement file, which is posted to merchants' accounts and reconciled in Anchor.
4. **Monitoring.** Merchant Risk reviews chargeback ratios, refund patterns and sales anomalies and may hold settlement for suspect merchants.
5. **Cardholder data security.** Merchants must meet the card data security requirements; the unit tracks their compliance and helps them achieve it.

## Third-party dependency

Wharf is a vendor-hosted platform. The unit manages the vendor under the *Third-Party Risk Management Policy*, including annual assurance reviews, service level reviews and exit planning.

## Service levels

Settlement is next business day. Terminal faults are logged and prioritized by merchant type. Merchant Support is open on business days with an out-of-hours line for terminal outages.

## Contacts

Merchants contact Merchant Support or their relationship manager. The Head of Merchant Acquiring is the escalation point.
