---
title: "Daily P&L Attribution and Sign-Off"
id: sop-daily-pnl-signoff
division: capital-markets
classification: internal
doc_type: sop
owner: "Head of Capital Markets Middle Office"
version: "3.1"
effective: 2026-01-26
review: 2027-01-26
summary: "How the daily profit and loss is produced, explained by risk factor, reconciled between flash and actual, and signed off by desk heads."
systems: [crestline, meridian-risk]
policies: [trading-limits-policy, market-risk-policy]
refers_to: [derivative-valuation-and-ipv, derivative-valuation-and-ipv-parameters]
related: [sop-month-end-ipv, sop-limit-breach-escalation, capital-markets-capital-markets-middle-office-overview, trading-limits-policy, market-risk-policy]
---

# Daily P&L Attribution and Sign-Off

## Purpose

Every trading day the Middle Office tells each desk head and Market Risk what the desk earned or lost and why. This procedure explains how the flash and actual figures are produced, how the movement is attributed to risk factors, how unexplained amounts are treated and how a desk head signs the result.

## Scope

Daily profit and loss for the Rates, Credit, FX, Equities and Commodities desks, as booked in Crestline and risk-measured in Meridian. Month-end valuation adjustments are covered in *Month-End Independent Price Verification*.

## Roles

| Role | Responsibility |
|---|---|
| Middle Office P&L analyst | Produces the flash and actual, builds the attribution |
| P&L team lead | Reviews attribution, chases unexplained P&L |
| Desk head | Reviews and signs off the desk's P&L |
| Market Risk analyst | Receives the report, checks consistency with risk |
| Head of Capital Markets Middle Office | Owns the procedure |

## Trigger and frequency

Daily on trading days. The flash is issued soon after the close of the North American markets, and the actual after end-of-day marks are loaded.

## Before you start

Check that end-of-day market data has been loaded from Ticker, that all trades have been booked and that the Meridian sensitivities for the day are available. If any are missing, mark the P&L as provisional.

## Procedure

1. **Run the flash.** The analyst produces the flash P&L by desk from Crestline using the closing marks and posts it to the desk head and Market Risk.
2. **Load the actual.** After the end-of-day marks and bookings are final, run the actual P&L in Crestline and compare it with the flash.
3. **Explain the flash to actual movement.** Late trades, marks changed after review and corrections are listed with their value. Large differences need a note from the trader.
4. **Attribute by risk factor.** Using Meridian sensitivities and the day's market moves, divide the P&L into carry, delta, gamma, vega, new trades, fees and other. Each row is shown as a number and a percentage.
5. **Compute the unexplained P&L.** The unexplained amount is actual P&L less the sum of attributed items. Compare it with the unexplained tolerance in *Derivative Valuation and Independent Price Verification: Parameter Schedule*.
6. **Investigate breaches.** If the unexplained amount is outside tolerance, the analyst finds the cause (missing risk factor, stale market data, a bad booking) and records it. The P&L team lead decides whether the attribution model must be revised.
7. **Sign off.** The desk head reviews the P&L and attribution in Crestline and signs. If the desk head does not sign by the deadline, the P&L team lead publishes it marked unsigned and the Head of Capital Markets Middle Office is told.
8. **Report.** Publish the signed P&L pack to Finance, Market Risk and desk management.

## Controls

Segregation of duties: traders cannot change marks or the attribution; any adjustment to the actual needs a reason code and the team lead's approval; the flash-to-actual difference is reviewed daily; month-end P&L is reconciled to the general ledger.

## Exceptions and escalation

Persistent unexplained P&L on a desk for three consecutive days, a large flash-to-actual difference, or a missing sign-off is escalated to the Head of Capital Markets Middle Office and the Market Risk head of desk coverage. Persistent attribution failure is raised with the Capital Markets Risk Committee.

## Records

P&L reports, attribution, notes and sign-offs are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Flash and actual published on time, unexplained P&L within tolerance, signed on time by desk, adjustments after publication.

## Related documents

*Trading Limit Breach Escalation*, *Month-End Independent Price Verification*, *Market Risk Policy*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.0 | 2025-05-12 | Added attribution by risk factor | Head of Capital Markets Middle Office |
| 3.1 | 2026-01-26 | Sign-off deadline rule added | Head of Capital Markets Middle Office |
