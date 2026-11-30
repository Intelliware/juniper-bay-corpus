---
title: "Clearpoint Disaster Recovery and Resilience Plan"
id: clearpoint-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Operations Centres"
version: "2.2"
effective: 2026-08-31
review: 2027-08-31
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Clearpoint."
systems: [clearpoint, crestline, equities-oms, custody-hub, swift-gateway, anchor, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [clearpoint-system-overview, clearpoint-runbook, custody-hub-recovery-plan, swift-gateway-recovery-plan, crestline-recovery-plan]
---

# Clearpoint Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Clearpoint, the post-trade processing platform for Capital Markets, is recovered after the loss of its production environment or a data centre. Clearpoint produces confirmations, matches and instructs settlement, and reconciles positions, so a prolonged outage creates settlement fails, buy-in risk and reconciliation backlogs. The plan is **confidential**; the *Clearpoint System Overview* and *Clearpoint Operations Runbook* are internal and point to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Clearpoint RTO (recovery time objective) | 67 minutes |
| Clearpoint RPO (recovery point objective) | 28 seconds |

The RTO ends when confirmations and settlement instructions are flowing and the operations team can work the break queues. The RPO is measured on the instruction and match store; unmatched messages inside the window are resent by the counterparties' sessions or regenerated from Crestline and Spinnaker.

## Recovery design

Clearpoint is a vendor package on Drydock. The match and instruction database is replicated synchronously within the primary site and asynchronously to the secondary data centre. Message adapters to SWIFT Gateway and Custody Hub are installed at both sites and kept inactive at the secondary. Failover promotes the replica, activates the adapters and replays the outbound message queue from the last acknowledged sequence.

## Dependencies

- Drydock and Tideline Network at the secondary data centre
- SWIFT Gateway for settlement and confirmation messages
- Custody Hub for custody instructions and securities positions
- Crestline and Spinnaker for the trade feeds
- Anchor for accounting entries
- The vendor's engineering support under the support agreement

## Recovery sequence

1. The incident manager declares a disaster; the Head of Operations Centres informs Capital Markets Middle Office.
2. Infrastructure and Cloud promotes the database replica.
3. Application Engineering activates the adapters and replays the outbound queue.
4. Securities Operations checks the instruction counts per settlement system against Crestline and Spinnaker.
5. Operations prioritises same-day settlement items before clearing the break backlog.

## Last recovery test

- **Date:** 7 May 2026
- **Scope:** failover to the secondary site on a settlement day with simulated trade volume.
- **Result:** recovery took 71 minutes, over the objective (71 minutes against 67 minutes).
- **Observation:** the replay of the outbound queue ran slowly because of a duplicate check that rescanned the full day's instructions.

## Open gaps

1. The duplicate check is being changed to scan only from the last acknowledged sequence.
2. Contact lists for the settlement agents are not part of the failover pack.
3. Fax and manual settlement contingencies have not been refreshed since the last vendor upgrade.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. A re-test is planned for the second half of FY2027.
