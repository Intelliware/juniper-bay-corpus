---
title: "Overnight Batch Monitoring and Recovery"
id: sop-batch-monitoring
division: technology
classification: internal
doc_type: sop
owner: "Head of Operations Centres"
version: "5.1"
effective: 2026-05-11
review: 2027-05-11
summary: "How the operations centres watch the overnight batch across Tidewater and Anchor, handle failed or late jobs and report the morning readiness."
systems: [mainframe, tidewater, anchor]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [tidewater-runbook, anchor-runbook]
related: [tidewater-runbook, anchor-runbook, technology-operations-centres-procedure, sop-major-incident-management, sop-change-advisory-board]
---

# Overnight Batch Monitoring and Recovery

## Purpose

Every night the bank closes its day: interest accrues, fees are assessed, statements are made and the ledger is updated. This procedure explains how the operations centres watch that work from the end of online processing to the opening of branches, and how they recover when a job fails or runs late.

## Scope

The scheduled batch on Bedrock, the mainframe environment hosting Tidewater, and the downstream feeds to Anchor and the other consumers named in the *Tidewater Operations Runbook* and the *Anchor Operations Runbook*. Application-specific recovery steps stay in those runbooks.

## Roles

| Role | Responsibility |
|---|---|
| Batch controller (Operations Centres) | Watches the schedule; first responder |
| Mainframe operations on-call | Restarts jobs, manages resources |
| Application on-call (Application Engineering) | Diagnoses application and data issues |
| Scheduling analyst | Maintains the schedule and dependencies |
| Operations duty manager | Decides on holds, overrides and escalation |
| Incident manager | Takes over if the batch becomes a major incident |
| Finance operations contact | Tells the batch controller about downstream deadlines |

## Trigger and timing

The monitoring window runs from the online cut-off to the reopening of online regions. All times are Eastern. The key milestones are the day-end close, interest and fee jobs, statement generation, the ledger extract to Anchor and the regulatory extracts, each with a planned completion time in the scheduler.

## Before you start

The controller opens the handover note, confirms the schedule for the night (month-end, holiday or freeze flags), checks that the previous night's exceptions are closed, and confirms the on-call list in Deckhand.

## Procedure

1. **Pre-batch check.** One hour before the online cut-off the controller checks capacity, storage, queues and that the scheduler shows no held jobs.
2. **Start.** At cut-off the controller confirms online regions have drained, the day-end close starts and file counts from the channels match the control totals.
3. **Watch the critical path.** The controller tracks the critical path jobs on the scheduler console and compares actual start and end times to plan. A job running past its slot by the threshold in the runbook is investigated.
4. **Respond to a failure.** On an abend or held job the controller pages mainframe operations on-call and records the job, error code and time in Deckhand.
5. **Restart or rerun.** Mainframe operations follows the documented restart procedure for the job. Jobs that update balances are restarted only from their checkpoints; a rerun from the start needs the application on-call's approval.
6. **Never bypass controls.** Control total checks, reconciliations and dependencies are not overridden without the operations duty manager and the application on-call both agreeing, and the reason is recorded.
7. **Project the finish.** If the estimated finish of a critical job will miss a downstream deadline, the controller informs the duty manager, who tells the Finance operations contact and the owners of dependent systems.
8. **Escalate.** If the projected delay will affect branch opening, ATM balances or client statements, the duty manager asks the on-call incident manager to declare a major incident under *Major Incident Management*.
9. **Handle changes.** Emergency changes to the schedule are made by the scheduling analyst on the duty manager's instruction and recorded as changes in Deckhand, as described in *Change Approval and the Change Advisory Board*.
10. **Confirm completion.** At the end of the window the controller checks that all jobs completed, extracts were delivered to Anchor, and reconciliation reports show no unexplained differences.
11. **Issue the readiness report.** By the time set in the runbook the controller sends the morning readiness message to the service owners, Branch Network operations and the Finance operations contact.
12. **Hand over.** The controller writes the handover note with open items, reruns, overrides and anything unusual.

## Controls

- Job restarts and overrides are logged in the scheduler with the person's identity and a Deckhand reference.
- Overrides are reviewed by the Head of Operations Centres weekly.
- The schedule is changed only through change control; scheduling analysts cannot approve their own changes.
- Monthly review of late-batch incidents with Application Engineering.

## Exceptions and escalation

Any failure of a tier 1 critical-path job not resolved within the time set in the runbook goes to the duty manager. A suspected data corruption or duplicate posting stops the batch for that stream until the application on-call and the service owner agree how to proceed. Recovery objectives and failover decisions are in the confidential recovery plans, which the incident manager uses.

## Records

Scheduler logs, handover notes, Deckhand records and readiness reports are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Nights with all critical jobs on time; mean time to restart after an abend; overrides per month; readiness reports sent on time.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 5.0 | 2025-05-12 | Added projected-finish step | Head of Operations Centres |
| 5.1 | 2026-05-11 | Clarified rerun approval | Head of Operations Centres |
