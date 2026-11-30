---
title: "Treasury Operations: Operating Procedure"
id: treasury-treasury-operations-procedure
division: treasury
classification: internal
doc_type: procedure
owner: "Head of Treasury Operations"
version: "2.1"
effective: 2026-03-01
review: 2027-03-01
summary: "Daily settlement, reconciliation, intraday monitoring and break handling for Treasury Operations."
systems: [treasury-ops, keystone-alm, lynx-gateway, rtr-gateway, swift-gateway, collateral-mgmt]
policies: [liquidity-risk-policy, bcm-standard, incident-mgmt-standard]
related: [treasury-treasury-operations-overview, treasury-liquidity-management-procedure, liquidity-risk-policy, lynx-gateway-system-overview]
---

# Treasury Operations: Operating Procedure

## Purpose and scope

This procedure describes the daily cycle of Treasury Operations and how breaks and intraday alerts are handled. It applies to Settlements, Cash and Nostro Management, Collateral Operations and the duty management desk. Intraday limits and early-warning levels are in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*.

## Daily cycle

1. **Start of day (6:30 a.m.).** The duty manager checks that Sounding Line loaded overnight settlements and that gateway connections to Lynx, the Real-Time Rail and SWIFT are up.
2. **Settlement.** Settlements confirms each trade with the counterparty, matches the confirmation to the trade record and releases the settlement instruction after four-eyes approval.
3. **Cash and nostro.** Cash and Nostro Management projects balances for each settlement account, funds shortfalls and invests excesses within the approved limits.
4. **Intraday monitoring.** Throughout the day the duty manager watches position and usage; at the early-warning level the manager tells Liquidity Management at once and records the cause.
5. **Collateral.** Collateral Operations confirms margin calls, moves eligible collateral and updates positions in Margin Call.
6. **End of day.** Reconcile positions in Sounding Line to custody, nostro and ledger records. Open items are classified and assigned.
7. **Report.** Send the prior-day peak intraday usage and the open breaks to Liquidity Management by 9:00 a.m. the next day.

## Break handling

| Age of break | Action |
|---|---|
| Same day | Settlements investigates and clears |
| Next business day | Escalate to the Head of Settlements |
| Third business day | Escalate to the Head of Treasury Operations, who informs the Group Treasurer |

Any break that could produce a loss is reported to the Operational Risk team under the *Operational Risk Management Framework*.

## Manual fallback

If Sounding Line is unavailable, the duty manager follows the fallback runbook held with the *Business Continuity and Disaster Recovery Standard*, uses the approved manual instruction templates and informs the Group Treasurer. The fallback is tested each quarter.

## Controls

Four-eyes on settlement instructions, access limited by role under the *Access Control Standard*, daily reconciliation attestations and a monthly review of breaks by the Head of Treasury Operations.
