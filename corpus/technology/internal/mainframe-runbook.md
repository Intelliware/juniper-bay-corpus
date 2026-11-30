---
title: "Bedrock Operations Runbook"
id: mainframe-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Infrastructure and Cloud"
version: "4.2"
effective: 2026-04-11
review: 2027-04-11
summary: "How to run Bedrock: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [mainframe, tidewater, keelson, mooring-servicing]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [mainframe-recovery-plan]
related: [mainframe-system-overview, mainframe-recovery-plan, tidewater-system-overview, keelson-system-overview, mooring-servicing-system-overview]
---

# Bedrock Operations Runbook

## Purpose and scope

Bedrock is the mainframe environment hosting Tidewater, Keelson and Mooring Servicing. This runbook covers the partitions, the batch scheduler, storage replication, capacity and the operations console.

This runbook is for the service desk, the operations on-call and the Infrastructure and Cloud support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Bedrock Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Bedrock System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Review the console log for the night shift's abends and held jobs, and confirm the batch chain completed.
2. Check storage replication shows no lag growth between the two sites.
3. Review processor and memory utilization against the capacity plan.
4. Confirm the partition health and that the standby partition at the second site is at the production release.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 22:00 | Online cut-off and start of the batch chain |
| 23:00 | Day-end processing for Tidewater, Keelson and Mooring Servicing |
| 01:00 | Ledger extracts to Anchor |
| 03:00 | Backup and dump jobs |
| 04:30 | Online regions reopened |
| Sunday 01:00 | Maintenance window for system software |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Batch abend | Job abend or held beyond its slot | Page mainframe operations; restart under the job card |
| Replication lag | Lag growing for three samples | Page storage on-call and check inter-site links |
| Processor saturation | CPU above 90 percent for 15 minutes in production | Check runaway jobs and reduce non-critical workload |
| Console message | A critical system message on the console | Operations follow the message action table and escalate |

## Common incidents

### Batch chain overrun

**Symptom:** The chain is still running at 04:00

**Response:** Identify the blocking job and restart per the job card. Tell Finance Operations if the ledger extract is late and the application teams about the delay.

### Transaction region unresponsive

**Symptom:** Branch and digital channels slow or timing out

**Response:** Check the region's queue and storage latency, restart the region under the operations procedure and inform the application owner.

### Replication lag growing

**Symptom:** Lag climbs after a large dump job

**Response:** Throttle the dump job, check inter-site links with the network on-call and watch until lag falls.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Bedrock on-call.
2. **Bedrock application support.** First technical response. Works the runbook steps and engages the hardware and software vendors for platform faults.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Infrastructure and Cloud as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern; system software updates are scheduled quarterly, one site at a time, with a back-out plan approved by the Change Advisory Board. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Bedrock System Overview* needs the owner of the connected system as an approver.
