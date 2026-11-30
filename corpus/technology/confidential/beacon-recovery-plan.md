---
title: "Beacon Disaster Recovery and Resilience Plan"
id: beacon-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "4.0"
effective: 2026-04-09
review: 2027-04-09
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Beacon."
systems: [beacon, current, switchyard, cardinal, portside, gull, verity]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [beacon-system-overview, beacon-runbook, current-recovery-plan, switchyard-recovery-plan, cardinal-recovery-plan]
---

# Beacon Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Beacon is recovered after the loss of its production environment or of a data centre or region. Beacon runs on the Drydock private cloud with model serving from Estuary; the plan covers the scoring tier, the rules engine, the case tier and the feature store. It is a **confidential** document. Recovery objectives and test results are held here so that the *Beacon System Overview* and *Beacon Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Beacon RTO (recovery time objective) | 65 minutes |
| Beacon RPO (recovery point objective) | 30 seconds |

The Beacon RTO runs from the moment the incident manager declares a disaster to the point at which every channel is again receiving real-time scores and decisions from Beacon. The Beacon RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The scoring tier runs active in both primary data centres. Rules and case data replicate between sites, and the feature store keeps a warm replica. Model serving falls back to a cached copy of the last approved model if Estuary is unavailable, so that scoring continues with possibly stale models rather than not at all. When the scoring tier is down entirely, channels use the degraded scoring mode defined in the *Payments Risk Policy*, which holds a fixed share of high-risk payment types for manual review.

## Dependencies

Beacon can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud (see the *Drydock Disaster Recovery and Resilience Plan*)
- Estuary for model serving (see the *Estuary Disaster Recovery and Resilience Plan*)
- Slipway for event delivery to case queues
- Current, Switchyard and RTR Gateway, which depend on Beacon's decisions
- The Fraud Operations case tooling

## Recovery sequence

1. The incident manager declares the disaster and the Head of Fraud Operations approves degraded scoring mode.
2. Infrastructure and Cloud removes the failed site from the load balancer.
3. Application Engineering promotes the feature store replica and confirms the rules version.
4. Scoring is reconnected one channel at a time, starting with real-time payments, then cards, then wires and EFT.
5. Payments held in degraded mode are rescored and released or declined.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 9 August 2026
- **Scope:** a loss of the primary data centre with all scoring served from the second, with the feature store promoted and the model cache used.
- **Result:** Beacon recovered in 72 minutes, over the objective (72 minutes against 65 minutes).
- **Observation:** Scoring resumed on all channels. The test ran over because the feature store's warm replica needed a manual cache preload before latency returned to normal.

## Open gaps

1. The feature store cache preload is a manual step. Automating it is in the FY2027 plan.
2. The degraded scoring mode has been approved but a client-facing communication for held payments has not been exercised.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 and will include the degraded mode and a communications drill.
