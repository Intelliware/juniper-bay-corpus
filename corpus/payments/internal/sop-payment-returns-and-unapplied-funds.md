---
title: "Payment Returns and Unapplied Funds"
id: sop-payment-returns-and-unapplied-funds
division: payments
classification: internal
doc_type: sop
owner: "Head of Payments Operations"
version: "1.5"
effective: 2026-04-06
review: 2027-04-06
summary: "How Payments Operations handles returned payments and funds that cannot be applied, including return reasons, suspense ageing, research and clearance deadlines."
systems: [current, anchor]
policies: [payments-risk-policy]
refers_to: [sop-wire-recall-and-investigation, sop-eft-file-processing]
related: [payments-payments-operations-overview, eft-operating-guide, domestic-wire-operating-guide, payments-risk-policy]
---

# Payment Returns and Unapplied Funds

## Purpose

Money that arrives but cannot be credited, and money that comes back after a payment fails, must not sit unexplained. This procedure tells Payments Operations how to classify these items, research them, pass them to the right owner and keep the suspense accounts in the general ledger clean.

## Scope

Incoming payments with missing or invalid beneficiary data, returned outgoing wires, EFT returns and items held in suspense accounts in Current and Anchor. Card refunds and merchant settlements are handled elsewhere.

## Roles

| Role | Responsibility |
|---|---|
| Returns analyst | Classifies and researches each item |
| Suspense accountant | Reconciles suspense accounts in Anchor and signs the ageing report |
| Payments Operations team lead | Approves returns to payer and write-offs |
| Client service representative | Contacts clients to claim or confirm funds |
| Head of Payments Operations | Owns the procedure |

## Trigger and frequency

Items are classified daily. The suspense ageing report is produced weekly and reviewed monthly.

## Before you start

Access to the Current exception queue, the Anchor suspense ledger and the return reason code list.

## Procedure

1. **Receive the item.** Funds that fail automatic credit arrive in the Current exception queue with a reason: account closed, account name mismatch, invalid account, regulatory hold, or insufficient data. Returned items arrive with the return reason from the other bank.
2. **Classify.** The analyst assigns one of four classes: return to sender, credit after repair, client claim required, or no owner found.
3. **Research.** Search by account, name, reference and previous activity. For repair, use only information in the payment, the client profile or a verified client contact. Do not guess.
4. **Credit or return.** A repaired item is credited in Current. If the account is closed or the beneficiary is not a client, return the funds to the sender with the proper reason code by the end of the next business day.
5. **Post to suspense.** If neither is possible, post to the suspense account in Anchor with the case reference. Nothing may be posted to a client account without evidence of ownership.
6. **Chase.** Request information from the sending institution after three business days if the owner is still unknown. Record every request.
7. **Age and clear.** The suspense accountant reviews the ageing each week. Items older than the first ageing band go to the team lead; those beyond the final band need a decision to return, hold under unclaimed balances rules or write off, approved by the Head of Payments Operations.
8. **Close.** Tell the client or sender of the result and close the item in Current.

## Controls

Maker-checker for every credit that follows a repair; weekly reconciliation of the suspense ledger to Current; no item may leave suspense without the case reference; monthly ageing presented to the Head of Payments Operations.

## Exceptions and escalation

Items possibly linked to sanctions or fraud go to the relevant team before any credit or return. Items above the team lead's authority go to the Head of Payments Operations. Any suspense balance unexplained at month end goes to the Finance controller.

## Records

Item history, research notes, communications and ageing reports are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Items classified the day received, returns completed the next business day, share of suspense by age band, unexplained balance at month end.

## Related documents

*Wire Recalls, Returns and Investigations*, *EFT File Processing and ACSS Exchange*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.4 | 2025-11-24 | Added ageing review | Head of Payments Operations |
| 1.5 | 2026-04-06 | Chase step added | Head of Payments Operations |
