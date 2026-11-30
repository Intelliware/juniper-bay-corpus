---
title: "Flux System Overview"
id: flux-fx-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.4"
effective: 2026-04-20
review: 2027-04-20
summary: "What Flux, the electronic FX pricing and execution platform, does, how it is built and what it connects to."
systems: [flux-fx, crestline, current, market-data-hub, gull, api-gateway, private-cloud]
policies: [bcm-standard, change-mgmt-standard, market-risk-policy]
refers_to: [flux-fx-recovery-plan]
related: [flux-fx-runbook, market-data-hub-system-overview, crestline-system-overview, current-system-overview, gull-system-overview]
---

# Flux System Overview

## Purpose

Flux prices and executes foreign exchange for clients electronically. Institutional and corporate clients stream tradable spot, forward and swap quotes from it, and the same engine produces the FX rates that retail and commercial clients see when they convert currency in the Gull mobile app, Shorefront online banking and the commercial portal. A single pricing engine means that a rate shown to a client and a rate booked in the trading book can be traced to the same market snapshot.

Flux is a **resilience tier 1** system for Capital Markets and is also a client-facing dependency for Personal Banking and Business and Commercial Banking.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner |
| Head of Global Markets – Foreign Exchange | Pricing policy, spreads and client tiers |
| Head of Application Engineering | Technology owner |
| Head of Infrastructure and Cloud | Drydock hosting |
| Head of Market Risk | Limits on the e-FX book |

## Architecture and hosting

Flux is an in-house application on the **Drydock** private cloud. Its components are a pricing engine that combines raw feeds into a mid price and applies spread, skew and client-tier margins, a streaming gateway, an execution service with last-look and slippage controls, and a trade journal. Raw rates arrive from **Ticker**. Retail and commercial rate requests are served through **Causeway**, with a short rate-validity window that is enforced in Flux rather than in the channel.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Ticker | In | Real-time FX rates, volatility and reference data |
| Crestline | Out | Executed trades for risk transfer and hedging |
| Current | Out | Payment and settlement instructions for converted funds |
| Gull and Shorefront | Out | Client conversion rates, through Causeway |
| Clearpoint | Out | Trade confirmations for institutional deals |

## Users

E-FX traders, FX sales, the Foreign Exchange desk's quants, Capital Markets Middle Office and, indirectly, retail and commercial clients and their relationship managers. Spread and margin changes need the dual control described in the *Market Risk Policy*.

## Data

Flux holds quotes, executions, client tier mappings and margin tables. Margin and spread settings are commercially sensitive and are not published in this document. Client identifiers are **Confidential – Client** under the *Data Classification and Handling Standard*.

## Support and change

Releases follow the *Technology Change Management Standard*. Because Flux is live in many time zones, the change window is a short weekend slot, and pricing configuration changes made inside a trading session need an emergency-change record. Daily operation is in the *Flux Operations Runbook*.

## Resilience

Flux runs active/standby across the two primary data centres. Its recovery objectives and the result of the last failover exercise are set out in the confidential *Flux Disaster Recovery and Resilience Plan*.
