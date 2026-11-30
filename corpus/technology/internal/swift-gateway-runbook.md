---
title: "SWIFT Gateway Operations Runbook"
id: swift-gateway-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Infrastructure and Cloud"
version: "3.1"
effective: 2026-05-16
review: 2027-05-16
summary: "How to run SWIFT Gateway: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [swift-gateway, current, tradewind, clearpoint]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [swift-gateway-recovery-plan]
related: [swift-gateway-system-overview, swift-gateway-recovery-plan, current-system-overview, tradewind-system-overview, clearpoint-system-overview]
---

# SWIFT Gateway Operations Runbook

## Purpose and scope

SWIFT Gateway connects the bank to the SWIFT network. This runbook covers the secure zone, message queues, acknowledgements and the key and certificate routines.

This runbook is for the service desk, the operations on-call and the Infrastructure and Cloud support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *SWIFT Gateway Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *SWIFT Gateway System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the connection to the network is up on both interface appliances.
2. Check that all outgoing messages from the prior day have a delivery acknowledgement.
3. Review the unmatched-message report for statements without a matching confirmation.
4. Confirm that the operator access review and appliance patch status are current.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:00 | Statement and confirmation intake from correspondent banks |
| 06:00 | Message queue health and acknowledgement sweep |
| 14:00 | International wire same-day cut-off check |
| 16:30 | Trade finance message batch to Trade Finance operations |
| 20:00 | Nostro statement reconciliation feed |
| Monthly | Operator and key custodian access recertification |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Network connection lost | Connection to the network down for 2 minutes on both appliances | Page Infrastructure and Cloud on-call; inform Wires and High-Value Payments |
| Negative acknowledgement | Any outgoing message negatively acknowledged | Inspect the reason, repair and resend under the wire repair procedure |
| Unacknowledged message | No acknowledgement 15 minutes after send | Check the appliance and the network; confirm the message state before resending |
| Certificate expiry | A network or signing certificate within 30 days of expiry | Raise a planned change with the key custodians |

## Common incidents

### Messages stuck in the outbound queue

**Symptom:** Wires back up with no acknowledgements

**Response:** Check appliance health and session state. Restart the message service only after confirming no message is mid-send; confirm queued items with the network before release.

### Signing key not available

**Symptom:** Outgoing messages rejected for signing failure

**Response:** Engage the key custodians for dual control access to the module. Do not install a substitute key.

### Incorrect routing of a trade message

**Symptom:** A confirmation is sent to the wrong correspondent

**Response:** Recall via the network's cancellation process with Trade Finance operations and raise a priority 2 incident.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the SWIFT Gateway on-call.
2. **SWIFT Gateway application support.** First technical response. Works the runbook steps and engages the secure zone team where appliances are involved.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Infrastructure and Cloud as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

First Sunday of the month between 01:00 and 05:00 Eastern, aligned to the network's release schedule, with emergency changes only on the CISO delegate's approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *SWIFT Gateway System Overview* needs the owner of the connected system as an approver.
