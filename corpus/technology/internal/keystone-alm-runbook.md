---
title: "Keystone Operations Runbook"
id: keystone-alm-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.3"
effective: 2026-06-15
review: 2027-06-15
summary: "How to run Keystone: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [keystone-alm, tributary, ledgerline, anchor, collateral-mgmt, treasury-ops]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [keystone-alm-recovery-plan]
related: [keystone-alm-system-overview, treasury-ops-runbook, collateral-mgmt-runbook, capital-calc-runbook, incident-mgmt-standard]
---

# Keystone Operations Runbook

## Purpose and scope

This runbook is for the Treasury technology on-call, the service desk and Application Engineering support. It sets out the daily routine, the alerts and common fixes for Keystone. Recovery objectives and test results are held in the confidential *Keystone Disaster Recovery and Resilience Plan*, not here. System context is in the *Keystone System Overview*.

## Daily checks

Log in Deckhand before 07:00 Eastern, since Liquidity Management reviews the prior day's LCR at 08:00.

1. Confirm all source extracts loaded, comparing row counts and control totals with Tributary.
2. Check the balance reconciliation to Anchor: no unexplained differences above the Treasury threshold.
3. Confirm the daily liquidity run and the cash flow projection completed.
4. Check the encumbrance feed from Margin Call.
5. Confirm results reached Tributary and Ledgerline.

## Schedule

All times Eastern.

| Time | Job or event |
|---|---|
| 01:00 | Extract load from Tributary |
| 02:30 | Reconciliation to Anchor |
| 03:00 | Cash flow projection |
| 04:30 | LCR, NSFR and NCCF calculation |
| 05:30 | Results published to Treasury and Ledgerline |
| Month-end, third working day | IRRBB EVE and NII run |
| Month-end, fifth working day | FTP curve build and publication |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Extract incomplete | Source file missing or control total off | Ask the source owner to resend; hold the run |
| Reconciliation break | Balance difference over threshold | Treasury Operations checks the mapping; do not override |
| Calculation failure | A product group fails to project | Check for a new product code without a mapping |
| Run overrun | Liquidity run past 06:30 | Notify Liquidity Management |
| Curve publication failed | FTP curves not delivered | Resend; tell Finance and the business line pricing teams |

## Common incidents

### New product missing from the cash flow engine

**Symptom:** A new product's balances fall into an unmapped bucket.

**Response:** Treasury maps the product; Application Engineering reloads. A product created outside the New Product and Initiative Approval Policy is reported to the Operational Risk team.

### LCR differs from Ledgerline

**Symptom:** The regulatory return does not agree with Keystone.

**Response:** Compare the data cut-off and the treatment of encumbered assets. Do not alter either system until Treasury identifies the cause.

### Intraday feed from Sounding Line stalls

**Symptom:** Intraday positions are stale.

**Response:** Contact the Sounding Line on-call; Liquidity Management is told to use the Sounding Line screens directly.

## Escalation

1. **Service desk** logs and pages the Keystone on-call.
2. **Application support** works this runbook; Treasury is informed of delays to liquidity results.
3. **Incident manager** for priority 1 and 2 incidents. A failure that would delay a regulatory liquidity report is escalated to the Group Treasurer's office.

## Change windows

Weekend windows, but not during month-end or the regulatory reporting weeks. Behavioural assumption changes are Treasury governance changes approved by ALCO, then applied through a controlled configuration change.
