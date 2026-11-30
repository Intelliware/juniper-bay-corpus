---
title: "Outgoing International Wire Processing and Repair"
id: sop-international-wire-processing
division: payments
classification: internal
doc_type: sop
owner: "Head of Wires and High-Value Payments"
version: "3.0"
effective: 2026-04-15
review: 2027-04-15
summary: "How outgoing international wires are validated, screened, repaired, converted and sent, with cut-offs and tracking."
systems: [swift-gateway, current, breakwater]
policies: [payments-risk-policy, aml-atf-policy]
refers_to: [fx-conversion-markup, fx-conversion-markup-parameters, payment-limits-and-cutoffs, payment-limits-and-cutoffs-parameters, sop-sanctions-alert-disposition]
related: [international-wire-operating-guide, sop-wire-recall-and-investigation, payments-wires-and-high-value-payments-overview, payments-sanctions-screening-operations-overview]
---

# Outgoing International Wire Processing and Repair

## Purpose

This procedure sets out how an outgoing international wire travels from client instruction to release through SWIFT Gateway, and what the desk does when a payment fails validation, screening or funding. Its goal is a clean, correctly priced payment sent before the currency cut-off.

## Scope

Covers client and branch wires in any currency instructed through Portside, branches or Capital Markets. Excludes incoming wires, domestic wires and recalls (see *Wire Recalls, Returns and Investigations*).

## Roles

| Role | Responsibility |
|---|---|
| Wires operations analyst | Validates, repairs and releases wires |
| Wires team lead | Approves repairs and goodwill, owns the cut-off call |
| Sanctions Level 1 reviewer | Dispositions Breakwater alerts raised on the wire |
| Relationship manager | Contact for the client on pricing and missing details |
| Head of Wires and High-Value Payments | Owns the procedure |

## Trigger and frequency

Every outgoing instruction; the repair queue is worked continuously during business hours and cleared at each currency cut-off.

## Before you start

Current queue access, SWIFT Gateway message viewer, the Breakwater alert queue (read only) and the day's FX rate sheet.

## Procedure

1. **Receive the instruction.** Current creates the payment from the Portside or branch instruction and applies the structured-address checks required for ISO 20022 messages.
2. **Validate.** Current checks the beneficiary account and bank identifier, currency, purpose and the client's available funds and daily limit. Failures go to the repair queue with a reason code.
3. **Screen.** Current submits the payment to Breakwater. A clear result continues. A hit stops the payment and creates an alert; the Sanctions Level 1 reviewer works it under *Sanctions Payment Alert Disposition*. The wires analyst never clears an alert.
4. **Repair.** For each repair item, the analyst corrects only fields that can be proven from the instruction or client file (for example, a missing bank identifier). Anything that changes the beneficiary, amount or account number needs the client's written confirmation through Portside or the relationship manager.
5. **Book the FX.** For cross-currency wires, Current prices the conversion using the rate and markup rules in *Foreign Exchange Conversion Rate and Markup*; discounts beyond the relationship manager's authority are approved by the team lead before release. Record the rate reference in the payment.
6. **Check the cut-off.** Compare the payment's currency with the cut-offs in *Payment Limits, Cut-offs and Value Dating: Parameter Schedule*. Late items are value-dated forward and the client is told before the cut-off, not after.
7. **Release.** A second analyst approves any wire above the dual-approval value in the schedule. Current then sends the message through SWIFT Gateway.
8. **Track.** Match the acknowledgement from SWIFT Gateway. If none arrives by the next business morning, open a tracer and tell the client.

## Controls

Maker-checker on release above the schedule value; Breakwater result stored with the payment; daily reconciliation of sent messages to Current; weekly sample of repaired items by the team lead.

## Exceptions and escalation

Repairs older than one business day go to the team lead; repeated screening delays on one client go to the Head of Wires and High-Value Payments and the Sanctions Screening Operations lead. Correspondent charges absorbed as goodwill follow the schedule in *Outgoing and incoming international wire: Pricing and Risk Parameters*.

## Records

Instruction, repair evidence, screening result, FX reference and SWIFT acknowledgement are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Straight-through rate, repair queue age, wires missing cut-off, tracer volume and goodwill spend, reported monthly to Payments Operations management.

## Related documents

*Outgoing and incoming international wire: Staff Operating Guide*, *Wire Recalls, Returns and Investigations*, *Payments Risk Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.4 | 2025-09-22 | Added tracer step | Head of Wires and High-Value Payments |
| 3.0 | 2026-04-15 | Rewritten for ISO 20022 address rules | Head of Wires and High-Value Payments |
