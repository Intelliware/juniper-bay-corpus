---
title: "Lynx Payment Release and Queue Management"
id: sop-lynx-payment-release
division: payments
classification: internal
doc_type: sop
owner: "Head of Wires and High-Value Payments"
version: "2.2"
effective: 2026-06-01
review: 2027-06-01
summary: "How Wires and High-Value Payments releases payments to Lynx, manages the Lynx queue with Treasury Operations and closes the day."
systems: [lynx-gateway, current, treasury-ops]
policies: [payments-risk-policy]
refers_to: [intraday-liquidity-monitoring, intraday-liquidity-monitoring-parameters, payment-limits-and-cutoffs, payment-limits-and-cutoffs-parameters]
related: [lynx-payments-operating-guide, sop-intraday-liquidity-management, payments-wires-and-high-value-payments-overview, payments-risk-policy, payments-canada-rules-compliance-mapping]
---

# Lynx Payment Release and Queue Management

## Purpose

This procedure tells the Wires and High-Value Payments desk how to release payments to Lynx, how to manage payments that wait in the Lynx queue, and how to close the day. It protects two things at once: clients whose payments are time-critical, and the settlement position that Treasury Operations funds at the Bank of Canada.

## Scope

In scope: outgoing Lynx payments originated by clients, by Capital Markets and Treasury, and payments routed from Current under the value rule in *Payment Limits, Cut-offs and Value Dating*. Out of scope: incoming payments, the Real-Time Rail (see *Real-Time Rail 24/7 Operations*) and international wires (see *Outgoing International Wire Processing and Repair*).

## Roles

| Role | Responsibility |
|---|---|
| Lynx release analyst | Reviews held items and releases them in Current; keeps the queue log |
| Wires desk team lead | Approves exceptions, re-sequences the queue, makes the cut-off call |
| Treasury Operations dealer | Funds the settlement position in Sounding Line and reports usage |
| Head of Wires and High-Value Payments | Owns the procedure; escalation point for client-impacting delays |
| Payments Operations incident manager | Takes over when a Lynx Gateway outage is declared |

## Trigger and frequency

Daily on Lynx business days, from the first exchange of the day until the end-of-day cash position is agreed. A release cycle runs continuously; the checkpoints below are fixed.

## Before you start

You need Current queue-management access, a read-only view of Sounding Line and the day's value-dating calendar. Confirm that Lynx Gateway shows a live session before the first release.

## Procedure

1. **Open the day.** The release analyst confirms in Lynx Gateway that the session is connected and that the overnight queue in Current is empty or explained.
2. **Confirm the opening position.** The Treasury Operations dealer posts the opening settlement balance and pledged collateral in Sounding Line. The analyst notes both in the queue log.
3. **Release in priority order.** Release time-critical items first (securities settlement, central-bank and market payments, client-flagged urgent payments), then the remainder in value order. Use the priority flag in Current; never re-key a payment.
4. **Apply the release controls.** Every payment above the dual-release value in *Payment Limits, Cut-offs and Value Dating: Parameter Schedule* needs a second approver in Current. A release analyst cannot approve their own entry.
5. **Check checkpoints.** At each throughput checkpoint, compare the share of value settled with the target in *Intraday Liquidity Monitoring: Parameter Schedule*. Tell the dealer if the desk is behind.
6. **Manage the queue.** If Lynx queues a payment for lack of funds, the analyst tells the dealer, who funds the position, moves collateral or asks Capital Markets to release incoming flows. Items that reach the age limit in the schedule are escalated under Exceptions.
7. **Call the cut-off.** Thirty minutes before the client cut-off, the team lead lists payments still unreleased and decides which to prioritise. Instructions after cut-off are value-dated to the next business day and the client is told through Portside or the relationship manager.
8. **End of day.** The analyst reconciles the Current release log to the Lynx Gateway statement, clears every difference or opens a break, and sends the signed log to Treasury Operations.

## Controls

- Dual release above the schedule value, with approver and time held in Current.
- Daily reconciliation of releases to the gateway statement, reviewed by the team lead.
- Queue log reviewed weekly by the Head of Wires and High-Value Payments.

## Exceptions and escalation

A payment waiting past the queue-age limit goes to the Treasury Operations dealer, then to the Head of Liquidity Management if it is still waiting at the next checkpoint. A gateway outage goes to the incident manager immediately. Clients with a time-critical payment affected are called by the relationship manager, not the desk.

## Records

Queue logs, approvals and reconciliations are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Measures: share of value settled by each checkpoint, queue ageing, payments released after cut-off, unresolved breaks at close. Targets are set in the schedules named above.

## Related documents

*Lynx high-value payments: Staff Operating Guide*, *Intraday Liquidity Management*, *Payments Risk Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-11-03 | Added dual-release step | Head of Wires and High-Value Payments |
| 2.2 | 2026-06-01 | Aligned checkpoints with intraday monitoring | Head of Wires and High-Value Payments |
