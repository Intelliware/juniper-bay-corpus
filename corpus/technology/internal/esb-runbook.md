---
title: "Slipway Operations Runbook"
id: esb-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Enterprise Architecture"
version: "1.2"
effective: 2026-08-30
review: 2027-08-30
summary: "How to run Slipway: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [esb, tidewater, current, api-gateway, tributary]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [esb-recovery-plan]
related: [esb-system-overview, esb-recovery-plan, tidewater-system-overview, current-system-overview, api-gateway-system-overview]
---

# Slipway Operations Runbook

## Purpose and scope

Slipway carries messages and events between the bank's core systems. This runbook covers the queues, event topics, consumer groups, dead-letter handling and the interface catalogue.

This runbook is for the service desk, the operations on-call and the Enterprise Architecture support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Slipway Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Slipway System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm queue depths and consumer lag are within thresholds for all critical interfaces.
2. Check the dead-letter queues; any message older than 24 hours is investigated.
3. Review topic storage and the retention job.
4. Confirm the replication between the two data centres shows no growing lag.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Message routing and event streaming |
| 01:00 | Topic compaction and retention sweep |
| 02:00 | Dead-letter report to application owners |
| 03:00 | Backup of the interface catalogue and routing configuration |
| Weekly | Capacity report |
| Monthly | Consumer group review with Enterprise Architecture |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Consumer lag | Consumer group lag above its threshold for 10 minutes | Check the consumer application; restart the group only after checking for poison messages |
| Queue depth | Critical queue above high-water mark | Check downstream availability first, then add consumers |
| Dead-letter growth | Dead-letter count rising for 15 minutes | Identify the failing route and notify the owning team |
| Broker node down | A broker node unavailable | The cluster rebalances; page Application Engineering if replication under-replicated partitions persist |

## Common incidents

### Balance events delayed to digital channels

**Symptom:** Gull and online banking show stale balances

**Response:** Check consumer lag on the balance-change topic. If a poison message blocks the consumer, move it to the dead-letter queue and restart.

### Poison message blocks a queue

**Symptom:** One message is retried and blocks the route

**Response:** Move it to the dead-letter queue with the owning team's approval; preserve the payload for investigation.

### Topic storage full

**Symptom:** Publishers receive errors

**Response:** Remove expired segments under the retention procedure and raise a capacity change; do not delete unconsumed data.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Slipway on-call.
2. **Slipway application support.** First technical response. Works the runbook steps and engages the consumer's owning team where the fault lies in the consumer.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Enterprise Architecture as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern. A route change that alters a core interface needs the owners of both systems as approvers. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Slipway System Overview* needs the owner of the connected system as an approver.
