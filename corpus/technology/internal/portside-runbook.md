---
title: "Portside Operations Runbook"
id: "portside-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-07-15
review: 2027-07-16
summary: "How to run Portside: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["portside", "current", "tidewater", "mooring-idp", "beacon"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["portside-recovery-plan"]
related: ["portside-system-overview", "current-system-overview", "tidewater-system-overview", "mooring-idp-system-overview", "incident-mgmt-standard"]
---

# Portside Operations Runbook

## Purpose and scope

Portside is the business online banking and cash management portal: payments, payroll files, positive pay, account reporting and user administration for business clients.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Portside Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Portside System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm client logins are succeeding through Mooring.
2. Check payment file intake and submission to Current.
3. Review positive pay file processing.
4. Confirm balance reporting is updating from Tidewater.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:00 | Prior-day reporting files |
| 08:00 | Payroll file cut-off review |
| 16:30 | Same-day payment cut-off |
| 20:00 | Positive pay exception processing |
| 23:00 | Report and file archive |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Login failures | Failure rate above normal for 10 minutes | Engage Mooring operations |
| Payment submission failure | Submissions to Current failing | Check Current health first |
| Beacon timeout | Scoring timeouts on payments | Engage the Beacon team |

## Common incidents

### Clients cannot log in

**Symptom:** Login errors reported by clients

**Response:** Check Mooring, then Portside; tell business banking support.

### Payroll file rejected

**Symptom:** Format or validation error

**Response:** Validate the file against the specification and assist the client.

### Report not produced

**Symptom:** Prior-day report missing

**Response:** Rerun the report and confirm the Tidewater feed.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Portside on-call.
2. **Portside application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Saturday evening for client-impacting releases; avoid month-end. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Portside System Overview* needs the owner of the connected system as an approver.
