---
title: "Flux Disaster Recovery and Resilience Plan"
id: flux-fx-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "1.8"
effective: 2026-08-24
review: 2027-08-24
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Flux."
systems: [flux-fx, crestline, current, market-data-hub, gull, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [flux-fx-system-overview, flux-fx-runbook, crestline-recovery-plan, market-data-hub-recovery-plan, gull-recovery-plan]
---

# Flux Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how Flux, the electronic foreign exchange pricing and execution platform, is recovered after the loss of its production environment or of a data centre. Flux also supplies the FX rates shown to retail and commercial clients in the Gull app and Shorefront, so its recovery has a client-facing dimension as well as a trading one. The plan is **confidential** because it holds recovery figures; the *Flux System Overview* and *Flux Operations Runbook* are internal and point here.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Flux RTO (recovery time objective) | 44 minutes |
| Flux RPO (recovery point objective) | 12 seconds |

The RTO ends when Flux is publishing executable quotes to clients. The RPO covers executed client trades; a trade accepted by Flux must never be lost, so the figure is met by synchronous replication of the trade journal, with the 12 seconds applying to pricing state and the quote cache only.

## Recovery design

Flux is an in-house application on Drydock with two active nodes in the primary data centre and a hot standby in the secondary. The pricing engine is stateless and starts from the latest rate snapshot. The execution and trade journal service is the stateful component, replicated synchronously. Client-facing rate feeds to Gull and Shorefront are served through Causeway, which holds a last-good rate for a short, fixed period so clients see an indicative-only banner rather than an error.

## Dependencies

- Ticker for market data (recover Ticker first)
- Crestline for risk transfer of executed trades
- Current for settlement instructions and payments
- Causeway for the client rate feeds
- Drydock and Tideline Network at the secondary data centre
- Helm for trader and sales authentication

## Recovery sequence

1. The incident manager declares the disaster and the e-FX desk head suspends client streaming.
2. Infrastructure and Cloud activates the hot standby and confirms the journal is current.
3. Application Engineering starts the pricing engine against the latest Ticker snapshot and runs the pre-open price sanity check.
4. Streaming resumes in stages: internal desks, institutional clients, then retail and commercial rate feeds.
5. Middle Office reconciles executions in the journal against Crestline and Current.

## Last recovery test

- **Date:** 20 June 2026
- **Scope:** switchover of Flux to the secondary data centre during a simulated market-open, including the client rate feed.
- **Result:** recovery took 38 minutes, inside the objective (38 minutes against 44 minutes).
- **Observation:** the staged resumption worked, and the indicative-only banner displayed correctly in Gull.

## Open gaps

1. The standby has not been tested under a peak-volatility quote rate.
2. The failover checklist assumes Ticker is already up; a combined Flux and Ticker failover has not been rehearsed.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is scheduled for the first half of FY2027.
