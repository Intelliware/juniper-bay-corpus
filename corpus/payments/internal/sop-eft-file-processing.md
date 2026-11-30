---
title: "EFT File Processing and ACSS Exchange"
id: sop-eft-file-processing
division: payments
classification: internal
doc_type: sop
owner: "Head of EFT and Clearing"
version: "2.5"
effective: 2026-05-04
review: 2027-05-04
summary: "How EFT and Clearing receives client payment files, validates them, checks originator exposure, exchanges items with ACSS and reconciles settlement."
systems: [acss-gateway, current, portside]
policies: [payments-risk-policy]
refers_to: [payment-limits-and-cutoffs, payment-limits-and-cutoffs-parameters]
related: [eft-operating-guide, sop-pad-disputes, sop-payment-returns-and-unapplied-funds, payments-eft-and-clearing-overview, payments-canada-rules-compliance-mapping]
---

# EFT File Processing and ACSS Exchange

## Purpose

This procedure describes how EFT and Clearing takes a client's direct deposit or pre-authorized debit file from Portside, checks it, exchanges the items through the Automated Clearing Settlement System (ACSS) and reconciles the result. It exists so that each file is complete, within the originator's limits and delivered inside the exchange window, and so that a bad file is stopped before money moves.

## Scope

Files received through Portside, secure file transfer or branch-assisted upload, for credits (direct deposit, payroll) and debits (pre-authorized debits). Cheque clearing and Real-Time Rail payments are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| EFT file operator | Monitors receipt, runs validation, releases files |
| Exposure analyst | Reviews originator exposure and limit exceptions |
| Clearing settlement analyst | Runs the ACSS exchange and the settlement reconciliation |
| EFT team lead | Approves exceptions and holds; decides on late files |
| Head of EFT and Clearing | Owns the procedure |

## Trigger and frequency

Each business day, in waves from file receipt to the final exchange window. Files received after the file cut-off in *Payment Limits, Cut-offs and Value Dating: Parameter Schedule* are scheduled for the next exchange.

## Before you start

Access to the Current file queue, ACSS Gateway console and the originator limits report. Check that the day's ACSS calendar and any holiday processing note are loaded.

## Procedure

1. **Receive.** Portside delivers the file to Current. The file operator confirms the file name, sequence number and control totals against the client's registered profile.
2. **Reject duplicates.** Current compares the file hash and sequence with the last ten files from the originator. A duplicate or out-of-sequence file is held and the client is called before anything is processed.
3. **Validate the structure.** Run the format and field checks: routing and account formats, transaction codes, dates and totals. Any file with a header or trailer failure is rejected as a whole; item-level failures are rejected as items.
4. **Check exposure.** The exposure analyst compares the file value and the day's cumulative debits with the originator's limits in the schedule. A file within limits continues. A file above limits is held for the team lead, who either rejects it or obtains the approval required by the schedule.
5. **Release to exchange.** The file operator releases the file in Current to the next exchange window. The release records who and when.
6. **Exchange through ACSS.** ACSS Gateway sends outgoing items and receives incoming ones. The settlement analyst confirms acknowledgements for every file sent and records any not acknowledged.
7. **Handle returns.** Items returned by other institutions are matched to the original in Current and posted back to the originator, using the process in *Payment Returns and Unapplied Funds* for items that cannot be applied.
8. **Reconcile settlement.** The settlement analyst compares the net position in the ACSS settlement statement with Current's totals and with the settlement account balance, and clears or breaks every difference by the end of day.

## Controls

Duplicate-file detection; hold and review of any file over its limits; a second person approves any file release outside the normal window; a daily reconciliation signed by the settlement analyst and reviewed by the team lead.

## Exceptions and escalation

A suspected duplicate or fraudulent file goes to the team lead at once and to Fraud Operations if any funds may already have left. A file that cannot meet its exchange window goes to the Head of EFT and Clearing, who decides whether to contact the client. A settlement difference that is not explained at close goes to Treasury Operations.

## Records

Original files, validation reports, release approvals and reconciliations are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Files released before each exchange window, validation failures per hundred files, returns processed within the day received, unreconciled items at close. Reported monthly to the Payments Risk Committee through the unit scorecard.

## Related documents

*Electronic funds transfer (EFT): Staff Operating Guide*, *Pre-Authorized Debit Disputes and Reimbursement*, *Payments Canada rules compliance mapping*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.4 | 2025-10-06 | Added duplicate-file check | Head of EFT and Clearing |
| 2.5 | 2026-05-04 | Clarified hold approval | Head of EFT and Clearing |
