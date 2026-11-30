---
title: "Skyward Operations Runbook"
id: cloud-platform-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Infrastructure and Cloud"
version: "4.1"
effective: 2026-07-12
review: 2027-07-12
summary: "How to run Skyward: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [cloud-platform, gull, tributary, estuary, api-gateway]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [cloud-platform-recovery-plan]
related: [cloud-platform-system-overview, cloud-platform-recovery-plan, gull-system-overview, tributary-system-overview, estuary-system-overview]
---

# Skyward Operations Runbook

## Purpose and scope

Skyward is the public-cloud landing zone. This runbook covers account and network health, guardrail compliance, cluster operations, cost monitoring and the provider's service health.

This runbook is for the service desk, the operations on-call and the Infrastructure and Cloud support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Skyward Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Skyward System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Check the provider's service health for both regions and any planned maintenance affecting the bank.
2. Confirm that the hub network connections to the data centres are up and balanced.
3. Review the guardrail compliance report; any new violation opens a ticket for the account owner.
4. Review the cluster health dashboards and node pool capacity.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Network, cluster and platform monitoring |
| 01:00 | Guardrail policy evaluation across all accounts |
| 02:00 | Backup of platform configuration and keys metadata |
| 03:00 | Cluster node rotation (rolling) |
| Weekly | Cost and capacity report to the Head of Infrastructure and Cloud |
| Monthly | Account access recertification with Helm |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Region degraded | Provider reports degraded service in a region | Check workloads, prepare for traffic shift and inform the incident manager |
| Guardrail violation | A policy violation in production | Open a ticket for the account owner; auto-remediate where defined |
| Cluster capacity | Node pool above 80 percent for 15 minutes | Scale the pool and review the workload request |
| Hub connectivity lost | Connection to a data centre drops | Fail over to the second link; page the network on-call |

## Common incidents

### Provider degradation in one region

**Symptom:** Latency or errors for workloads in one region

**Response:** Shift traffic for workloads designed for it, confirm capacity in the other region and tell the application owners. Do not move stateful workloads without the owner's approval.

### A policy blocks a release

**Symptom:** A pipeline fails on a guardrail

**Response:** Do not create an exception on the day. Work with the account owner and Cyber Security to fix the configuration, or apply the exception process.

### Cluster node pool exhausted

**Symptom:** Pods pending

**Response:** Scale the pool, identify the workload that grew and request a capacity review.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Skyward on-call.
2. **Skyward application support.** First technical response. Works the runbook steps and opens a case with the cloud provider where the fault is theirs.
3. **Third line.** The in-house development team with the Head of Infrastructure and Cloud as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Landing-zone changes are released by pipeline on Tuesday and Wednesday between 22:00 and 02:00 Eastern. Guardrail changes need the Head of Cyber Security's approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Skyward System Overview* needs the owner of the connected system as an approver.
