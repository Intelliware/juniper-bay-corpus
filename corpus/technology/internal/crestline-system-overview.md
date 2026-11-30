---
title: "Crestline System Overview"
id: crestline-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-05-04
review: 2027-05-04
summary: "What Crestline, the front-to-risk trading platform for rates, credit and FX derivatives, does, how it is built and what it connects to."
systems: [crestline, meridian-risk, clearpoint, market-data-hub, bollard, esb, private-cloud]
policies: [bcm-standard, change-mgmt-standard, trading-limits-policy, market-risk-policy]
refers_to: [crestline-recovery-plan, trading-limits-policy]
related: [crestline-runbook, meridian-risk-system-overview, clearpoint-system-overview, market-data-hub-system-overview, flux-fx-system-overview]
---

# Crestline System Overview

## Purpose

Crestline is the platform on which Global Markets prices, books and manages interest rate, credit and foreign exchange derivatives. It covers the whole path from a trader's quote to a booked deal, a live position and a sensitivity ladder, which is why it is called a front-to-risk platform. It is the trading book of record for Juniper Bay Securities Inc. and the source of the position feed that Meridian uses to produce value-at-risk.

Crestline is a **resilience tier 1** system. If it is unavailable, desks cannot book or amend deals and risk can't be measured against limits.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner |
| Heads of the Global Markets desks (Rates, Foreign Exchange, Credit) | Product configuration and booking rules |
| Head of Capital Markets Middle Office | Trade validation, valuation control and break management |
| Head of Application Engineering | Technology owner |
| Head of Infrastructure and Cloud | Runs the Drydock private cloud that hosts it |

## Users

About 450 traders, structurers, sales staff, middle-office and market-risk analysts use Crestline each day. Access is granted through Helm, with desk-level entitlements that mirror the limit structure in the *Trading Book Limits and Delegation Policy*.

## Architecture and hosting

Crestline is a licensed vendor package, configured and extended by Application Engineering, hosted on **Drydock** in the two primary data centres. It has four layers: a thick-client and web front end, a deal-capture and booking service, a pricing grid that scales out for valuation work, and a trade and position database. Curves, surfaces and rates come from **Ticker**. Each booking, amendment and cancellation is published to **Slipway** as an event, which is how downstream systems stay current without polling.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Meridian | Out | Positions, sensitivities and trade attributes for VaR, FRTB and counterparty exposure |
| Clearpoint | Out | Trade confirmations and settlement instructions |
| Ticker | In | Curves, volatility surfaces, spot and reference data |
| Bollard | Out | Counterparty names for sanctions screening before booking |
| Flux | Both | FX risk transfer and hedging flows |
| Sounding Line | Out | Funding and hedge trades for treasury |
| Watchkeeper | Out | Trade feed for trade surveillance |

## Data

Crestline holds trade, counterparty and position data, classified **Confidential – Client** where it identifies a client and handled under the *Data Classification and Handling Standard*. Limit values and desk thresholds are not held in this document; they are set in the confidential trading limits schedule owned by Risk.

## Support and change

Change follows the *Technology Change Management Standard*, approved by the Change Advisory Board. Market-sensitive releases are not made in the month-end and quarter-end close windows. Daily operation, the batch schedule and incident handling are in the *Crestline Operations Runbook*.

## Resilience

Crestline fails over between the two primary data centres. Its recovery objectives, design and last test result are set out in the confidential *Crestline Disaster Recovery and Resilience Plan*.
