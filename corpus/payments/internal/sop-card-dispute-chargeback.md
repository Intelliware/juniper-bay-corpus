---
title: "Card Dispute, Chargeback and Representment"
id: sop-card-dispute-chargeback
division: payments
classification: internal
doc_type: sop
owner: "Head of Card Issuing Processing"
version: "2.0"
effective: 2026-01-12
review: 2027-01-12
summary: "How card disputes are taken, credited provisionally, charged back within network timelines, represented, arbitrated and written off."
systems: [cardinal, switchyard]
policies: [pci-standard, complaint-handling-policy]
refers_to: [chargeback-and-dispute-liability, chargeback-and-dispute-liability-parameters]
related: [debit-card-operating-guide, payments-card-issuing-processing-overview, pci-standard, complaint-handling-policy]
---

# Card Dispute, Chargeback and Representment

## Purpose

When a cardholder disputes a transaction, Juniper Bay acts as the issuing bank: it protects the client, then recovers the money from the merchant's bank through the card networks' dispute process. This procedure sets the steps and the deadlines, and says who may credit a client or write a loss off.

## Scope

Credit and debit card transactions disputed by cardholders: unrecognized, not received, not as described, duplicate and incorrect amount. Fraud investigations are handled by Fraud Operations; this procedure covers the dispute that follows.

## Roles

| Role | Responsibility |
|---|---|
| Dispute intake agent | Takes the dispute, checks eligibility and records the reason |
| Chargeback analyst | Prepares and files the chargeback and responds to representment |
| Disputes team lead | Approves credits above the analyst limit, arbitration and write-offs |
| Cardholder contact agent | Informs the cardholder of progress |
| Head of Card Issuing Processing | Owns the procedure |

## Trigger and frequency

A cardholder contacts the bank about a transaction. Work is daily, with a deadline diary kept in Cardinal.

## Before you start

You need Cardinal dispute access and the Switchyard authorization record. Read the network time limits listed in *Card Dispute and Chargeback Liability: Parameter Schedule*; they differ by reason.

## Procedure

1. **Take the dispute.** The agent confirms the cardholder's identity, the transaction in Cardinal, and what the cardholder has already tried with the merchant. Record the reason code and attach supporting documents.
2. **Check eligibility.** Confirm the transaction is within the time limit for the reason and that it is a type the networks allow to be charged back. If it is outside the limit, tell the cardholder and offer the complaint route.
3. **Block if needed.** If the card may be compromised, block it in Cardinal and refer to Fraud Operations before continuing.
4. **Credit provisionally.** For credit cards, apply a provisional credit in Cardinal under the rules in *Card Dispute and Chargeback Liability*. The analyst credits within the authority limit in the schedule; amounts above go to the team lead.
5. **File the chargeback.** Submit the chargeback through Cardinal to the network, with evidence, inside the network deadline. Record the filing date and the deadline for the merchant's reply.
6. **Review representment.** If the merchant bank represents, the analyst reviews the evidence the same week. A valid response is accepted and the credit is reversed with notice to the cardholder; a weak one is countered.
7. **Pre-arbitration and arbitration.** The team lead decides whether to proceed, weighing the amount, fee and chance of success. The decision and the reasons are recorded.
8. **Close and write off.** Finish the case with the outcome. Where the loss falls on Juniper Bay, the team lead approves the write-off under the authority in the schedule.

## Controls

Weekly review of cases within seven days of a network deadline; provisional credits above the analyst limit require a second approver; a monthly dispute ratio is reported to the Payments Risk Committee.

## Exceptions and escalation

Missed network deadlines are reported to the Head of Card Issuing Processing the same day, with a decision on whether to compensate the cardholder. Patterns of disputes on one merchant go to the Merchant Acquiring unit and Fraud Operations.

## Records

Dispute files, evidence, network messages and decisions are kept under the *Records Management and Retention Policy* and the *Payment Card Data Security Standard*; no full card number may be stored in case notes.

## Service levels and measures

Chargebacks filed within the network deadline, provisional credit applied within one business day, win rate on representment, write-off value. 

## Related documents

*Juniper Bay Debit Card: Staff Operating Guide*, *Card Issuing Processing: Unit Overview*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-05-26 | Added arbitration decision record | Head of Card Issuing Processing |
| 2.0 | 2026-01-12 | Deadline diary and weekly review | Head of Card Issuing Processing |
