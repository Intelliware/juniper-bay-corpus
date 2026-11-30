---
title: "Chorus Operations Runbook"
id: "chorus-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-01-03
review: 2027-01-04
summary: "How to run Chorus: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["chorus", "lighthouse", "salvage", "mooring-idp", "verity"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["chorus-recovery-plan"]
related: ["chorus-system-overview", "lighthouse-system-overview", "salvage-system-overview", "mooring-idp-system-overview", "incident-mgmt-standard"]
---

# Chorus Operations Runbook

## Purpose and scope

Chorus is the contact-centre platform: telephony, IVR, call routing, call recording and the agent desktop for the Retail, Wealth and Collections contact centres.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Chorus Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Chorus System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm agent logins and queue states at the start of each shift.
2. Check IVR self-service containment and authentication success are within normal range.
3. Review call-recording completeness for the previous day.
4. Confirm the Salvage dialler file loaded.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 05:30 | Dialler campaign load from Salvage |
| 06:00 | Routing plan activation for the business day |
| 22:00 | Recording archive to Archive Bay |
| 23:00 | Interaction data to Tributary |
| Monthly | IVR and routing change release |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Queue wait spike | Wait time above service level for 10 minutes | Check staffing and routing, then provider health |
| Authentication failure | Mooring caller authentication failures above normal | Engage Cyber Security Identity operations |
| Recording failure | Any gap in recording | Notify Compliance and the provider |

## Common incidents

### Calls not routing

**Symptom:** Callers hear a failure message

**Response:** Activate the emergency routing plan with the Contact Centre duty manager and open a priority 1 incident.

### IVR authentication loop

**Symptom:** Clients cannot pass authentication

**Response:** Check Mooring, then roll back the last IVR release.

### Agent desktop slow

**Symptom:** Agents report delay

**Response:** Check the Lighthouse integration and the provider's performance notices.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Chorus on-call.
2. **Chorus application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The provider's support desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Routing and IVR releases on Tuesday evenings; no changes in the first week of tax season or the last week of December. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Chorus System Overview* needs the owner of the connected system as an approver.
