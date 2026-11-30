---
title: "Lost or Stolen Card Hotlisting Procedure"
id: payments-card-issuing-processing-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of Card Issuing Processing"
version: "2.0"
effective: 2026-06-01
review: 2027-06-01
summary: "How Card Services Support hot-lists a lost, stolen or compromised debit or credit card and arranges a replacement."
systems: [switchyard, cardinal, beacon, atm-fleet, notify]
products: [debit-card]
policies: [pci-standard]
related: [payments-card-issuing-processing-overview, debit-card-operating-guide, payments-fraud-operations-overview, pci-standard]
---

# Lost or Stolen Card Hotlisting Procedure

## Purpose

When a card is lost, stolen or suspected compromised, it must be blocked quickly so that further authorizations are declined while the client is protected from loss. This procedure sets out how Card Services Support hot-lists a card in Switchyard and Cardinal and arranges a replacement. It applies to debit cards and to credit cards processed through Switchyard.

## Roles

- **Contact-centre agent or branch staff member:** takes the client's report and starts the request.
- **Card Services Support analyst:** completes the hot-list action and the replacement order.
- **Fraud Operations analyst:** reviews recent activity when fraud is suspected.
- **Card Services Support team lead:** approves exceptions and bulk hot-lists.

## Steps

1. **Verify the client** using the identification process for the channel. Do not read out card numbers; use the last four digits.
2. **Choose the reason.** Lost, stolen, not received, suspected compromise or fraudulent use. The reason code decides the downstream treatment.
3. **Hot-list the card.** The agent submits the request from the client record; Switchyard blocks the card for new authorizations within seconds, and Cardinal updates the credit account status. Confirm that the status shows blocked.
4. **Review recent activity.** Ask the client about transactions in the previous 48 hours. Mark unrecognized transactions and open a fraud case in Beacon, which transfers to Fraud Operations.
5. **Stop digital wallet tokens** linked to the card. This is automatic for the mobile app wallet but must be confirmed for other wallets.
6. **Order a replacement.** Choose the delivery address on file. Changes of address in the same call need extra verification. Explain the expected delivery time and the temporary options, such as a branch instant issue where available.
7. **Notify the client.** Signal Flag sends a confirmation message; staff confirm that the contact details are correct.
8. **Follow up.** Fraud Operations contacts the client about any disputed transactions and, where appropriate, starts a reimbursement.
9. **Record.** Save the case with reason, time of report and time of block.

## Controls and records

- Hot-listing is not reversible by the agent who made it; reactivation of a hot-listed card needs a team lead and an identity re-check.
- Bulk hot-lists, for example after a data compromise at a merchant, are approved by the Head of Card Issuing Processing and Fraud Operations jointly.
- Card data is never recorded in notes or emails, in line with the *Payment Card Data Security Standard*.
- A weekly report of time from report to block goes to the Head of Card Issuing Processing.
