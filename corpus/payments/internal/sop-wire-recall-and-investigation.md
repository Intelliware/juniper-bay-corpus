---
title: "Wire Recalls, Returns and Investigations"
id: sop-wire-recall-and-investigation
division: payments
classification: internal
doc_type: sop
owner: "Head of Payments Operations"
version: "1.4"
effective: 2026-02-16
review: 2027-02-16
summary: "How Payments Operations requests recalls, answers beneficiary bank enquiries, handles fraud recalls and processes returned wires, including fees."
systems: [swift-gateway, current]
policies: [fraud-mgmt-policy]
refers_to: [sop-fraud-alert-triage, sop-payment-returns-and-unapplied-funds]
related: [domestic-wire-operating-guide, international-wire-operating-guide, sop-international-wire-processing, payments-payments-operations-overview, fraud-mgmt-policy]
---

# Wire Recalls, Returns and Investigations

## Purpose

This procedure covers the three ways a settled or sent wire comes back to the desk: a client asks for it to be recalled, another bank asks about or returns a wire, or fraud is suspected. It gives staff one route for each so the client receives a clear answer and funds are not lost to delay.

## Scope

Outgoing and incoming domestic and international wires handled in Current and SWIFT Gateway. Real-Time Rail return requests follow the Real-Time Payments procedures. Card and EFT disputes have their own procedures.

## Roles

| Role | Responsibility |
|---|---|
| Investigations analyst | Opens the case, sends and answers messages, tracks the reply |
| Investigations team lead | Approves fee waivers, decides on closure |
| Fraud Operations analyst | Takes over cases with a suspected fraud flag |
| Relationship manager or branch | Brings the client's request and passes back the outcome |
| Head of Payments Operations | Owns the procedure; sees monthly ageing |

## Trigger and frequency

A client request, an incoming investigation message, an incoming return, or a fraud referral. Cases are worked daily in the order of value date.

## Before you start

Case access in Current, the SWIFT Gateway message archive and the original payment reference. Confirm the requester's identity through Portside or branch verification before you open anything.

## Procedure

1. **Open the case.** The analyst records the payment reference, value date, amount, reason and requester in Current. Reason options are duplicate payment, technical error, incorrect beneficiary or suspected fraud.
2. **Triage the reason.** If the reason is suspected fraud, stop and pass the case to Fraud Operations the same hour, following *Payment Fraud Alert Triage*, and send the recall request in parallel so no time is lost.
3. **Check whether funds are still recoverable.** For a wire not yet released, cancel it in Current. For a released wire, continue.
4. **Send the request.** Send a recall or cancellation request through SWIFT Gateway with the reason code and the original references. For a domestic wire, send the request through the domestic channel in Current.
5. **Record the beneficiary bank's answer.** An accepted recall means the funds will return as a credit; a refusal needs the beneficiary's consent or a court order, and the analyst tells the client plainly that the money is not guaranteed to come back.
6. **Chase.** If there is no answer by the second business day, send a reminder. Do not send a third request without the team lead's approval.
7. **Process a return.** Funds that come back are credited in Current to the originating account at the value received. If the account is closed or the payer unknown, follow *Payment Returns and Unapplied Funds*.
8. **Apply fees.** Charge the investigation fee and any correspondent charges from the fee table in the operating guide. The team lead may waive a fee where the bank made the error.
9. **Close.** Tell the client the outcome in writing and close the case with the final amount recovered.

## Controls

Maker-checker on every fee waiver; a daily list of open cases without a beneficiary reply; no fund credit without a matching case reference.

## Exceptions and escalation

Cases open more than ten business days, any recall above the team lead's authority, and any case where the beneficiary bank alleges the wire was legitimate go to the Head of Payments Operations. Cases showing a pattern across clients are referred to Fraud Operations.

## Records

Case notes, messages and client letters are retained under the *Records Management and Retention Policy*.

## Service levels and measures

First response to the client within one business day; recall sent the same business day when reason and identity are confirmed; ageing of open cases reported monthly.

## Related documents

*Outgoing and incoming domestic wire: Staff Operating Guide*, *Outgoing International Wire Processing and Repair*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.3 | 2025-07-14 | Added fraud hand-off | Head of Payments Operations |
| 1.4 | 2026-02-16 | Added reminder cap | Head of Payments Operations |
