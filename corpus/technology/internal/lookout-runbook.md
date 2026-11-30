---
title: "Lookout Operations Runbook"
id: lookout-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Cyber Security"
version: "2.2"
effective: 2026-04-05
review: 2027-04-05
summary: "How to run Lookout: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [lookout, helm-iam, service-desk]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [lookout-recovery-plan]
related: [lookout-system-overview, lookout-recovery-plan, helm-iam-system-overview, service-desk-system-overview]
---

# Lookout Operations Runbook

## Purpose and scope

Lookout collects and analyses security events for the Security Operations Centre. This runbook covers log ingestion, detection rule health, storage capacity and orchestration playbooks.

This runbook is for the service desk, the operations on-call and the Cyber Security support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Lookout Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Lookout System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm that all critical log sources are reporting and the log-source heartbeat shows no gap longer than 15 minutes.
2. Check the ingestion volume against the daily licence and capacity limits.
3. Review rule health: no detection rule failing or disabled without approval.
4. Confirm the orchestration playbooks ran without failures.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Log ingestion and correlation |
| 01:00 | Threat intelligence indicator refresh |
| 02:30 | Index rollover and hot-to-warm tier movement |
| 04:00 | Detection rule health sweep |
| Weekly | Detection coverage review against the threat framework |
| Monthly | Retention and capacity review |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Log source silent | Critical source with no events for 15 minutes | Check the collector, then the source system; raise to the system owner |
| Ingestion lag | Event indexing delay above 5 minutes | Check ingestion nodes and storage I/O; scale out |
| Storage nearing capacity | Hot storage above 85 percent | Raise a capacity change and enable the retention reduction plan only with approval |
| Playbook failure | An automated containment action fails | The analyst on shift runs the manual action and logs the failure |

## Common incidents

### Ingestion backlog after a log spike

**Symptom:** Alerts are delayed behind the backlog

**Response:** Throttle low-value sources by approved list, scale out the ingestion tier and brief the Security Operations Centre shift lead on the delay.

### Detection rule floods analysts

**Symptom:** Alert volume jumps from one rule

**Response:** Move the rule to monitor mode under the emergency tuning procedure and record the change.

### Collector offline in a data centre

**Symptom:** Events from a whole site missing

**Response:** Check network links, restart the collector and replay from the source buffer if available.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Lookout on-call.
2. **Lookout application support.** First technical response. Works the runbook steps and informs the Security Operations Centre shift lead of any gap in visibility.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Cyber Security as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern. Detection rule changes follow the Security Operations Centre's own tuning procedure and don't need a platform change window. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Lookout System Overview* needs the owner of the connected system as an approver.
