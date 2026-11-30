---
title: "Fathom Operations Runbook"
id: "fathom-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-02-24
review: 2027-02-25
summary: "How to run Fathom: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["fathom", "sextant", "bollard", "riskrate", "lighthouse", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["fathom-recovery-plan"]
related: ["fathom-system-overview", "sextant-system-overview", "bollard-system-overview", "riskrate-system-overview", "incident-mgmt-standard"]
---

# Fathom Operations Runbook

## Purpose and scope

Fathom is the commercial loan origination and adjudication platform: credit applications, risk rating requests, approval workflow, covenant set-up and handoff to Bollard.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Fathom Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Fathom System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the workflow engine is running and queues are moving.
2. Check the RiskRate rating service returned results.
3. Review applications stuck in the approvals step.
4. Confirm the Bollard booking feed ran.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:00 | Reference data refresh |
| 12:00 | Approved deals to Bollard |
| 19:00 | Pipeline report to Ledgerline |
| 21:00 | Document archive |
| Weekly | Covenant calendar generation |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Rating service failure | Errors returned from RiskRate | Engage the RiskRate team |
| Workflow stalled | No task completed for 30 minutes | Check the workflow engine health |
| Booking feed late | Approved deals not sent by 13:00 | Rerun and inform Commercial Credit Operations |

## Common incidents

### Approval task stuck

**Symptom:** A task cannot move to the next approver

**Response:** Reassign from the workflow administration screen and log the reason.

### Document upload fails

**Symptom:** Users cannot attach documents

**Response:** Check storage and permissions; fail over only on the incident manager's instruction.

### Risk rating differs from model output

**Symptom:** Rating on screen is not what the model returned

**Response:** Rerun the rating and involve the Credit Risk model owners.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Fathom on-call.
2. **Fathom application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Wednesday evening and the Sunday window; month-end freeze. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Fathom System Overview* needs the owner of the connected system as an approver.
