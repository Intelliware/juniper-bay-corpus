---
title: "Tideline Network Operations Runbook"
id: network-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Infrastructure and Cloud"
version: "3.1"
effective: 2026-09-19
review: 2027-09-19
summary: "How to run Tideline Network: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [network, atm-fleet, teller-one]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [network-recovery-plan]
related: [network-system-overview, network-recovery-plan, atm-fleet-system-overview, teller-one-system-overview]
---

# Tideline Network Operations Runbook

## Purpose and scope

The Tideline Network is the enterprise network. This runbook covers link and device health, branch circuits, the internet edge, DDoS protection and carrier management.

This runbook is for the service desk, the operations on-call and the Infrastructure and Cloud support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Tideline Network Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Tideline Network System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Review the status of the inter-data-centre links on both physical routes.
2. Check the branch circuit report for sites running on their backup circuit for more than 24 hours.
3. Review internet edge utilization and DDoS scrubbing status.
4. Confirm that the configuration backup completed for all devices.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Network monitoring and flow collection |
| 01:30 | Device configuration backup |
| 02:30 | Firewall rule review report to Cyber Security |
| Sunday 01:00 | Maintenance window for device software |
| Monthly | Carrier performance and circuit review |
| Quarterly | Failover test of the internet edge |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Inter-site link down | Either diverse route down | Check the carrier, confirm traffic is on the other route and open a carrier ticket |
| Branch on backup circuit | Branch on backup for 4 hours | Open a carrier ticket and notify the branch |
| DDoS attack detected | Inbound traffic above the attack threshold | Divert to the scrubbing service and inform the Security Operations Centre |
| Device unreachable | A core device is unreachable for 5 minutes | Check the redundant pair and the management network |

## Common incidents

### Carrier fibre cut

**Symptom:** A diverse route fails and latency changes

**Response:** Confirm traffic on the other route, check for any link nearing saturation and open a carrier ticket with an expected repair time.

### Branch outage

**Symptom:** A branch loses connectivity

**Response:** Check both circuits with the carrier, provide the branch with the offline procedure and escalate if the ATM is also affected.

### Volumetric DDoS

**Symptom:** Internet-facing services slow

**Response:** Divert traffic to scrubbing, inform Digital Banking and the Security Operations Centre and monitor for a change in the attack.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Tideline Network on-call.
2. **Tideline Network application support.** First technical response. Works the runbook steps and opens carrier tickets in parallel.
3. **Third line.** The in-house development team with the Head of Infrastructure and Cloud as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, one of each redundant pair at a time. Changes to the inter-data-centre links also need Infrastructure and Cloud leadership's approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Tideline Network System Overview* needs the owner of the connected system as an approver.
