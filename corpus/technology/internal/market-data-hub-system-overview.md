---
title: "Ticker System Overview"
id: market-data-hub-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-04-27
review: 2027-04-27
summary: "What Ticker, the market data distribution and entitlement platform, does, how it is built and what it connects to."
systems: [market-data-hub, crestline, flux-fx, equities-oms, quay, galleon, private-cloud]
policies: [bcm-standard, change-mgmt-standard, third-party-risk-policy]
refers_to: [market-data-hub-recovery-plan]
related: [market-data-hub-runbook, crestline-system-overview, flux-fx-system-overview, equities-oms-system-overview, quay-system-overview]
---

# Ticker System Overview

## Purpose

Ticker receives real-time and reference market data from external data vendors and exchanges, normalises it and distributes it to the platforms that need it. It also keeps the entitlement records that decide which user or system may see which data set, which matters because vendors charge by user and by data class and audit the bank's usage. Ticker is the shared source of market data for Crestline, Flux, Spinnaker, Quay (direct investing) and Galleon (wealth). It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner |
| Head of Market Data Operations | Vendor contracts, entitlements and usage reporting |
| Head of Application Engineering | Technology owner |
| Head of Infrastructure and Cloud | Drydock hosting and network |
| Head of Third-Party Risk Management | Vendor oversight under the *Third-Party Risk Management Policy* |

## Architecture and hosting

Ticker is built in-house and hosted on **Drydock** in the two primary data centres. Feed handlers receive vendor data over dedicated lines through **Tideline Network**, normalise it into a common symbology and publish through a low-latency messaging layer. A snapshot service holds the last value for every instrument so that a new subscriber receives a full state. A separate reference data service holds instruments, calendars and curves definitions. The entitlement service checks each subscription request against a Helm-sourced user or application identity.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crestline | Out | Curves, surfaces, rates and reference data |
| Flux | Out | FX rates and volatilities |
| Spinnaker | Out | Quotes and depth |
| Quay and Galleon | Out | Delayed and real-time quotes for retail and advisor views |
| Helm | In | Identities used for entitlement checks |
| Vendors | In | Real-time and end-of-day data |

## Users

Traders, advisors, direct investing clients (indirectly) and systems. Entitlement requests are raised through Deckhand and approved by Market Data Operations.

## Data

Market data is licensed content and must not be redistributed outside its agreements. Ticker stores no client personal information, but entitlement records identify employees and are handled under the *Data Classification and Handling Standard*.

## Support and change

Changes follow the *Technology Change Management Standard*. Vendor feed changes and exchange fee changes are managed through the vendor change calendar. Daily operation is in the *Ticker Operations Runbook*.

## Resilience

Ticker's recovery objectives, active/active design and test results are described in the confidential *Ticker Disaster Recovery and Resilience Plan*.
