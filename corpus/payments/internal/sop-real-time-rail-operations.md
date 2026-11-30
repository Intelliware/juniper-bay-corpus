---
title: "Real-Time Rail 24/7 Operations"
id: sop-real-time-rail-operations
division: payments
classification: internal
doc_type: sop
owner: "Head of Real-Time Payments"
version: "1.5"
effective: 2026-09-14
review: 2027-09-14
summary: "How the Real-Time Payments unit runs the Real-Time Rail around the clock: monitoring, settlement position, fraud holds and out-of-hours incident escalation."
systems: [rtr-gateway, current, beacon]
policies: [payments-risk-policy, fraud-mgmt-policy]
refers_to: [payment-limits-and-cutoffs, payment-limits-and-cutoffs-parameters, payment-fraud-scoring, payment-fraud-scoring-parameters, real-time-rail-launch-charter, sop-fraud-alert-triage]
related: [rtr-payments-operating-guide, payments-real-time-payments-overview, real-time-rail-launch-status-report, sop-intraday-liquidity-management, payments-risk-policy]
---

# Real-Time Rail 24/7 Operations

## Purpose

The Real-Time Rail has no closing time, and payments on it are final. This procedure tells the Real-Time Payments unit how to watch the service at every hour, keep the settlement position funded, act on fraud holds inside the response window, and escalate when something breaks at 03:00. Juniper Bay Payments has been live on the rail since phase 1 of the *Real-Time Rail Launch: Programme Charter*; phase 2 work continues and handover of the programme to this unit follows the charter's schedule.

## Scope

Incoming and outgoing Real-Time Rail payments and requests for payment, for business and personal clients through Portside and Gull. Out of scope: Lynx and other settlement systems.

## Roles

| Role | Responsibility |
|---|---|
| Real-time operations analyst | Watches the monitoring console, works the shift checklist |
| Fraud Operations hold analyst | Decides held payments, as in *Payment Fraud Alert Triage* |
| Treasury Operations dealer | Funds the Real-Time Rail settlement position in Sounding Line |
| On-call incident manager | Leads any out-of-hours incident |
| Head of Real-Time Payments | Owns the procedure and the service objective |

## Trigger and frequency

Continuous, in three shifts every day of the year, with a documented hand-over at each change.

## Before you start

Console access to RTR Gateway and Current, the Beacon real-time queue, the shift log and the on-call roster. Read the previous shift's hand-over note before you take the desk.

## Procedure

1. **Take over the shift.** Read the hand-over note, confirm the RTR Gateway connection and sign the log.
2. **Run the checks.** At the start of each shift, check connection health, message backlog, response times and error rates against the thresholds in the monitoring runbook.
3. **Watch the settlement position.** The dealer reports the prefunded position; the analyst compares it with expected outflows for the shift. If it is projected to fall short, the dealer tops it up before the shortfall occurs.
4. **Keep fraud holds moving.** Payments held by Beacon appear in the hold queue. The analyst checks that every hold is owned by Fraud Operations and is within the response window set out in the fraud triage procedure; unowned holds are escalated to the on-duty fraud team lead.
5. **Manage limits.** Check that client limits and the daily client caps in *Payment Limits, Cut-offs and Value Dating: Parameter Schedule* are applied; no analyst may raise a limit. Limit exceptions go through the Payments Risk Committee route.
6. **Declare an incident.** When monitoring shows a connectivity loss, rising declines or an unresponsive RTR Gateway, the analyst calls the on-call incident manager, who classifies severity under the *Payments Risk Policy* and starts the incident bridge.
7. **Communicate.** For a client-facing impact, the incident manager asks Digital to update Gull and Portside status notices and tells relationship managers for clients with large volumes.
8. **Close the shift.** Complete the log with incidents, holds still open and the next shift's watch items.

## Controls

Dual-signed shift hand-over; settlement position reviewed by a dealer every shift; every change to RTR Gateway or Current in production goes through change management, and none may be made during a declared incident without the incident manager's approval.

## Exceptions and escalation

Severity 1 incidents are escalated to the Head of Real-Time Payments immediately and follow the notification times in the *Payments Risk Policy: Limits and Delegated Authorities Schedule*. A held payment approaching the response window goes to the fraud team lead; the Head of Fraud Operations is the final escalation.

## Records

Shift logs, incident records and settlement reports are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Availability against the objective, mean time to detect and to restore, held payments decided within the window, and unplanned out-of-hours callouts. Reported monthly to the Payments Risk Committee.

## Related documents

*Real-time payments (Real-Time Rail): Staff Operating Guide*, *Real-Time Payments: Unit Overview*, *Intraday Liquidity Management*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.4 | 2026-02-03 | Added request for payment | Head of Real-Time Payments |
| 1.5 | 2026-09-14 | Shift checks and incident steps revised | Head of Real-Time Payments |
