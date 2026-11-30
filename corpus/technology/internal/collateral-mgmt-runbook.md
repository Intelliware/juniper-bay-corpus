---
title: "Margin Call Operations Runbook"
id: collateral-mgmt-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Operations Centres"
version: "1.2"
effective: 2026-06-22
review: 2027-06-22
summary: "How to run Margin Call: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [collateral-mgmt, crestline, clearpoint, keystone-alm, swift-gateway]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [collateral-mgmt-recovery-plan]
related: [collateral-mgmt-system-overview, clearpoint-runbook, crestline-runbook, keystone-alm-runbook, incident-mgmt-standard]
---

# Margin Call Operations Runbook

## Purpose and scope

This runbook is for the collateral operations on-call, the service desk and Application Engineering support. It describes the routine for Margin Call, its alerts and common fixes. Recovery objectives and test results are held in the confidential *Margin Call Disaster Recovery and Resilience Plan*, not here. For context see the *Margin Call System Overview*.

## Daily checks

Record in Deckhand before 07:30 Eastern.

1. Confirm the exposure file from Crestline loaded for the prior day and the count of portfolios agrees with the source.
2. Check the valuation file for collateral securities loaded and prices are dated correctly.
3. Review the overnight message queue to SWIFT Gateway for stuck messages.
4. Check calls unanswered or disputed past their deadline.
5. Confirm the margin calculation completed with no portfolio errors.

## Schedule

All times Eastern, business days.

| Time | Job or event |
|---|---|
| 06:00 | Exposure and valuation load |
| 07:00 | Morning margin calculation |
| 09:30 | Margin calls issued for the main counterparty cut-off |
| 13:00 | Intraday recalculation |
| 15:30 | Collateral movement instructions to Clearpoint |
| 18:30 | Collateral position file to Keystone |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Exposure load failed | File missing or count mismatch | Contact the Crestline on-call; hold calculation |
| Call not sent | Calculated call without outbound message | Check SWIFT Gateway; use the email fallback |
| Valuation gap | Collateral security without a price | Ask Ticker support for the price source |
| Dispute ageing | Dispute open beyond its service level | Notify the collateral team lead |
| Calculation duration | Run takes far longer than normal | Check database load; page Application Engineering |

## Common incidents

### Margin call amount differs from the counterparty

**Symptom:** A counterparty disputes the amount.

**Response:** Compare trade lists and valuation dates. Most disputes are trade differences or a stale price. Technology is involved only if a calculation defect is suspected.

### Eligible collateral rejected

**Symptom:** Collateral movement fails against an agreement.

**Response:** Check the agreement's eligibility table; fix under dual control and note the change with the approver's role.

### Exposure feed incomplete

**Symptom:** Portfolio count lower than Crestline.

**Response:** Do not issue calls on partial data. Ask Crestline to resend; if it can't resolve before the cut-off, the collateral head decides on calls using the prior day's exposure.

## Escalation

1. **Service desk** logs the incident.
2. **Collateral operations and Margin Call support** work this runbook.
3. **Vendor support** through Application Engineering.
4. **Incident manager** for priority 1 and 2 incidents, with the Head of Operations Centres and the Head of Capital Markets Middle Office informed.

## Change windows

Weekend windows. Agreement changes are business changes under dual control and don't need a technology change record, but changes to calculation logic do, and need Counterparty Credit Risk sign-off.
