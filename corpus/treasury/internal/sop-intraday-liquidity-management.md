---
title: "Intraday Liquidity Management"
id: sop-intraday-liquidity-management
division: treasury
classification: internal
doc_type: sop
owner: "Head of Treasury Operations"
version: "2.0"
effective: 2026-06-08
review: 2027-06-08
summary: "How Treasury Operations sets the start-of-day position, pledges collateral for Lynx, watches throughput checkpoints and prioritises time-critical payments."
systems: [treasury-ops, lynx-gateway]
policies: [liquidity-risk-policy]
refers_to: [intraday-liquidity-monitoring, intraday-liquidity-monitoring-parameters, sop-lynx-payment-release, sop-contingency-funding-activation]
related: [intraday-liquidity-monitoring-charter, treasury-treasury-operations-overview, liquidity-risk-policy, lynx-payments-operating-guide]
---

# Intraday Liquidity Management

## Purpose

Lynx settles payments one by one, in real time, against funds the bank holds at the Bank of Canada. The bank must therefore have enough funds and collateral at each hour of the day to settle what its clients send, and must watch how much of that capacity it uses. This procedure sets how Treasury Operations establishes the start-of-day position, supplies liquidity through the day and reports usage.

## Scope

Settlement of Lynx payments from Juniper Bay Bank, and the intraday funding of the Real-Time Rail settlement position. Release of client payments is described in *Lynx Payment Release and Queue Management*.

## Roles

| Role | Responsibility |
|---|---|
| Treasury Operations dealer | Manages collateral, funding and the intraday position in Sounding Line |
| Treasury Operations team lead | Reviews position, approves large collateral moves |
| Wires release analyst | Releases payments and flags time-critical items |
| Head of Treasury Operations | Owns the procedure |
| Head of Liquidity Management | Receives the daily usage report and any escalation |

## Trigger and frequency

Every Lynx business day from before the exchange opens to the end-of-day cash position, with checkpoints through the day.

## Before you start

You need Sounding Line positions and forecasts, the collateral inventory eligible for pledge, the day's forecast of incoming and outgoing flows from Capital Markets and Payments, and the Lynx Gateway status. Read the checkpoint times and alert levels in *Intraday Liquidity Monitoring: Parameter Schedule*.

## Procedure

1. **Build the start-of-day position.** The dealer confirms the opening settlement balance at the Bank of Canada, the collateral already pledged and the intraday credit available against it. Record all three.
2. **Adjust collateral.** If expected outflows exceed the available capacity, pledge more eligible collateral through Sounding Line and confirm the new capacity. The team lead approves moves above the dealer's authority.
3. **Share the forecast.** Send the day's expected large flows to the Wires release analyst, including securities settlement, funding trades and client flows already known.
4. **Monitor continuously.** Watch cumulative net payments in Sounding Line. Compare the position at each checkpoint with the expected profile and the alert levels in the schedule.
5. **Support priority payments.** If the position is tight, agree with the Wires desk which time-critical payments go first. Payments with a stated deadline, central bank and securities settlement come ahead of routine client payments.
6. **Manage alerts.** At an alert level, tell the Head of Treasury Operations, increase available funds by pledging collateral or borrowing, and slow non-urgent releases.
7. **Fund the Real-Time Rail.** Maintain the prefunded position for the Real-Time Rail in line with the forecast supplied by Real-Time Payments, and top it up before it runs short.
8. **Close and report.** At the end of the day confirm the closing balance, release excess collateral where appropriate and send the usage report with peak use, throughput and any alert to Liquidity Management.

## Controls

Dual authorization for collateral movements above the dealer limit; reconciliation of the Sounding Line balance with the Bank of Canada statement before close; monthly review of peak use by the Head of Treasury Operations; quarterly report to ALCO.

## Exceptions and escalation

A shortfall that threatens a time-critical payment goes straight to the Head of Treasury Operations and the Head of Liquidity Management. A Lynx Gateway outage goes to the Payments incident manager and is also reported to the Group Treasurer. Alert-level breaches are reported to the Head of Liquidity Management the same day. Where an intraday shortfall coincides with wider funding stress, the Group Treasurer decides whether to activate the plan in *Contingency Funding Plan Activation*, which also governs the extra collateral pledged to the central bank.

## Records

Positions, collateral movements, forecasts and reports are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Throughput against the targets, peak intraday usage against alert level, collateral moved without a delay in payments, forecast accuracy.

## Related documents

*Lynx Payment Release and Queue Management*, *Intraday Liquidity Monitoring: Programme Charter*, *Liquidity and Funding Risk Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-09-29 | Added Real-Time Rail funding | Head of Treasury Operations |
| 2.0 | 2026-06-08 | Checkpoint and alert steps revised | Head of Treasury Operations |
