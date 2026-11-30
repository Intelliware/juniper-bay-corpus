---
title: "Clearpoint Operations Runbook"
id: clearpoint-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Operations Centres"
version: "1.3"
effective: 2026-05-11
review: 2027-05-11
summary: "How to run Clearpoint: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [clearpoint, crestline, equities-oms, custody-hub, swift-gateway, anchor]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [clearpoint-recovery-plan]
related: [clearpoint-system-overview, custody-hub-runbook, crestline-runbook, equities-oms-runbook, incident-mgmt-standard]
---

# Clearpoint Operations Runbook

## Purpose and scope

This runbook is for the securities operations on-call, the service desk and Application Engineering support. It describes the routine for Clearpoint, its alerts and the fixes used most often. Recovery objectives and test results are in the confidential *Clearpoint Disaster Recovery and Resilience Plan* and are not stated here. System context is in the *Clearpoint System Overview*.

## Daily checks

Log the results in Deckhand by 06:30 Eastern.

1. Confirm the overnight reconciliation batch completed and list its breaks by age.
2. Check the confirmation queue: unmatched confirmations older than their cut-off.
3. Confirm the SWIFT Gateway connection is up and no outbound messages are stuck.
4. Check the Custody Hub position file arrived and loaded.
5. Review unsettled items due today by settlement system and counterparty.

## Schedule

All times Eastern, business days.

| Time | Job or event |
|---|---|
| 02:00 | Custody position and cash file load |
| 03:30 | Overnight reconciliation |
| 07:00 | Settlement instruction release for same-day items |
| 12:00 | Intraday instruction release |
| 17:30 | Trade intake cut-off |
| 19:30 | Anchor posting file |
| 20:30 | Fails report to Capital Markets Middle Office |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Instruction not acknowledged | No acknowledgement after the expected window | Check SWIFT Gateway; resend once only |
| Intake lag | Trade events behind real time | Check Slipway consumer; escalate to the platform on-call |
| Reconciliation break volume | Breaks above the daily norm | Hold the break report and look for a missing file |
| Standing instruction change | Any change outside the approval workflow | Treat as a security incident and inform Cyber Security |
| Queue age | Work-queue items beyond service level | Alert the operations team lead |

## Common incidents

### Confirmation matching fails for a counterparty

**Symptom:** Confirmations from one counterparty do not match.

**Response:** Check for a static-data change on either side, then match manually under dual control. Raise a defect if the issue recurs.

### Settlement instruction rejected

**Symptom:** The clearing agent rejects an instruction.

**Response:** Read the reject reason, fix the standing instruction under dual control and resubmit before the cut-off. Items that miss the cut-off are placed on the fails report.

### Custody file late

**Symptom:** The 02:00 file has not arrived by 04:00.

**Response:** Contact the Custody Hub on-call; run reconciliation without it only with the Middle Office head's approval, marking positions as unreconciled.

## Escalation

1. **Service desk** logs the incident.
2. **Securities Operations on-call and Clearpoint support** work this runbook.
3. **Vendor support** through Application Engineering for product defects.
4. **Incident manager** for priority 1 and 2; as a tier 1 system, Clearpoint incidents start at priority 1 or 2 until ruled otherwise. The Head of Operations Centres and the Head of Capital Markets Middle Office are informed.

## Change windows

Weekend windows, outside month-end and quarter-end. Static-data and standing-instruction changes are business changes with dual control rather than technology changes. Technology changes follow the *Technology Change Management Standard*.
