---
title: "Slipway Disaster Recovery and Resilience Plan"
id: esb-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Enterprise Architecture"
version: "1.2"
effective: 2026-05-14
review: 2027-05-14
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Slipway."
systems: [esb, tidewater, current, api-gateway, tributary]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [esb-system-overview, esb-runbook, tidewater-recovery-plan, current-recovery-plan, api-gateway-recovery-plan]
---

# Slipway Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Slipway is recovered after the loss of its production environment or of a data centre or region. Slipway runs on the Drydock private cloud across both primary data centres; the plan covers the messaging tier, the event streaming tier and the management tier. It is a **confidential** document. Recovery objectives and test results are held here so that the *Slipway System Overview* and *Slipway Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Slipway RTO (recovery time objective) | 51 minutes |
| Slipway RPO (recovery point objective) | 24 seconds |

The Slipway RTO runs from the moment the incident manager declares a disaster to the point at which core systems can again publish and consume events and request-reply routing is working. The Slipway RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The messaging and event tiers run as clusters stretched across both data centres, with topic replicas at both sites so that loss of one site leaves a complete copy of every topic. Configuration and the interface catalogue are held in a replicated repository. Recovery actions are to restore quorum at the surviving site, confirm replica leadership and then restart the consumer groups that did not resume cleanly.

## Dependencies

Slipway can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud and Tideline Network between the data centres (see the *Drydock Disaster Recovery and Resilience Plan*)
- Helm for privileged access
- The consumer systems themselves, whose offsets are restored from Slipway
- Causeway API gateway, which routes channel calls to Slipway
- Tributary for event archives

## Recovery sequence

1. The incident manager declares the disaster and sets the order for core system recovery.
2. Infrastructure and Cloud confirms the cluster quorum at the surviving site.
3. Application Engineering confirms replica leadership and the health of each topic.
4. Consumer groups are restarted in dependency order, starting with Tidewater and Current feeds.
5. Dead-letter queues are reviewed for messages that arrived during the switch.

The technology owner, the Head of Enterprise Architecture, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 19 September 2026
- **Scope:** a loss of the primary data centre's brokers with all topics served from the second site and consumers restarted.
- **Result:** Slipway recovered in 50 minutes, inside the objective (50 minutes against 51 minutes).
- **Observation:** The cluster held quorum and every topic remained complete. Several consumers needed a manual restart because they held stale connections to the failed brokers.

## Open gaps

1. Consumers should reconnect on their own; four applications still need a manual restart and are being fixed.
2. Full overnight volume through a single site has been modelled but not run.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 with the remaining consumers fixed.
