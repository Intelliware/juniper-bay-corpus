---
title: "Bollard Operations Runbook"
id: "bollard-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "1.0"
effective: 2025-12-12
review: 2026-12-13
summary: "How to run Bollard: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["bollard", "fathom", "anchor", "current", "crestline"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["bollard-recovery-plan"]
related: ["bollard-system-overview", "fathom-system-overview", "anchor-system-overview", "current-system-overview", "incident-mgmt-standard"]
---

# Bollard Operations Runbook

## Purpose and scope

Bollard services commercial and syndicated loans after approval: drawdowns, interest and fee billing, agency functions and covenant monitoring.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Bollard Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Bollard System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the day's drawdown instructions were processed.
2. Check interest and fee billing ran on schedule.
3. Review covenant tests due this week.
4. Confirm the Current payment instructions were released.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 07:00 | Rate reset processing |
| 15:00 | Payment instruction cut-off to Current |
| 19:00 | Interest and fee billing |
| 22:00 | Accounting postings to Anchor |
| Monthly | Covenant test calendar |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Billing job failure | Job ends in error | Restart per the job card |
| Payment release failure | Instructions not released to Current | Engage Current operations |
| Covenant test overdue | Any overdue test | Notify Commercial Credit Operations |

## Common incidents

### Drawdown not funded

**Symptom:** Client expects funds

**Response:** Check the Current instruction status and Anchor posting.

### Interest amount differs

**Symptom:** Billing differs from expected

**Response:** Hold the run for the facility, validate rate resets and rerun.

### Agency notice not sent

**Symptom:** Lender notice missing

**Response:** Send manually through the agency desk.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Bollard on-call.
2. **Bollard application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Thursday evening and the Sunday window; no changes at quarter-end. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Bollard System Overview* needs the owner of the connected system as an approver.
