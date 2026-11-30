---
title: "Ticker Disaster Recovery and Resilience Plan"
id: market-data-hub-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "2.5"
effective: 2026-08-03
review: 2027-08-03
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Ticker."
systems: [market-data-hub, crestline, flux-fx, equities-oms, quay, galleon, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [market-data-hub-system-overview, market-data-hub-runbook, crestline-recovery-plan, flux-fx-recovery-plan, equities-oms-recovery-plan]
---

# Ticker Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how Ticker, the market data distribution and entitlement platform, is recovered after loss of its production environment or a data centre. Almost every trading and pricing platform depends on Ticker, so it is recovered first in a combined recovery. The plan is **confidential**; the *Ticker System Overview* and *Ticker Operations Runbook* are internal and point to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Ticker RTO (recovery time objective) | 37 minutes |
| Ticker RPO (recovery point objective) | 13 seconds |

The RTO ends when real-time quotes are flowing to Crestline, Flux, Spinnaker and Quay. The RPO applies to reference data and entitlement changes; real-time quotes are not stored, so the loss of ticks inside the window is accepted and consumers resubscribe to a fresh snapshot.

## Recovery design

Ticker runs on Drydock as an active/active pair of feed handlers, one in each primary data centre, both connected to the market data vendors' lines. Consumers subscribe to a logical address that resolves to the healthy site. Reference data and the entitlement database are replicated between the sites. A site loss therefore leaves one handler running; recovery is mainly a matter of restoring capacity, re-establishing the vendor sessions that were attached to the lost site and re-seeding snapshots.

## Dependencies

- Vendor market data lines at both data centres, over Tideline Network
- Drydock capacity at the surviving site
- The entitlement database, which governs who may see which data
- The consumers: Crestline, Flux, Spinnaker, Quay and Galleon

## Recovery sequence

1. The incident manager declares a disaster and tells all consuming platform teams that Ticker is being recovered first.
2. Infrastructure and Cloud confirms capacity at the surviving site and scales the handlers.
3. Application Engineering re-establishes vendor sessions and checks each feed against a reference source.
4. Consumers resubscribe and rebuild their snapshots; each platform confirms receipt.
5. Market Data Operations verifies entitlements and reconciles usage reporting for the vendor audit.

## Last recovery test

- **Date:** 1 August 2026
- **Scope:** loss of the primary site's feed handlers during a simulated market open, with consumers resubscribing.
- **Result:** recovery took 34 minutes, inside the objective (34 minutes against 37 minutes).
- **Observation:** two vendor sessions needed manual re-authentication, and one consumer did not resubscribe automatically.

## Open gaps

1. Session re-authentication with two vendors is still manual.
2. One consumer needs a change to resubscribe on failover.
3. Capacity at one site is too small to run both handlers at peak volume for long.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is planned for the first half of FY2027.
