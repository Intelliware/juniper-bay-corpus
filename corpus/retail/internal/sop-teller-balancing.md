---
title: "Teller and Vault Daily Balancing"
id: sop-teller-balancing
division: retail
classification: internal
doc_type: sop
owner: "Head of Branch Network"
version: "3.1"
effective: 2026-02-02
review: 2027-02-02
summary: "How tellers and branch managers balance cash drawers and the vault at day end under dual control, investigate variances and order or ship cash."
systems: [teller-one, vaultline]
policies: [operational-risk-framework, physical-security, records-retention]
refers_to: [branch-cash-limits-and-balancing, branch-cash-limits-and-balancing-parameters]
related: [retail-branch-network-procedure, teller-one-runbook, vaultline-runbook, sop-atm-cash-replenishment]
---

# Teller and Vault Daily Balancing

## Purpose

This procedure tells branch staff how to prove, every business day, that the cash and cash items they hold agree with the records in Teller One and Vaultline. It also covers what to do when they do not agree, and how cash is ordered and shipped to keep the branch within its approved holdings.

## Scope

All Juniper Bay branches and the cash handled by tellers, the head teller, the Branch Manager and the cash centre. It excludes ATM cash, which follows *ATM Cash Forecasting and Replenishment*, and cash held by armoured carriers.

## Roles

| Role | Responsibility |
|---|---|
| Teller | Counts and balances own drawer, reports variances |
| Head Teller | Verifies drawers, balances the vault, prepares cash orders |
| Branch Manager | Holds one of two vault keys or codes, approves variances and cash orders |
| Regional Branch Operations Manager | Reviews repeated variances and over-limit holdings |
| Cash Centre Analyst | Fills cash orders, confirms shipment totals in Vaultline |
| Branch Security and Cash Control | Consulted on suspected loss or theft |

## Trigger and frequency

Drawers are balanced at the close of each teller's shift and again at branch close. The vault is balanced at the end of every business day. Cash orders are placed on the scheduled order days in the Vaultline calendar.

## Before you start

Tellers need an open Teller One session and a counted drawer. The Head Teller and Branch Manager need their Vaultline credentials and, for vault access, the dual-control codes. The branch's holding limits and the variance tolerances are in the *Branch Cash Limits and Teller Balancing: Parameter Schedule*. Staff do not need to memorise them, because Teller One displays the tolerance on the balancing screen.

## Procedure

1. **Close the transaction session.** The teller finishes the last client transaction, completes pending cheque deposits and puts unprocessed items on the teller's desk with a note.
2. **Count the drawer.** Count cash by denomination in the Teller One balancing screen, with the drawer open only to the teller. Counting is done once, then repeated for any denomination that is out.
3. **Compare to the system.** Teller One shows the system cash position. If the counted total equals it, the teller confirms and signs off.
4. **Investigate a difference.** If counted cash differs, the teller rechecks the tape, reverses any keying error with the Head Teller's approval, and looks for transposed or unposted items for up to 20 minutes before reporting.
5. **Report the variance.** The teller records the shortage or overage with a reason code in Teller One. Any variance that is above the tolerance shown on screen needs the Head Teller's review before sign-off.
6. **Verify the drawer.** The Head Teller counts a drawer that is out of balance, or any drawer selected by the random check, in the presence of the teller. Matching counts are initialed.
7. **Seal excess cash.** Cash above the teller's drawer limit is moved to the vault during the day under a two-person transfer recorded in Teller One and Vaultline.
8. **Balance the vault.** At close, the Head Teller and Branch Manager, never the same person alone, count the vault, strapped cash, coin and foreign cash. They enter the counts in Vaultline and both sign electronically.
9. **Reconcile to the branch ledger.** Vaultline posts the branch total to Anchor through the nightly feed. The Head Teller checks that the branch cash total in Vaultline agrees with the Teller One day total and notes any difference.
10. **Place or confirm cash orders.** On order days the Head Teller proposes an order, based on the forecast in Vaultline, and the Branch Manager approves it. On receiving a shipment the Head Teller and a second employee open the sealed bag together, count it and confirm it in Vaultline. A shortage in a sealed delivery is reported to the cash centre the same day.
11. **Secure the vault and branch.** Close and lock the vault, set the alarm and record the closing in the branch log.

## Controls

- Dual control on all vault access and all cash transfers.
- Tellers never balance a drawer alone if they are above a variance tolerance.
- A surprise cash count of every vault by Branch Security and Cash Control, as set in the annual audit plan.
- Variances are visible by teller, branch and reason in a weekly Vaultline report.

## Exceptions and escalation

A variance that cannot be explained by close of business is escalated by the Branch Manager to the Regional Branch Operations Manager by 17:00 ET the same day. A suspected theft is escalated immediately to Branch Security and Cash Control, who decide whether to involve Corporate Security and the police. A branch over its holding limit at close must order a pick-up, or the Regional Branch Operations Manager approves a documented temporary excess. Repeated variances by the same teller lead to a coaching plan; they are not treated as misconduct without investigation.

## Records

Balancing sheets, count records, variance reports and shipment confirmations are kept in Teller One and Vaultline under the *Records Management and Retention Policy*. Paper count sheets are shredded after the retention period.

## Service levels and measures

- Every drawer balanced and the vault confirmed in Vaultline before the branch is released from the day's closing.
- Variance reported within the same business day.
- Cash orders confirmed within one business day of delivery.
- Branch variance rate and over-limit days are reported monthly to the Group Head, Personal Banking.

## Related documents

*Branch Cash Limits and Teller Balancing* (methodology); *Branch Cash Limits and Teller Balancing: Parameter Schedule*; *ATM Cash Forecasting and Replenishment*; *Teller One Operations Runbook*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-03-03 | Vault dual control added to Vaultline | Head of Branch Network |
| 3.0 | 2025-09-15 | Shipment receiving steps rewritten | Head of Branch Network |
| 3.1 | 2026-02-02 | Added surprise counts and over-limit escalation | Head of Branch Network |
