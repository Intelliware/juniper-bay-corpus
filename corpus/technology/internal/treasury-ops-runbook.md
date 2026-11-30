---
title: "Sounding Line Operations Runbook"
id: treasury-ops-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.5"
effective: 2026-06-29
review: 2027-06-29
summary: "How to run Sounding Line: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [treasury-ops, lynx-gateway, keystone-alm, crestline, anchor, swift-gateway]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [treasury-ops-recovery-plan]
related: [treasury-ops-system-overview, lynx-gateway-system-overview, keystone-alm-runbook, crestline-runbook, incident-mgmt-standard]
---

# Sounding Line Operations Runbook

## Purpose and scope

This runbook is for the Treasury technology on-call, Treasury Operations and the service desk. It describes the routine for Sounding Line, its alerts and common fixes. Recovery objectives and test results are in the confidential *Sounding Line Disaster Recovery and Resilience Plan* and are not repeated here. System context is in the *Sounding Line System Overview*.

## Daily checks

Log in Deckhand before 06:30 Eastern, ahead of the first Lynx session.

1. Confirm the position engine is receiving Lynx status messages and the position timestamp is current.
2. Check that overnight nostro statements from each account servicer loaded and reconciled.
3. Review unmatched nostro items older than the Treasury Operations service level.
4. Confirm the maker-checker workflow is available and the release queue is empty.
5. Check the Crestline funding trade interface for rejected trades.

## Schedule

All times Eastern, business days.

| Time | Job or event |
|---|---|
| 06:30 | Start of day: opening balances loaded |
| 07:30 | Lynx first window opens |
| 10:00 | Intraday forecast refresh (hourly after this) |
| 16:30 | Lynx end-of-day position fixed |
| 18:00 | Funding trade settlement and accounting file to Anchor |
| 19:00 | Liquidity extract to Keystone |
| 22:00 | Nostro statement reconciliation |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Position feed stale | No Lynx update beyond the tolerance | Check Lynx Gateway; Treasury Operations uses the Lynx screens |
| Nostro statement missing | Expected statement not received | Contact the account servicer through Treasury Operations |
| Release queue stuck | Payments awaiting a checker beyond their window | Notify the Treasury Operations shift lead |
| Forecast job late | Hourly forecast not published | Rerun; check for a failed input |
| Dual-control bypass | Any release with the same user as maker and checker | Treat as a security incident |

## Common incidents

### Lynx position differs from Sounding Line

**Symptom:** The system position and Lynx disagree.

**Response:** Check the last processed event and any queued payments. Use Lynx as the source of truth, rebuild from the Lynx Gateway log and tell Liquidity Management of the interval where the position was uncertain.

### Funding trade not accounted

**Symptom:** A settled funding trade is missing in Anchor.

**Response:** Resend the 18:00 file for that trade; Finance confirms the posting.

### Nostro statement will not reconcile

**Symptom:** Large break after an overnight load.

**Response:** Check for a changed statement format or a duplicate load. Duplicates are reversed under dual control.

## Escalation

1. **Service desk** logs the incident and pages the Sounding Line on-call.
2. **Application support** works this runbook; the vendor is engaged through Application Engineering.
3. **Incident manager** for priority 1 and 2; as tier 1 systems, Sounding Line incidents start at priority 1 or 2. The Group Treasurer's office and Payments Operations are informed.

## Change windows

Weekend windows, outside the Lynx release dates and month-end. Emergency fixes that affect payment release need the Head of Treasury Operations and the Head of Application Engineering to approve together.
