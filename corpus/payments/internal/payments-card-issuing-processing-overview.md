---
title: "Card Issuing Processing: Unit Overview"
id: payments-card-issuing-processing-overview
division: payments
classification: internal
doc_type: unit-overview
owner: "Head of Card Issuing Processing"
version: "1.2"
effective: 2026-04-01
review: 2027-04-01
summary: "What the Card Issuing Processing unit does: mandate, services, teams, key processes, systems, service levels and contacts."
systems: [switchyard, cardinal, atm-fleet, beacon, tidewater, anchor]
products: [debit-card]
policies: [pci-standard]
related: [payments-card-issuing-processing-procedure, debit-card-operating-guide, pci-dss-compliance-mapping, payments-operating-model]
---

# Card Issuing Processing: Unit Overview

## Mandate

Card Issuing Processing runs the processing behind the cards Juniper Bay issues: it authorizes transactions, manages the connections to the card networks, produces and settles clearing files and operates the debit card hot list. It does not own the credit card account itself, which belongs to the retail business on Cardinal, but it processes every authorization request that comes from the card networks and from Shoreline ATMs.

## Services

- **Authorization switching** for debit and credit cards: ATM, point-of-sale and online purchases, through Switchyard.
- **Network connectivity** to the card networks, including certificates, keys and certification of changes.
- **Clearing and settlement** of card transactions with the card networks and posting to Tidewater and Anchor.
- **Card production and PIN services** with the card manufacturer and tokenization services for the mobile app wallet.
- **Hot list and card status services** for lost, stolen or compromised cards.
- **Disputes processing support** for the Card Disputes team in Retail.

## Teams

| Team | Role |
|---|---|
| Authorization Operations | Monitors the switch and authorization rates, handles stand-in and failover |
| Settlement and Reconciliation | Handles clearing files, settlement and chargeback processing |
| Card Services Support | Hot-listing, card status changes, PIN and card production queries |
| Network and Certification | Network connectivity, scheme mandates and certification of changes |
| Cards Products | Owns product parameters and operating guides |

## Key processes

1. **Authorization.** A request arrives at Switchyard, which checks card status, balance or credit availability, limits and Beacon's fraud score, then returns a decision in under a second.
2. **Stand-in.** If a downstream system is not available, Switchyard applies pre-agreed stand-in rules approved by Payments Risk.
3. **Clearing.** Files from the card networks are matched with authorizations and posted overnight.
4. **Settlement.** The unit reconciles settlement to the network reports daily and reports breaks to Payments Operations.
5. **Compliance.** The unit maintains the cardholder data environment under the *Payment Card Data Security Standard*.

## Service levels

Authorization services run around the clock. Planned changes to the switch require advance notice to the card networks and to Retail card services. Hot-list updates are effective immediately.

## Contacts

Branch and contact-centre staff contact Card Services Support through the service desk. The Head of Card Issuing Processing is the escalation point. Debit card limits are held in the confidential *Juniper Bay Debit Card: Pricing and Risk Parameters* document and must not be quoted to clients.
