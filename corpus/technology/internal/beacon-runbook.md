---
title: "Beacon Operations Runbook"
id: beacon-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "4.1"
effective: 2026-05-07
review: 2027-05-07
summary: "How to run Beacon: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [beacon, current, switchyard, cardinal, portside, gull, verity]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [beacon-recovery-plan]
related: [beacon-system-overview, beacon-recovery-plan, current-system-overview, switchyard-system-overview, cardinal-system-overview]
---

# Beacon Operations Runbook

## Purpose and scope

Beacon scores payments and cards in real time and feeds the Fraud Operations case queues. This runbook covers the scoring tier, rule deployments, model refreshes, case queues and the degraded scoring mode.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Beacon Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Beacon System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the scoring tier's response time and error rate are inside normal range across all channels.
2. Check the alert backlog by queue; any queue older than its service level opens an incident with Fraud Operations.
3. Confirm the overnight model score drift report shows no model beyond its tolerance.
4. Verify that device and behavioural signals from Portside and Gull are arriving.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Real-time scoring |
| 00:30 | Nightly customer and device profile refresh |
| 02:00 | Feature load from Estuary |
| 03:30 | Alert aging and case rollover |
| Weekly (Wed) | Rule deployment window after Fraud Rules Committee approval |
| Monthly | Model performance review with Model Risk Management |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Scoring latency | Median above 60 milliseconds for 3 minutes | Check feature store response from Estuary and scale out the scoring tier |
| Scoring errors | More than 1 percent of calls fail for 3 minutes | Page Application Engineering; Payments Operations decides on degraded mode per the incident manager |
| Model drift | Score distribution drift beyond tolerance | Notify Model Risk Management and the Head of Fraud Operations |
| Alert backlog | Queue age beyond its service level | Fraud Operations adds analysts; if systemic, check the alert generator |

## Common incidents

### Scoring timeouts at peak

**Symptom:** Card or payment timeouts; Switchyard in stand-in

**Response:** Check capacity and the feature store. If the tier can't recover quickly, invoke the approved degraded scoring mode: a reduced rule set only, with lower limits, agreed by the Head of Fraud Operations.

### False positives after a rule release

**Symptom:** Spike in held payments from genuine clients

**Response:** Compare with the last deployment and roll back through the emergency path; Fraud Operations releases held payments in priority order.

### Model refresh fails to load

**Symptom:** Old model still serving after the scheduled refresh

**Response:** Keep the previous model, confirm the artifact in the Estuary registry and re-run the load outside the peak window.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Beacon on-call.
2. **Beacon application support.** First technical response. Works the runbook steps and engages Estuary support where model serving is affected.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Wednesday between 01:00 and 04:00 Eastern for rule releases; platform changes on Sunday 01:00 to 05:00. Every rule or threshold change needs the Fraud Rules Committee's approval recorded in Deckhand. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Beacon System Overview* needs the owner of the connected system as an approver.
