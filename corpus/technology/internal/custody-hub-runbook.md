---
title: "Custody Hub Operations Runbook"
id: "custody-hub-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Operations Centres"
version: "1.2"
effective: 2026-08-10
review: 2027-08-11
summary: "How to run Custody Hub: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["custody-hub", "ballast", "galleon", "clearpoint"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["custody-hub-recovery-plan"]
related: ["custody-hub-system-overview", "ballast-system-overview", "galleon-system-overview", "clearpoint-system-overview", "incident-mgmt-standard"]
---

# Custody Hub Operations Runbook

## Purpose and scope

Custody Hub is the shared securities custody platform for wealth and capital markets. It manages custody accounts, corporate actions and the settlement interfaces to the CDS and DTC depositories, and it keeps the positions that Ballast, Galleon and Clearpoint reconcile against.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Custody Hub Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Custody Hub System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the overnight depository files from CDS and DTC were received and processed.
2. Check the settlement fails report and compare it with the prior day.
3. Review corporate actions with an election deadline in the next three business days.
4. Confirm position reconciliation with Ballast and Clearpoint shows no unexplained breaks.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:00 | Depository file receipt and load |
| 08:30 | Settlement instruction release |
| 12:00 | Intraday settlement status refresh |
| 17:00 | Corporate action notice capture and election deadlines |
| 20:00 | Position reconciliation with Ballast and Clearpoint |
| 22:00 | General-ledger posting to Anchor |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Settlement fails rising | Fails above the daily norm by the 12:00 refresh | Notify the Securities Operations duty lead and review the oldest fails first |
| Depository session down | No heartbeat from CDS or DTC for 10 minutes | Page Operations Centres platform on-call; Securities Operations switches to the depository portal |
| Reconciliation break | Break above tolerance after the 20:00 run | Open a priority 3 incident and assign to Securities Operations |

## Common incidents

### Settlement fails after a depository outage

**Symptom:** Instructions released but not confirmed

**Response:** Confirm the session is up, resend the held instructions in batches and review each fail against the counterparty's confirmation.

### Corporate action election missed

**Symptom:** A deadline passes with no election recorded

**Response:** Raise an operational risk event, contact the custodian for a late election if possible and tell the Wealth or Capital Markets desk concerned.

### Position break with Ballast

**Symptom:** Counts differ after reconciliation

**Response:** Compare trade-date and settlement-date positions, correct under dual control and record the root cause.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Custody Hub on-call.
2. **Custody Hub application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday window. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Custody Hub System Overview* needs the owner of the connected system as an approver.
