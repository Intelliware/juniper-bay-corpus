---
title: "Salvage Operations Runbook"
id: "salvage-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "1.1"
effective: 2026-05-27
review: 2027-05-28
summary: "How to run Salvage: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["salvage", "keelson", "cardinal", "mooring-servicing", "lighthouse", "chorus"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["salvage-recovery-plan"]
related: ["salvage-system-overview", "keelson-system-overview", "cardinal-system-overview", "mooring-servicing-system-overview", "incident-mgmt-standard"]
---

# Salvage Operations Runbook

## Purpose and scope

Salvage runs collections and recoveries for retail lending: delinquency queues, contact strategies, hardship arrangements and placement with collection agencies.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Salvage Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Salvage System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm delinquency feeds from Keelson, Cardinal and Mooring Servicing arrived and loaded.
2. Check the dialler campaign file to Chorus was produced before the morning cut-off.
3. Review failed hardship arrangement updates.
4. Confirm agency remittance files were reconciled.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 00:30 | Delinquency feed loads |
| 01:30 | Queue and strategy assignment |
| 05:30 | Dialler file to Chorus |
| 18:00 | Promise-to-pay review |
| Weekly | Agency placement and recall files |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Feed not loaded | Any feed missing by 02:30 | Request resend and notify Collections Operations |
| Dialler file late | Not delivered by 06:00 | Run manually and inform contact-centre managers |
| Application errors | Error rate above normal | Page the Application Engineering on-call |

## Common incidents

### Accounts missing from queues

**Symptom:** Collectors report fewer accounts than expected

**Response:** Check feed row counts against the source systems; reload missing feeds.

### Hardship arrangement not saved

**Symptom:** Update fails

**Response:** Capture the arrangement on the paper fallback form and re-enter after the fix; see the Financial Hardship Programme procedures.

### Agency file rejected

**Symptom:** Agency cannot read placement file

**Response:** Regenerate with the agency's format version and confirm by phone.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Salvage on-call.
2. **Salvage application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Thursday evening and the Sunday window. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Salvage System Overview* needs the owner of the connected system as an approver.
