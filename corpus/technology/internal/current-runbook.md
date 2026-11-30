---
title: "Current Operations Runbook"
id: current-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-09-03
review: 2027-09-03
summary: "How to run Current: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway, swift-gateway, beacon, breakwater, tidewater, portside]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [current-recovery-plan]
related: [current-system-overview, current-recovery-plan, lynx-gateway-system-overview, rtr-gateway-system-overview, acss-gateway-system-overview]
---

# Current Operations Runbook

## Purpose and scope

Current is the payments hub that validates, screens, routes and posts every wire, Lynx, EFT and Real-Time Rail payment. This runbook covers the message engine, its gateway queues, the repair queues and the end-of-day settlement jobs.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Current Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Current System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the overnight EFT and cheque-item batches were routed to the ACSS Gateway and that no outbound queue holds messages older than 15 minutes.
2. Check the repair queue count against the prior business day; a count more than double the norm opens an incident.
3. Confirm Beacon and Breakwater response times in the screening path are inside normal range.
4. Review the settlement reconciliation between Current, the rail gateways and Tidewater; any unmatched payment is raised with Payments Operations.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 00:05 | Day-roll and cut-off calendar refresh |
| 01:30 | EFT outbound file build and hand-off to ACSS Gateway |
| 05:00 | Incoming EFT file validation and posting to Tidewater |
| 17:30 | Lynx and wire end-of-day close; unsettled items parked |
| 20:00 | Settlement reconciliation across rails |
| 22:00 | Archive of settled message payloads to Tributary |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Gateway queue depth | Any outbound queue above its high-water mark for 5 minutes | Check the matching gateway health; if the gateway is healthy, restart the dispatcher pool |
| Screening timeout | Beacon or Breakwater call exceeds timeout on more than 2 percent of payments for 5 minutes | Check the screening engine; failing open is not permitted, so hold payments and notify Payments Operations |
| Posting failure | Tidewater posting rejects more than 20 payments in 10 minutes | Check Slipway and Tidewater region health, then page Application Engineering |
| Duplicate message guard | Duplicate end-to-end identifier detected | Stop the originating file, preserve it and raise a priority 2 incident |

## Common incidents

### Real-time payments stuck in pending

**Symptom:** Payments Operations reports Real-Time Rail items pending for more than 20 seconds

**Response:** Check the RTR Gateway connection and Current's real-time dispatcher. Restart the dispatcher only if the gateway reports healthy; never replay messages without Payments Operations confirming the status in the rail first.

### Repair queue spike after a format change

**Symptom:** Hundreds of EFT items fail validation after a client file change

**Response:** Identify the common field error, notify the client's relationship team and bulk-repair under the documented repair procedure with a second approver.

### Late settlement reconciliation

**Symptom:** The 20:00 reconciliation does not finish by 21:00

**Response:** Find the rail with the break, raise it with the owner of that gateway and tell Treasury Operations that the intraday position may be incomplete.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Current on-call.
2. **Current application support.** First technical response. Works the runbook steps and engages the owning gateway team where a rail is involved.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, avoiding the first and last business days of the month. Changes that touch routing tables also need the Head of Payments Technology as approver. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Current System Overview* needs the owner of the connected system as an approver.
