---
title: "Pilot Operations Runbook"
id: "pilot-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "2.4"
effective: 2026-06-19
review: 2027-06-20
summary: "How to run Pilot: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["pilot", "bayline", "keelson", "cardinal", "bureau-gateway", "lighthouse"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["pilot-recovery-plan"]
related: ["pilot-system-overview", "bayline-system-overview", "keelson-system-overview", "cardinal-system-overview", "incident-mgmt-standard"]
---

# Pilot Operations Runbook

## Purpose and scope

Pilot is the retail credit decision engine. It applies scorecards, policy rules and limit assignment for credit card, personal loan, line of credit and overdraft applications and for limit reviews.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Pilot Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Pilot System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm decision response time and error rate for the last 24 hours from the monitoring dashboard.
2. Check that the production rules version matches the approved release in the change record.
3. Review the bureau-call failure rate in Bureau Gateway.
4. Confirm the model scoring features from Estuary refreshed overnight.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:00 | Rules repository backup and replication check |
| 02:00 | Portfolio limit review run for Cardinal |
| 03:30 | Decision log export to Tributary |
| 05:00 | Scorecard monitoring statistics |
| Monthly | Rules and scorecard release |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Decision latency | 95th percentile above service level for 10 minutes | Check Bureau Gateway, then Estuary scoring |
| Bureau failure rate | Above normal for 10 minutes | Engage Bureau Gateway support; Pilot applies its documented bureau-unavailable rule |
| Rules version drift | Production version differs from the change record | Treat as a priority 2 incident |

## Common incidents

### Decisions timing out

**Symptom:** Channels report 'decision unavailable'

**Response:** Check pod health, then the bureau dependency. Failover if both data-centre instances degrade.

### Unexpected declines spike

**Symptom:** Decline rate moves sharply with no change

**Response:** Check for a rules release, then bureau data. Report to Retail Credit Risk; do not edit rules in production.

### Limit review run late

**Symptom:** Cardinal limit changes delayed

**Response:** Rerun the review for remaining accounts and inform Cardinal operations.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Pilot on-call.
2. **Pilot application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Tuesday and Thursday evening release windows for rules and the Sunday window for platform changes. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Pilot System Overview* needs the owner of the connected system as an approver.
