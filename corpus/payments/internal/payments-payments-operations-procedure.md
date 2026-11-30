---
title: "End-of-Day Reconciliation and Queue Clearance Procedure"
id: payments-payments-operations-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of Payments Operations"
version: "2.3"
effective: 2026-05-15
review: 2027-05-15
summary: "How Payments Operations reconciles each rail at end of day and clears or carries over open payment queues."
systems: [current, anchor, tidewater, lynx-gateway, rtr-gateway, acss-gateway, swift-gateway]
related: [payments-payments-operations-overview, payments-risk-policy, payments-incident-review-02, payments-operating-model]
---

# End-of-Day Reconciliation and Queue Clearance Procedure

## Purpose

At the end of every business day Payments Operations proves that the money recorded in Current, in the general ledger in Anchor, in client accounts in Tidewater and at the clearing and settlement systems all agree, and decides what to do with payments still in queues. The procedure supports accurate client balances, correct settlement and early detection of errors such as duplicated files.

## Roles

- **Reconciliation analyst:** performs the matching and investigates breaks.
- **Payments Operations shift lead:** owns the end-of-day sign-off.
- **Exceptions analyst:** works open payments.
- **Head of Payments Operations:** reviews unresolved breaks.

## Steps

1. **Confirm the day's cut-offs have passed** for wires, Lynx, EFT files and card settlement. The Real-Time Rail continues across the day boundary; reconcile to the rail's own cycle times.
2. **Run the reconciliation jobs** in Current for each rail: messages sent and received against confirmations from Lynx Gateway, ACSS Gateway, SWIFT Gateway and RTR Gateway.
3. **Compare settlement positions** with the clearing and settlement reports and with the nostro and settlement account statements. Confirm any differences with Group Treasury.
4. **Tie to the ledger.** Check that Current's postings equal the entries in Anchor and the movements on Tidewater accounts. Account for timing differences explicitly.
5. **Classify breaks.** Missing, duplicate, amount difference, timing or unknown. Open a ticket for each.
6. **Investigate.** Breaks older than the working day are assigned to a named analyst. Watch for patterns: identical batch totals, repeated references or unusual repeat amounts may signal duplicate files or fraud.
7. **Review queues.** For each held, stuck or repair queue, decide: release if approvals are complete, return, or carry over with a reason. Do not release a payment merely to empty a queue; sanctions and fraud holds remain.
8. **Notify.** Tell Fraud Operations and Sanctions Screening Operations about carried-over holds. Inform the relationship manager if a client payment will miss value date.
9. **Sign off.** The shift lead reviews the break report and carried-over list and signs off. Unresolved breaks go on the Head of Payments Operations' morning report.

## Controls and records

- The analyst who performs the reconciliation does not sign off.
- Breaks above the escalation criteria in the *Payments Risk Policy* go to the Head of Payments Operations the same day.
- Reconciliation evidence, break tickets and sign-off are kept under the group retention schedule.
- The monthly count and ageing of breaks is reported to the Payments Risk Committee.
