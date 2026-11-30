---
title: "Drydock Operations Runbook"
id: private-cloud-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Infrastructure and Cloud"
version: "2.2"
effective: 2026-10-08
review: 2027-10-08
summary: "How to run Drydock: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [private-cloud, esb, current, fathom]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [private-cloud-recovery-plan]
related: [private-cloud-system-overview, private-cloud-recovery-plan, esb-system-overview, current-system-overview, fathom-system-overview]
---

# Drydock Operations Runbook

## Purpose and scope

Drydock provides virtualization, containers and storage in the two primary data centres. This runbook covers cluster and storage health, capacity, backups and the replication between the sites.

This runbook is for the service desk, the operations on-call and the Infrastructure and Cloud support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Drydock Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Drydock System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Review cluster health and host alarms in both data centres; any host down for more than an hour has an open ticket.
2. Check storage replication between the sites shows no growing lag.
3. Confirm the overnight backup jobs completed and the immutable copy was written.
4. Check capacity: cluster CPU and memory headroom and storage utilization against the thresholds.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Cluster scheduling and storage replication |
| 19:00 | Application-consistent snapshots for tier 1 volumes |
| 21:00 | Backup jobs start; immutable copy at 04:00 |
| 02:00 | Patch compliance scan |
| Sunday 01:00 | Rolling host patching window |
| Monthly | Capacity forecast and rebalancing |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Host failure | A hypervisor host fails | Workloads restart on other hosts; check for affinity rule violations and raise a hardware ticket |
| Replication lag | Synchronous replication loses sync or asynchronous lag grows for 3 samples | Page storage on-call; check inter-site links |
| Cluster capacity | A cluster above 85 percent memory | Rebalance or add hosts; pause new provisioning |
| Backup failure | A tier 1 backup job fails twice | Re-run, investigate and notify the owner of the affected system |

## Common incidents

### Storage array controller fault

**Symptom:** Latency high on a volume group

**Response:** Fail over to the surviving controller, open a vendor ticket and avoid heavy jobs until redundancy is restored.

### Replication link degraded

**Symptom:** Lag grows between the sites

**Response:** Check Tideline Network inter-site links with the network on-call; throttle low-priority replication while the link is repaired.

### Noisy neighbour in a cluster

**Symptom:** One workload starves others

**Response:** Move or limit the workload through the resource policy and contact its owner.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Drydock on-call.
2. **Drydock application support.** First technical response. Works the runbook steps and engages hardware vendors where a fault is physical.
3. **Third line.** The in-house development team with the Head of Infrastructure and Cloud as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, one data centre at a time so that tier 1 systems always have a healthy site. Storage firmware changes also need a rollback plan reviewed at the Change Advisory Board. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Drydock System Overview* needs the owner of the connected system as an approver.
