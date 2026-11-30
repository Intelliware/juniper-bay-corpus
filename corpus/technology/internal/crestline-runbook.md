---
title: "Crestline Operations Runbook"
id: crestline-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.4"
effective: 2026-06-15
review: 2027-06-15
summary: "How to run Crestline: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [crestline, meridian-risk, clearpoint, market-data-hub, bollard, esb]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [crestline-recovery-plan]
related: [crestline-system-overview, market-data-hub-runbook, meridian-risk-runbook, clearpoint-runbook, incident-mgmt-standard]
---

# Crestline Operations Runbook

## Purpose and scope

This runbook is for the service desk, the Capital Markets technology on-call and Application Engineering support. It covers the daily routine for Crestline, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Crestline Disaster Recovery and Resilience Plan*, which the incident manager consults before any failover. The system context is in the *Crestline System Overview*.

## Daily checks

Record each result in Deckhand before 07:00 Eastern.

1. Confirm the overnight end-of-day valuation completed and the curve snapshot is stamped for the prior business date.
2. Check the Slipway event queue for Crestline: no backlog, no dead-letter entries.
3. Confirm the pricing grid shows the expected worker count and no workers in a restarting state.
4. Check the Ticker feed heartbeat and the age of the newest curve for each currency.
5. Confirm the Meridian position file reconciled to Crestline totals.

## Schedule

All times Eastern, business days unless stated.

| Time | Job or event |
|---|---|
| 05:30 | Curve and surface load from Ticker |
| 06:15 | Pricing grid scale-out for the trading day |
| 17:00 | Booking cut-off for same-day valuation |
| 18:30 | End-of-day valuation and P&L snapshot |
| 21:00 | Position and sensitivity file to Meridian |
| 22:30 | Confirmation file to Clearpoint |
| Month-end | Valuation adjustments run, then frozen for Finance |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Grid worker starvation | Pending valuation jobs above the queue threshold for 10 minutes | Scale out the grid; check for a runaway portfolio request |
| Stale curve | Any currency curve older than its expected refresh | Raise with the Ticker on-call before the desk prices off it |
| Booking event lag | Slipway publish lag above 60 seconds | Check the bus; do not restart the booking service |
| Screening timeout | Bollard calls failing on new counterparties | Bookings with new counterparties queue; notify Middle Office |
| Database log space | Transaction log above 80 percent | Page the database administrator; archive logs |

## Common incidents

### Valuation run did not finish

**Symptom:** The 18:30 end-of-day job is still running at 20:30.

**Response:** Check for a single trade timing out the grid, exclude it under dual control with Middle Office, rerun the remainder and book the exclusion as a manual adjustment. Meridian is told its file will be late.

### Trader cannot book a deal

**Symptom:** Booking rejected with a limit or static-data error.

**Response:** A limit rejection is a control, not a fault: refer to Market Risk. A static-data error is fixed by the product control team in the reference data screens.

### Positions differ from Meridian

**Symptom:** The 21:00 reconciliation shows a break.

**Response:** Compare trade counts for the period; a missing event is replayed from the Slipway log. Do not edit positions directly.

## Escalation

1. **Service desk (Deckhand)** logs the incident and pages the Crestline on-call.
2. **Crestline application support** works this runbook and engages Infrastructure and Cloud if Drydock is involved.
3. **Vendor support** is engaged by Application Engineering under the support agreement.
4. **Incident manager** is appointed for priority 1 and 2 incidents. A tier 1 incident is treated as priority 1 or 2 until ruled otherwise. The incident manager and the Head of Application Engineering decide whether to invoke the recovery plan; the Group Head, Capital Markets is informed.

## Change windows

The standing window is Saturday 20:00 to Sunday 04:00 Eastern. Pricing model and curve configuration changes also need Market Risk sign-off. Emergency changes are reviewed after the event by the Change Advisory Board.
