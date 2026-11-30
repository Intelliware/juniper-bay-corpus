---
title: "Lynx Gateway Operations Runbook"
id: lynx-gateway-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-03-27
review: 2027-03-27
summary: "How to run Lynx Gateway: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [lynx-gateway, current, anchor]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [lynx-gateway-recovery-plan]
related: [lynx-gateway-system-overview, lynx-gateway-recovery-plan, current-system-overview, anchor-system-overview]
---

# Lynx Gateway Operations Runbook

## Purpose and scope

Lynx Gateway connects the bank to Payments Canada's Lynx system. This runbook covers the participant session, signing and validation, the cut-off calendar and the daily settlement routine.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Lynx Gateway Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Lynx Gateway System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the Lynx session is established with both gateway nodes in the expected active and standby state.
2. Check that the overnight certificate and calendar updates from Payments Canada applied cleanly.
3. Verify the participant's opening position message was received and matches Treasury Operations' expectation.
4. Confirm the hardware security module health and that remaining key lifetimes are above the renewal warning threshold.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:30 | Session start-up and calendar load |
| 07:00 | Lynx opening; first outgoing release window |
| 12:00 | Mid-day position report to Treasury Operations |
| 18:30 | Final outgoing cut-off for high-value payments |
| 19:15 | Settlement confirmation and end-of-day position to Anchor |
| 19:45 | Session close and archive of the day's messages |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Session lost | Participant session down for more than 60 seconds | Page Application Engineering on-call; open a ticket with the Payments Canada participant desk in parallel |
| Signature failure | Any outgoing message rejected for signature errors | Check module health and key status; do not retry with an alternate key without the CISO delegate |
| Unacknowledged message | Outgoing message with no acknowledgement within 90 seconds | Check the session, then confirm status in the Lynx participant view before any resend |
| Queue ageing | Any held payment older than 30 minutes in the release queue | Notify the Wires and High-Value Payments shift lead |

## Common incidents

### Session drops after a network blip

**Symptom:** Session flaps and messages back up in Current's Lynx queue

**Response:** Confirm Tideline Network links to Payments Canada, wait for the session to re-establish and check each queued message's status before releasing. Do not restart the active node while the session is re-establishing.

### Calendar mismatch on a bank holiday

**Symptom:** Payments are rejected as outside operating hours

**Response:** Confirm the calendar file loaded from Payments Canada, reload it and replay only the rejected messages after Payments Operations approves.

### Duplicate send suspected

**Symptom:** A resent payment appears twice in the outgoing log

**Response:** Stop the dispatcher, compare end-to-end identifiers and confirm with Payments Canada whether both settled; raise a priority 2 incident.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Lynx Gateway on-call.
2. **Lynx Gateway application support.** First technical response. Works the runbook steps, holds release if a message state is uncertain and engages the vendor.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 02:00 and 05:00 Eastern, and never in the week of a Payments Canada release. Certificate rotations are scheduled with the Payments Canada test calendar. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Lynx Gateway System Overview* needs the owner of the connected system as an approver.
