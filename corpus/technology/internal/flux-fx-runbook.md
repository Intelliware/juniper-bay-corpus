---
title: "Flux Operations Runbook"
id: flux-fx-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.3"
effective: 2026-05-26
review: 2027-05-26
summary: "How to run Flux: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [flux-fx, crestline, current, market-data-hub, gull, api-gateway]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [flux-fx-recovery-plan]
related: [flux-fx-system-overview, market-data-hub-runbook, crestline-runbook, gull-system-overview, incident-mgmt-standard]
---

# Flux Operations Runbook

## Purpose and scope

This runbook is for the Capital Markets technology on-call, the service desk and Application Engineering support who look after Flux. It sets out the routine, the alerts and the usual fixes. Recovery objectives and failover results are in the confidential *Flux Disaster Recovery and Resilience Plan* and are deliberately not repeated here. For the system context see the *Flux System Overview*.

## Daily checks

Complete and log in Deckhand before the Asian session handover at 05:00 Eastern, and again at 07:30.

1. Confirm both pricing nodes are active and the standby is in sync.
2. Check the latest Ticker snapshot age for the major currency pairs and the pairs with thin liquidity.
3. Confirm the client rate feed served through Causeway for Gull and Shorefront is within its validity window.
4. Review rejected executions overnight and the reason codes (last-look, stale price, credit).
5. Confirm the previous day's trades reached Crestline and Current.

## Schedule

All times Eastern.

| Time | Job or event |
|---|---|
| Sunday 17:00 | Market open: streaming starts |
| 06:00 | Margin table refresh for the retail and commercial rate feed |
| 17:00 | Daily roll for forward points |
| 17:30 | Trade journal export to Crestline |
| 21:00 | Settlement instructions to Current |
| Friday 17:00 | Market close: streaming stops |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Stale price | A pair's mid is older than its tolerance | Pause that pair; contact the Ticker on-call |
| Spread blow-out | Quoted spread wider than the desk's alert level | Check inputs for a bad tick; inform the e-FX desk |
| Execution reject rate | Reject rate above normal for 5 minutes | Look at last-look settings and venue connectivity |
| Journal replication lag | Standby behind primary | Page infrastructure; do not fail over without the incident manager |
| Rate feed breach | Retail conversion rate older than its validity window | Switch the channel to indicative-only |

## Common incidents

### Bad tick moves a price

**Symptom:** A currency pair quotes far from the market.

**Response:** Pause the pair at once, confirm against a second source, flush the cache and resume. Any trades done inside the window are listed for the desk head and Middle Office to review.

### Client conversion rate looks wrong in Gull

**Symptom:** Contact centre reports a different rate from the market.

**Response:** Check the margin table version and the validity window. If the rate feed is stale, set indicative-only and inform the Contact Centre through the service desk.

### Settlement instruction missing

**Symptom:** A booked FX trade has no matching Current instruction.

**Response:** Resend from the journal export; confirm Current accepted it before closing the incident.

## Escalation

1. **Service desk** logs the incident and pages the Flux on-call.
2. **Flux application support** investigates; Infrastructure and Cloud is engaged for Drydock issues.
3. **Incident manager** for priority 1 and 2 incidents; tier 1 incidents are presumed priority 1 or 2. The incident manager, the Head of Application Engineering and the Head of Global Markets – Foreign Exchange decide jointly on suspending streaming or invoking the recovery plan.

## Change windows

Weekend only, after the Friday close and before the Sunday open. Margin and spread table changes are made by the desk through the controlled screen with dual approval. All other changes follow the *Technology Change Management Standard*.
