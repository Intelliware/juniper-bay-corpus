---
title: "Market Risk Policy: Limits and Delegated Authorities Schedule"
id: market-risk-policy-limits-schedule
division: risk
classification: confidential:risk
doc_type: limits-schedule
owner: "Risk Committee of the Board"
version: "4.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Aggregate and desk market risk limits, loss triggers, backtesting thresholds and limit excess authorities."
systems: [crestline, flux-fx, market-data-hub, meridian-risk, collateral-mgmt]
policies: [market-risk-policy, trading-limits-policy, risk-appetite-framework]
related: [market-risk-policy, trading-limits-policy, risk-appetite-framework-limits-schedule, risk-market-risk-procedure, cm-risk-committee-terms-of-reference]
---

# Market Risk Policy: Limits and Delegated Authorities Schedule

## Purpose

This schedule sets the trading book market risk limits for the *Market Risk Policy*. Capital Markets operates within them under the *Trading Book Limits and Delegation Policy*; the Capital Markets Risk Committee may allocate limits to individual trading strategies but may not exceed the figures here. The Board limits are in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule*.

## Aggregate limits

| Measure | Management limit | Amber |
|---|---|---|
| Trading book 1-day 99% VaR, management limit of CAD 46 million | CAD 46 million | CAD 39.2 million |
| Stressed VaR, management limit of CAD 128 million | CAD 128 million | CAD 109 million |
| Net open foreign exchange position, all currencies | CAD 186 million | CAD 160 million |
| Equity inventory outside market-making, fair value | CAD 650 million | CAD 550 million |
| Credit spread sensitivity (CS01), trading book | CAD 8.8 million per basis point | CAD 7.5 million |

## Desk VaR sub-limits

Sub-limits sum to more than the aggregate limit because desks do not peak together; the aggregate limit always applies.

| Desk | 1-day 99% VaR sub-limit |
|---|---|
| Global Markets – Rates | CAD 21 million |
| Global Markets – Credit | CAD 14 million |
| Global Markets – Equities | CAD 12 million |
| Global Markets – Foreign Exchange | CAD 9.5 million |
| Global Markets – Commodities | CAD 4.2 million |

## Stop-loss triggers

| Desk | Monthly loss trigger | Quarterly loss trigger |
|---|---|---|
| Rates | CAD 39.4 million | CAD 70 million |
| Credit | CAD 27 million | CAD 53.5 million |
| Equities | CAD 24 million | CAD 45 million |
| Foreign Exchange | CAD 15 million | CAD 29 million |
| Commodities | CAD 8 million | CAD 15 million |

When a trigger is reached, the desk head must reduce risk to half its limit and the Head of Market Risk reviews the strategy within five business days. Positions are restored only with Capital Markets Risk Committee approval.

## Backtesting and model thresholds

- Three backtesting exceptions in a rolling 250 business days is amber and is reported to the Model Risk Committee.
- Five exceptions is red; the Enterprise Risk Committee decides on a temporary add-on to VaR.
- Price data is sourced from Ticker. A position priced from stale data for more than 3 business days is valued conservatively and reported.

## Limit excess authorities

| Excess | Delegate |
|---|---|
| Up to 5% above a limit for up to 2 business days | Head of Market Risk |
| Up to 10% above a management limit for up to 30 days | Chief Risk Officer |
| Any excess of a Board limit | Risk Committee of the Board |

Every excess is logged in Meridian with the trade or event that caused it. Desk heads cannot approve their own excess. Technical excesses from a market data error are corrected within one business day and reported monthly without a remediation plan.
