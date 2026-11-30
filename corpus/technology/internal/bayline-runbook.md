---
title: "Bayline Operations Runbook"
id: "bayline-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "4.3"
effective: 2025-11-16
review: 2026-11-17
summary: "How to run Bayline: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["bayline", "pilot", "lighthouse", "sextant", "anchor", "keelson"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["bayline-recovery-plan"]
related: ["bayline-system-overview", "pilot-system-overview", "lighthouse-system-overview", "sextant-system-overview", "incident-mgmt-standard"]
---

# Bayline Operations Runbook

## Purpose and scope

Bayline takes a mortgage or home equity line application from the first broker or branch contact to funding: application capture, underwriting workflow, appraisal ordering, commitment letters and the funding instruction.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Bayline Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Bayline System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the application intake queue is moving and no applications are stuck in the Pilot decision step.
2. Check the appraisal ordering integration shows connected.
3. Review the funding queue for items awaiting instruction before the daily cut-off.
4. Check that document generation for commitment letters succeeded for the previous day.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:00 | Rate sheet refresh from Treasury pricing |
| 12:00 | Funding instruction cut-off to Mooring Servicing |
| 17:30 | Daily funded loan export to Mooring Servicing and Anchor |
| 19:00 | Pipeline snapshot to Ledgerline reporting |
| 23:00 | Document and index maintenance |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Decision timeout | Pilot responses over the timeout for more than 5 applications | Check Pilot status; place Bayline in manual underwriting mode if Pilot is down |
| Funding file not sent | No funded export by 18:00 | Re-run export; inform Mortgage Operations |
| Appraisal connector down | Connector status red | Page Application Engineering on-call; brokers can order manually |

## Common incidents

### Applications stuck at decisioning

**Symptom:** Applications show 'awaiting decision' beyond the service level

**Response:** Check Pilot and Bureau Gateway health. Resubmit the affected applications from the work queue after Pilot recovers.

### Commitment letters missing

**Symptom:** Letters not produced for approved deals

**Response:** Rerun the document generation job; if templates changed in the last release, roll back the template set through change management.

### Rate sheet stale

**Symptom:** Quoted rates differ from the published sheet

**Response:** Reload the rate sheet and notify mortgage specialists; any commitments issued with a stale rate go to Mortgage Operations for review.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Bayline on-call.
2. **Bayline application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Wednesday evening release window and the Sunday window; no changes during the spring and fall peak freeze set by Mortgage Operations. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Bayline System Overview* needs the owner of the connected system as an approver.
