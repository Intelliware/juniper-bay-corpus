---
title: "Spinnaker Operations Runbook"
id: equities-oms-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.5"
effective: 2026-06-01
review: 2027-06-01
summary: "How to run Spinnaker: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [equities-oms, market-data-hub, clearpoint, meridian-risk, controlroom]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [equities-oms-recovery-plan]
related: [equities-oms-system-overview, market-data-hub-runbook, clearpoint-runbook, controlroom-runbook, incident-mgmt-standard]
---

# Spinnaker Operations Runbook

## Purpose and scope

This runbook is for the equities technology on-call, the service desk and Application Engineering support. It lists the daily routine, the alerts and the usual fixes for Spinnaker. Recovery objectives and exercise results are in the confidential *Spinnaker Disaster Recovery and Resilience Plan*, which the incident manager uses when a failover is considered. System context is in the *Spinnaker System Overview*.

## Daily checks

Log in Deckhand before 07:30 Eastern, ahead of the market open.

1. Confirm all FIX sessions are logged on, sequence numbers are aligned and each venue's start-of-day message was received.
2. Check the reference data load (symbols, tick sizes, halts and corporate actions) finished.
3. Confirm Ticker depth feeds are live for each venue.
4. Check the previous day's allocation file reached Clearpoint with no rejects.
5. Confirm the Watchkeeper restricted-list file is current.

## Schedule

All times Eastern, trading days.

| Time | Job or event |
|---|---|
| 05:45 | Reference data and corporate action load |
| 07:00 | FIX sessions start for pre-open |
| 09:30 | Market open |
| 16:00 | Market close |
| 17:15 | Allocation and execution file to Clearpoint |
| 18:00 | Order audit trail snapshot and archive |
| 19:00 | Position file to Meridian |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| FIX session down | Session disconnected longer than 60 seconds | Attempt re-logon; call the venue's support desk |
| Sequence gap | Gap detected on resend | Request resend; never reset without the venue's agreement |
| Router reject spike | Rejects above normal for 3 minutes | Check venue status pages and the router configuration |
| Algorithm stalled | Algo child orders not generated | Alert the desk; stop and restart the algo instance |
| Audit trail lag | Order events behind real time | Page the database administrator immediately |

## Common incidents

### Venue session drops mid-day

**Symptom:** Orders to one venue show unacknowledged.

**Response:** Re-logon; if the venue cannot be reached, the desk is told to treat in-flight orders as unknown, and the technology on-call checks drop-copy before anything is resent. Duplicate orders are the main risk.

### Fill not allocated

**Symptom:** An execution is stuck in the unallocated queue.

**Response:** Middle Office checks account mapping; fixes follow the dual control in the allocation procedure. Technology checks only when the queue grows.

### Restricted-list check failing

**Symptom:** Orders blocked with a Watchkeeper error.

**Response:** Confirm the list file loaded. If Watchkeeper is down, orders are not released without a Control Room instruction.

## Escalation

1. **Service desk** logs and pages the Spinnaker on-call.
2. **Application support** works this runbook; the vendor is engaged for product defects.
3. **Incident manager** for priority 1 and 2; a tier 1 incident is presumed to be one until ruled otherwise. The Head of Global Markets – Equities is informed immediately because client orders are affected.

## Change windows

Weekend windows only, except venue mandated changes, which are scheduled by the Change Advisory Board with the Head of Global Markets – Equities. Algorithm releases need Compliance and Market Risk sign-off before they are promoted.
