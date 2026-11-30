---
title: "Meridian Operations Runbook"
id: meridian-risk-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Data and Analytics (including AI)"
version: "1.4"
effective: 2026-06-08
review: 2027-06-08
summary: "How to run Meridian: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [meridian-risk, crestline, equities-oms, ledgerline, tributary]
policies: [incident-mgmt-standard, change-mgmt-standard, market-risk-policy]
refers_to: [meridian-risk-recovery-plan]
related: [meridian-risk-system-overview, crestline-runbook, capital-calc-runbook, equities-oms-runbook, incident-mgmt-standard]
---

# Meridian Operations Runbook

## Purpose and scope

This runbook is for the Market Risk technology on-call, the service desk and the Data and Analytics support team. It describes the daily routine, the alerts and the usual fixes for Meridian. Recovery objectives and exercise results are in the confidential *Meridian Disaster Recovery and Resilience Plan*. The system context is in the *Meridian System Overview*.

## Daily checks

Record in Deckhand before 06:30 Eastern, so Market Risk has results for its morning limit review.

1. Confirm the overnight VaR and stressed VaR runs completed and the P&L vector was produced.
2. Check position counts against Crestline and Spinnaker for the as-of date.
3. Check the scenario windows were refreshed from Tributary.
4. Confirm CVA and counterparty exposure jobs finished.
5. Confirm the files to Ledgerline and Plimsoll were produced and accepted.

## Schedule

All times Eastern, business days.

| Time | Job or event |
|---|---|
| 21:00 | Position load from Crestline |
| 21:30 | Position load from Spinnaker |
| 22:00 | Scenario refresh from Tributary |
| 22:30 | VaR, stressed VaR and FRTB runs |
| 02:30 | CVA and counterparty exposure |
| 04:30 | Results to Ledgerline and Plimsoll |
| Intraday, hourly | Exposure refresh for desk limit views |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Position load variance | Counts outside tolerance vs source | Hold the run; contact the trading platform on-call |
| Grid job failure | A valuation job fails after retries | Check for a bad trade or missing market data; rerun that job |
| Run overrun | Overnight run past its expected end | Scale out the grid; inform Market Risk |
| Scenario gap | Missing market data in a scenario window | Fill using the documented proxy with Market Risk approval |
| Results export failed | File to Ledgerline or Plimsoll not accepted | Resend; tell Finance and Treasury of any delay |

## Common incidents

### VaR run not complete by the morning

**Symptom:** Results are not ready when Market Risk starts.

**Response:** Tell Market Risk at once, who may use the prior day's results with Crestline sensitivities under the *Market Risk Policy*. Technology prioritises the desks with the largest limits.

### Exception in the P&L vector

**Symptom:** Backtesting shows an unusual P&L vector.

**Response:** Check for a trade missing from the position load. Model changes are not made to fix a data issue.

### Counterparty exposure drops sharply

**Symptom:** A counterparty exposure looks too low.

**Response:** Check that the collateral and netting data from Margin Call loaded; rerun the counterparty job after the fix.

## Escalation

1. **Service desk** logs the incident and pages the Meridian on-call.
2. **Application support** works this runbook; the Head of Market Risk is told of any delay to the morning results.
3. **Incident manager** for priority 1 and 2; a risk-reporting failure that affects a regulatory deadline is priority 2 at minimum.

## Change windows

Weekend windows through the Change Advisory Board. Model and parameter changes also need the Model Risk Committee's approval, and no model change is made in a regulatory reporting week.
