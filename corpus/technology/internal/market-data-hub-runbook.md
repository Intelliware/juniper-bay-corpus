---
title: "Ticker Operations Runbook"
id: market-data-hub-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.6"
effective: 2026-05-04
review: 2027-05-04
summary: "How to run Ticker: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [market-data-hub, crestline, flux-fx, equities-oms, quay]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [market-data-hub-recovery-plan]
related: [market-data-hub-system-overview, crestline-runbook, flux-fx-runbook, equities-oms-runbook, incident-mgmt-standard]
---

# Ticker Operations Runbook

## Purpose and scope

This runbook is for Market Data Operations, the service desk and Application Engineering support. It describes the routine for Ticker, its alerts and the common fixes. Recovery objectives and test results are in the confidential *Ticker Disaster Recovery and Resilience Plan*, which the incident manager consults in a major incident. For context see the *Ticker System Overview*.

## Daily checks

Log in Deckhand before 05:00 Eastern.

1. Confirm both feed handlers are active and each vendor session is logged on.
2. Compare a sample of instruments against a reference source for stale or frozen prices.
3. Check the reference data load: new listings, delistings, holidays and corporate actions.
4. Confirm the snapshot service holds a value for every subscribed instrument.
5. Check the entitlement queue for requests approaching their service level.

## Schedule

All times Eastern.

| Time | Job or event |
|---|---|
| 04:30 | Reference data and calendar load |
| 05:00 | Curves and surfaces build for Crestline |
| 08:00 | Pre-open vendor session checks |
| 17:30 | End-of-day prices captured |
| 19:00 | Usage report for the vendor audit |
| Monthly | Entitlement certification with the business |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Feed silence | No ticks on a venue for its expected interval | Check the vendor session; call the vendor desk |
| Frozen price | Value unchanged while the market moved | Mark the instrument stale and tell consumers |
| Handler CPU | Handler above sustained load | Rebalance subscriptions; scale at the surviving site |
| Subscription storm | Resubscription rate spiking | Throttle the offending consumer |
| Entitlement mismatch | Data delivered without an entitlement record | Inform Market Data Operations; this is a licence risk |

## Common incidents

### A vendor session drops

**Symptom:** One feed goes silent.

**Response:** Re-authenticate; if it fails, fall back to the secondary line or the backup vendor for critical instruments. Tell the Flux and Spinnaker on-calls because their stale price alerts will fire.

### Curve build fails

**Symptom:** Crestline has no curves at 05:30.

**Response:** Check the input rates for gaps, rebuild from the previous day's points for the missing tenors with the desk's approval and flag the curves as fallback.

### Unentitled user receives data

**Symptom:** The usage report shows a user without an entitlement.

**Response:** Remove access, notify Market Data Operations and log a licence compliance event.

## Escalation

1. **Service desk** logs the incident and pages the Ticker on-call.
2. **Ticker application support** works this runbook.
3. **Vendor operations desks** for feed problems, engaged through Market Data Operations.
4. **Incident manager** for priority 1 and 2 incidents; because Ticker feeds every trading platform, its incidents are presumed priority 1 or 2 until ruled otherwise.

## Change windows

Weekend windows, with vendor-mandated feed changes scheduled by the Change Advisory Board. Entitlement changes are requests in Deckhand and not technology changes.
