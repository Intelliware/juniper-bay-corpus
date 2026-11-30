---
title: "Wire Recall and Amendment Request Procedure"
id: payments-wires-and-high-value-payments-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of Wires and High-Value Payments"
version: "2.2"
effective: 2026-06-01
review: 2027-06-01
summary: "How the Wires and High-Value Payments unit handles a client request to recall or amend a wire that has already been sent."
systems: [current, swift-gateway, anchor, portside]
products: [domestic-wire, international-wire]
related: [payments-wires-and-high-value-payments-overview, domestic-wire-operating-guide, international-wire-operating-guide, payments-operating-model]
---

# Wire Recall and Amendment Request Procedure

## Purpose

This procedure sets out how Wire Repair and Returns staff process a client's request to recall or amend a domestic or international wire. A recall asks the receiving institution to return funds; an amendment asks it to correct a field such as a beneficiary name or reference. Neither is guaranteed, and the receiving institution decides. The wider repair process is in the *Wire Repair and Returns Runbook*.

## Roles

- **Client Service analyst:** receives the request and verifies the requester.
- **Repair and Returns analyst:** creates and sends the message.
- **Repair and Returns team lead:** reviews each recall before it is sent.
- **Fraud Operations analyst:** consulted if the request alleges fraud.

## Steps

1. **Verify the requester.** The request must come from an authorized signer of the client through Portside, or by call-back to a number held on file. Do not accept an email alone.
2. **Find the payment.** Locate the wire in Current using the payment reference. Confirm the status: sent, settled, credited or returned.
3. **Classify the reason.** Duplicate payment, wrong beneficiary, wrong amount, fraud, or other. If fraud is alleged, alert Fraud Operations at once and treat the request as urgent.
4. **Check for a cut-off effect.** A wire not yet released can be cancelled inside Current. This is a cancellation, not a recall, and no recall fee is charged.
5. **Create the message.** Create a recall or amendment request in Current. Include the reason code and the client reference.
6. **Second check.** The team lead reviews the message against the request. The person who creates the message cannot be the one who approves it.
7. **Send and track.** Send the request through SWIFT Gateway for international wires or the domestic channel for domestic wires. Record the expected response date.
8. **Chase.** If there is no response after five business days, send a reminder. After ten, escalate to the unit's correspondent contact.
9. **Close.** When funds are returned, credit the client and apply the returned wire handling fee, unless the original error was ours. Record the outcome in the case.

## Fees and client communication

The recall or amendment fee is in the public *Juniper Bay Payments Wire and EFT Fees and Cut-off Times* schedule. Tell the client at the start that the receiving institution may refuse and that any correspondent charges cannot be refunded.

## Controls and records

- Every request is logged with requester, verification method, reason code and approver.
- Records are kept under the group retention schedule.
- A weekly report of open recalls older than five business days goes to the Head of Wires and High-Value Payments.
