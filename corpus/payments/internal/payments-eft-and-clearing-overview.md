---
title: "EFT and Clearing: Unit Overview"
id: payments-eft-and-clearing-overview
division: payments
classification: internal
doc_type: unit-overview
owner: "Head of EFT and Clearing"
version: "1.3"
effective: 2026-04-01
review: 2027-04-01
summary: "What the EFT and Clearing unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [current, acss-gateway, image-clearing, portside, tidewater, beacon]
products: [eft]
related: [payments-eft-and-clearing-procedure, eft-operating-guide, payments-canada-rules-compliance-mapping, payments-operating-model]
---

# EFT and Clearing: Unit Overview

## Mandate

EFT and Clearing runs the batch payment rails: pre-authorized debits, direct deposit credits, same-day EFT files and the clearing of cheque items. It exchanges files with the clearing and settlement system through ACSS Gateway and makes sure that every item is posted to the right account at the right time.

## Services

- **Direct deposit credits** for payroll, benefits and supplier payments.
- **Pre-authorized debits (PADs)** for business clients who collect payments from their customers.
- **Same-day EFT files** for clients that need funds to move on the day of submission.
- **Cheque image clearing** through the Cheque Image Exchange, including remote deposit items from the mobile app.
- **Returns and rejected items**, including PAD returns and disputes.

## Teams

| Team | Role |
|---|---|
| File Processing | Receives, validates and monitors incoming client files |
| Clearing and Settlement | Operates the exchange with the clearing system and reconciles settlement |
| Returns and Disputes | Handles returned items, PAD disputes and recalls |
| EFT Client Onboarding | Sets up new originators and file formats |
| EFT Products | Owns product rules, limits and operating guide |

## Key processes

1. **File receipt.** Clients send files through Portside or secure file transfer. File Processing validates format, client authority and control totals.
2. **Risk checks.** Beacon scores files and individual items; Payments Operations holds files that breach limits or look unusual.
3. **Exchange.** ACSS Gateway sends and receives batches in the clearing windows; the 6:00 p.m. ET next-day and 11:00 a.m. ET same-day submission cut-offs are published to clients.
4. **Posting.** Credits and debits are posted to Tidewater accounts and the ledger entries go to Anchor.
5. **Reconciliation.** Settlement positions are reconciled each day against the clearing system's reports.
6. **Returns.** Returned items are processed in the returns window and reported to originators.

## Service levels

Files received before cut-off are processed in the next clearing window. Returned items are posted to the originator the same business day they are received. Client onboarding for a new originator needs a risk review before first production.

## Contacts

Clients contact EFT Client Service through their relationship manager. Staff contact the Head of EFT and Clearing for escalations, and Payments Operations for out-of-hours incidents. Limits and monitoring thresholds for originators are held in *Electronic funds transfer (EFT): Pricing and Risk Parameters*.
