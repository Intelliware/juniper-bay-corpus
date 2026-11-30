---
title: "Watchkeeper Operations Runbook"
id: controlroom-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.2"
effective: 2026-05-18
review: 2027-05-18
summary: "How to run Watchkeeper: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [controlroom, deal-pipeline, equities-oms, crestline, ballast]
policies: [incident-mgmt-standard, change-mgmt-standard, information-barriers]
refers_to: [controlroom-recovery-plan]
related: [controlroom-system-overview, equities-oms-runbook, crestline-runbook, comms-surveillance-system-overview, incident-mgmt-standard]
---

# Watchkeeper Operations Runbook

## Purpose and scope

This runbook is for the Control Room technology on-call, the service desk and Application Engineering support. It describes the daily routine, the alerts and common fixes for Watchkeeper. It does not hold recovery objectives or test results; those are in the confidential *Watchkeeper Disaster Recovery and Resilience Plan*. For context see the *Watchkeeper System Overview*. Support staff must not read or copy list contents; they work with counts, timestamps and error codes.

## Daily checks

Log in Deckhand before 07:00 Eastern.

1. Confirm the restricted-list file published at the last scheduled time and that both Spinnaker and Crestline pulled it.
2. Check the pre-clearance queue for requests older than the service level.
3. Confirm the overnight data loads (orders, executions, account trades) completed with row counts within tolerance.
4. Confirm the surveillance scenarios ran and the alert queue is populated.
5. Check the Bowline interface for unprocessed mandate messages.

## Schedule

All times Eastern, business days.

| Time | Job or event |
|---|---|
| Every 5 minutes | Restricted-list publication to trading platforms |
| 19:00 | Order and execution load from Spinnaker and Crestline |
| 20:00 | Brokerage account trade load from Ballast |
| 22:00 | Surveillance scenario run |
| 05:30 | Alert case creation and assignment |
| Monthly | Access recertification of Control Room users |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| List publication failed | No successful publish for three cycles | Page the on-call; tell the Control Room to use the manual process |
| Trading platform pulled stale list | Consumer copy older than its limit | Contact the consumer's on-call |
| Load row count variance | A load is outside tolerance | Hold the scenario run; contact the source system |
| Scenario run failed | Scenario errors or exceeds its time limit | Rerun the failed scenario only |
| Unauthorized list access | Access by a user not in the Control Room group | Treat as a security incident |

## Common incidents

### Restricted list not updating

**Symptom:** The Control Room has added a name but a trading platform still allows orders.

**Response:** Confirm the publication job; force a publish; confirm with Spinnaker and Crestline. The Control Room is told immediately because the gap may need reporting.

### Pre-clearance request stuck

**Symptom:** A request stays in processing.

**Response:** Check the interface to Ballast for account data. If it is missing, the Control Room decides manually; technology fixes the feed.

### Surveillance alert volume spike

**Symptom:** Alerts jump after a release.

**Response:** Check for a duplicated data load before assuming market behaviour; the surveillance head decides whether to suppress duplicates.

## Escalation

1. **Service desk** logs and pages the Watchkeeper on-call.
2. **Application support** works this runbook; the vendor is engaged for defects.
3. **Incident manager** for priority 1 and 2 incidents. The Head of the Control Room is informed immediately of any incident that could let a restricted name be traded.

## Change windows

Sunday windows through the Change Advisory Board. Scenario and threshold changes are Compliance changes, with testing and sign-off by the Head of Capital Markets Surveillance.
