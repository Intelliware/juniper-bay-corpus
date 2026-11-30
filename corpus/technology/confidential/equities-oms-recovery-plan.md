---
title: "Spinnaker Disaster Recovery and Resilience Plan"
id: equities-oms-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-08-10
review: 2027-08-10
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Spinnaker."
systems: [equities-oms, market-data-hub, clearpoint, meridian-risk, controlroom, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [equities-oms-system-overview, equities-oms-runbook, market-data-hub-recovery-plan, clearpoint-recovery-plan, controlroom-recovery-plan]
---

# Spinnaker Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how Spinnaker, the equities order and execution management system, is recovered after loss of the production environment or a data centre. Spinnaker routes client and house orders to the exchanges, alternative trading systems and algorithmic engines, so downtime directly affects clients and market-integrity obligations. This plan is **confidential**; the *Spinnaker System Overview* and *Spinnaker Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Spinnaker RTO (recovery time objective) | 58 minutes |
| Spinnaker RPO (recovery point objective) | 14 seconds |

The RTO ends when the desk can enter and route new orders and see the working state of orders that were live at the failure. The RPO is the maximum period of order events that could need to be rebuilt from exchange drop-copy rather than from Spinnaker's own journal.

## Recovery design

Spinnaker is a vendor package on Drydock. The order database is replicated to the secondary data centre; the FIX session engines are active in the primary and cold-configured in the secondary, with sequence numbers shipped continuously so sessions can be resumed rather than reset. Exchange connections run over Tideline Network lines pre-provisioned at both sites. After failover, working orders are reconstructed by comparing the journal with exchange drop-copy.

## Dependencies

- Ticker, for real-time quotes and the smart order router's market view
- Clearpoint for allocations and settlement
- Meridian for pre-trade and intraday limit checks
- Watchkeeper for restricted-list and pre-clearance checks
- Helm for trader authentication
- Exchange and venue connectivity, whose own contingency arrangements are outside this plan

## Recovery sequence

1. The incident manager declares a disaster; the equities desk head instructs traders to stop entering orders.
2. Application Engineering cancels or confirms working orders with each venue by phone where sessions are down, following the desk's market-contingency list.
3. Infrastructure and Cloud promotes the database and starts FIX engines at the secondary site.
4. FIX sessions are resumed with the venues, and the order book is rebuilt from the journal and drop-copy.
5. The desk validates the order book against venue confirmations before releasing client flow.

## Last recovery test

- **Date:** 9 August 2026
- **Scope:** weekend failover to the secondary site with test sessions at the venues' certification environments and a replay of a live trading day.
- **Result:** recovery took 49 minutes, inside the objective (49 minutes against 58 minutes).
- **Observation:** sequence-number resumption worked for all but one venue, which needed a manual session reset.

## Open gaps

1. One alternative trading venue needs a manual reset after failover; its contingency procedure is being agreed.
2. The algorithmic trading engines have not been included in the exercise.
3. The communication tree for venue calls is out of date after two desk moves.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is planned for the second quarter of FY2027.
