---
title: "RTR Gateway Operations Runbook"
id: rtr-gateway-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-06-26
review: 2027-06-26
summary: "How to run RTR Gateway: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [rtr-gateway, current, beacon]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [rtr-gateway-recovery-plan]
related: [rtr-gateway-system-overview, rtr-gateway-recovery-plan, current-system-overview, beacon-system-overview]
---

# RTR Gateway Operations Runbook

## Purpose and scope

RTR Gateway connects the bank to the Real-Time Rail and runs 24 hours a day. This runbook covers response-time monitoring, the prefunded position, message reconciliation and the participant session.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *RTR Gateway Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *RTR Gateway System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Review the prior 24 hours' response-time report; the 99th percentile should sit well inside the rail's time budget.
2. Confirm the prefunded rail position is above its warning level, with Treasury Operations on any top-up.
3. Check the reject-rate dashboard by reason code; a new dominant reason code opens an investigation.
4. Confirm both data-centre instance groups are taking traffic.

## Schedule

The gateway has no closing window. Times are Eastern.

| Time | Job or event |
|---|---|
| Continuous | Real-time message handling, all day, every day |
| 00:30 | Daily reconciliation extract to Current |
| 02:00 | Position statement exchange with Payments Canada |
| 04:00 | Purge of expired idempotency records |
| Hourly | Position check against Treasury Operations threshold |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Response-time breach | 99th percentile response above 80 percent of the rail budget for 3 minutes | Check Beacon scoring latency first, then instance health; scale out the message tier |
| Position low | Prefunded position below warning level | Notify Treasury Operations to top up; page the incident manager if it reaches the floor |
| Participant session lost | Session down in either data centre | Check Tideline Network links; the other data centre keeps carrying traffic while the session recovers |
| Reject spike | Reject rate above three times the trailing average | Identify the reason code and check for a client-side or rail-side change |

## Common incidents

### Beacon latency causes timeouts

**Symptom:** Incoming payments rejected for timeout, scoring latency high

**Response:** Confirm Beacon health with the fraud platform on-call. If the scoring service is degraded, apply the approved degraded-scoring rule set and tell Fraud Operations; never bypass scoring.

### Position exhausted

**Symptom:** Outgoing payments rejected for insufficient position

**Response:** Treasury Operations tops up the position; Real-Time Payments staff tell business channels to expect a delay.

### Out-of-order status after a restart

**Symptom:** Current shows a payment pending that the rail shows settled

**Response:** Query the rail's participant view, update the status through the documented correction path and record it in the daily reconciliation.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the RTR Gateway on-call.
2. **RTR Gateway application support.** First technical response, on call around the clock. Works the runbook steps and brings in Beacon support for scoring problems.
3. **Third line.** The in-house development team with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Because the service never closes, changes are rolled out one data centre at a time on Tuesday or Wednesday between 02:00 and 04:00 Eastern, outside peak payment periods. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *RTR Gateway System Overview* needs the owner of the connected system as an approver.
