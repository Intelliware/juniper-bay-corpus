---
title: "Crestline Disaster Recovery and Resilience Plan"
id: crestline-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "2.1"
effective: 2026-08-17
review: 2027-08-17
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Crestline."
systems: [crestline, meridian-risk, clearpoint, market-data-hub, bollard, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework]
related: [crestline-system-overview, crestline-runbook, flux-fx-recovery-plan, market-data-hub-recovery-plan, meridian-risk-recovery-plan]
---

# Crestline Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Crestline, the front-to-risk trading platform for rates, credit and FX derivatives, is recovered after the loss of its production environment or of the primary data centre. It is a **confidential** document: recovery objectives and test results are kept here so that the *Crestline System Overview* and the *Crestline Operations Runbook* can stay internal. The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Crestline RTO (recovery time objective) | 47 minutes |
| Crestline RPO (recovery point objective) | 19 seconds |

The RTO runs from the incident manager's declaration to the point at which traders can book and amend deals and the end-of-day risk run can be started. The RPO is the largest loss of booked trade events the Capital Markets business has accepted. Because every booking is also published to the Slipway event stream, bookings inside the RPO window are replayed rather than re-keyed.

## Recovery design

Crestline runs on Drydock in an active/passive pair: the primary data centre hosts the application, pricing grid and trade database; the secondary data centre holds a warm standby with synchronous log shipping for the trade store and asynchronous replication for the position cache. Failover promotes the standby database, restarts the pricing grid workers and repoints the Causeway and Slipway routes. The pricing grid scales back out from a minimal footprint, which is the longest step.

The vendor supports the failover under its support agreement but does not run it; Application Engineering owns the procedure.

## Dependencies

- Drydock virtualization and storage at the secondary data centre
- Ticker, for curves and market data (recovered first; see the *Ticker Disaster Recovery and Resilience Plan*)
- Meridian, which consumes the position feed for risk and must be re-pointed
- Clearpoint, which receives trade confirmations for settlement
- Bollard, for the sanctions screen on counterparties
- Helm single sign-on and Tideline Network links between the trading floor and the secondary site

## Recovery sequence

1. The incident manager declares a disaster after consulting the Head of Global Markets technology and the Head of Application Engineering.
2. Infrastructure and Cloud promotes the standby storage and database.
3. Application Engineering starts the pricing grid and reconnects Ticker, Clearpoint and Meridian.
4. Capital Markets Middle Office validates the open positions against the last end-of-day snapshot and the replayed event stream.
5. The trading desks are released under the *Trading Book Limits and Delegation Policy*, with the Capital Markets Risk Committee chair informed.

## Last recovery test

- **Date:** 14 March 2026
- **Scope:** planned failover of the full Crestline stack to the secondary data centre, with a simulated day of rates and FX booking.
- **Result:** recovery took 52 minutes, over the objective (52 minutes against 47 minutes).
- **Observation:** the pricing grid took longer than planned to scale out, and a stale certificate on the Ticker connection delayed the market data reconnect.

## Open gaps

1. The pricing grid scale-out is being pre-warmed to close the overrun.
2. Certificate rotation on the Ticker and Clearpoint interfaces is not yet part of the failover checklist.
3. The credit derivatives book has not been tested with a full valuation run after failover.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee through the resilience report. A re-test is booked for the first half of FY2027.
