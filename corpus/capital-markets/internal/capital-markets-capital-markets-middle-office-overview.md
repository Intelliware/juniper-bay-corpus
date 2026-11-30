---
title: "Capital Markets Middle Office: Unit Overview"
id: capital-markets-capital-markets-middle-office-overview
division: capital-markets
classification: internal
doc_type: unit-overview
owner: "Head of Capital Markets Middle Office"
version: "2.1"
effective: 2026-04-21
review: 2027-04-21
summary: "What the Capital Markets Middle Office does: trade validation, P&L, limit reporting and control."
systems: [crestline, clearpoint, meridian-risk, collateral-mgmt, market-data-hub]
policies: [trading-limits-policy, data-governance-policy]
related: [capital-markets-operating-model, capital-markets-capital-markets-middle-office-procedure, trade-lifecycle-automation-charter, crestline-runbook]
---

# Capital Markets Middle Office: Unit Overview

## Purpose

The Capital Markets Middle Office is the independent operational control between the front office and the back office. It validates trades, explains daily profit and loss, supports limit reporting and owns the quality of trade data across Capital Markets. It reports to the Group Head, Capital Markets, but its work is independently reviewed by Finance product control and Market Risk.

## Organization

Led by the Head of Capital Markets Middle Office, with teams for:

- **Trade validation and confirmation,** checking that trade terms in Crestline and Spinnaker match counterparty confirmations from Clearpoint.
- **P&L and reconciliation,** producing daily P&L by desk and reconciling it to Finance.
- **Limit and exposure reporting,** feeding position data to Meridian and producing the daily limit pack with Market Risk.
- **Collateral and margin operations,** running margin calls in Margin Call for derivatives.
- **Data quality and change,** which supports the Trade Lifecycle Automation programme.

## Daily rhythm

1. Overnight batch results and market data are checked before the Asia and Europe sessions.
2. Trade breaks and unconfirmed trades are reviewed before the North American open.
3. Curve and price inputs from Ticker are validated.
4. P&L is produced and explained, and limit usage is reported by early evening.

## Controls

The Middle Office owns the daily break log, the ageing report and the escalation thresholds agreed with the Capital Markets Risk Committee. Material breaks are escalated to the desk head and Market Risk. Data lineage for risk data follows the *Data Governance Policy* and BCBS 239 principles.

## Relationship with Technology

Application Engineering supports Crestline and Clearpoint. The Middle Office is the business owner for operational incidents on those systems, and works with IT Service Management under the incident management standard.

## Change

The Middle Office is the main beneficiary of the Trade Lifecycle Automation programme and provides business acceptance testing for each release.
