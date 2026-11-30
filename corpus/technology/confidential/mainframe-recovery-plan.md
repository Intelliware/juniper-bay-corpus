---
title: "Bedrock Disaster Recovery and Resilience Plan"
id: mainframe-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Infrastructure and Cloud"
version: "2.2"
effective: 2026-07-04
review: 2027-07-04
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Bedrock."
systems: [mainframe, tidewater, keelson, mooring-servicing]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [mainframe-system-overview, mainframe-runbook, tidewater-recovery-plan, keelson-recovery-plan, mooring-servicing-recovery-plan]
---

# Bedrock Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Bedrock is recovered after the loss of its production environment or of a data centre or region. Bedrock spans both primary data centres; the plan covers a site switch of the production partitions, loss of the storage array and loss of the coupling facility. It is a **confidential** document. Recovery objectives and test results are held here so that the *Bedrock System Overview* and *Bedrock Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Bedrock RTO (recovery time objective) | 64 minutes |
| Bedrock RPO (recovery point objective) | 16 seconds |

The Bedrock RTO runs from the moment the incident manager declares a disaster to the point at which the production partitions are running at the surviving site and the hosted application owners can begin their own recovery. The Bedrock RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The two sites form a coupled pair with storage mirrored between them. The standby logical partitions at the second site are kept at the production release and the workload scheduler's state is replicated. Switching sites is a planned procedure: confirm the mirror state, quiesce the batch at the first site if it is still alive, activate the standby partitions and start the transaction regions in the order the application owners agreed. After the switch the batch scheduler is released from its last checkpoint.

## Dependencies

Bedrock can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Mirrored storage and the coupling between the sites
- Tideline Network links between the data centres (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Power and cooling at the surviving site
- Helm for session-based privileged access, or the break-glass route
- Slipway and Causeway routes, which are repointed afterward

## Recovery sequence

1. The incident manager declares a site disaster and authorizes the site switch.
2. Mainframe operations confirms the mirror state and fences the failed site.
3. The standby partitions are activated at the surviving site.
4. Transaction regions are started in the order set with Tidewater, Keelson and Mooring Servicing owners.
5. The batch scheduler is released from its last checkpoint and control totals are checked.

The technology owner, the Head of Infrastructure and Cloud, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 16 January 2026
- **Scope:** a planned site switch of production partitions from the primary data centre to the second, with the nightly batch replayed from the last checkpoint.
- **Result:** Bedrock recovered in 70 minutes, over the objective (70 minutes against 64 minutes).
- **Observation:** The partitions came up inside the plan, but the sequence ran slightly over the objective because the order of region start-up was adjusted during the exercise after a dependency was found.

## Open gaps

1. A dependency between two transaction regions was not in the written start-up order; the order has been corrected and must be retested.
2. Loss of the coupling facility together with a storage array fault is not covered by an exercise.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 and will use the corrected start-up order.
