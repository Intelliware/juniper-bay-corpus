---
title: "Lookout Disaster Recovery and Resilience Plan"
id: lookout-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Cyber Security"
version: "1.1"
effective: 2026-09-19
review: 2027-09-19
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Lookout."
systems: [lookout, helm-iam, service-desk]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [lookout-system-overview, lookout-runbook, helm-iam-recovery-plan, service-desk-recovery-plan]
---

# Lookout Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Lookout is recovered after the loss of its production environment or of a data centre or region. Lookout runs on the Drydock private cloud; the plan covers the collectors, the ingestion and index tiers, the correlation tier and the orchestration tier. It is a **confidential** document. Recovery objectives and test results are held here so that the *Lookout System Overview* and *Lookout Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Lookout RTO (recovery time objective) | 87 minutes |
| Lookout RPO (recovery point objective) | 56 seconds |

The Lookout RTO runs from the moment the incident manager declares a disaster to the point at which log collection and correlation are active again and the Security Operations Centre can triage alerts. The Lookout RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Collectors and the ingestion tier run at both data centres. The index tier is clustered across both, with replica shards at the second site, and a separate cold archive holds older data. If the index tier is lost, recovery starts with the collectors and the correlation tier so detection resumes on new events, and historic data is restored afterward. Buffering at the collectors absorbs the gap, so little new data is lost. Compensating controls apply during the outage, including manual reviews of privileged access and perimeter logs.

## Dependencies

Lookout can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud storage (see the *Drydock Disaster Recovery and Resilience Plan*)
- Tideline Network, because collectors forward over it
- Helm for analyst and administrator sign-on (see the *Helm Disaster Recovery and Resilience Plan*)
- Deckhand for incident ticketing
- Log sources that buffer events during an outage

## Recovery sequence

1. The incident manager declares the disaster and the Head of Cyber Security activates compensating controls.
2. Infrastructure and Cloud promotes the replica shards at the surviving site.
3. Cyber Security restarts the correlation tier and confirms detection rules are active.
4. Collectors replay buffered events and ingestion lag is cleared.
5. Analysts review the gap period with targeted searches once history is restored.

The technology owner, the Head of Cyber Security, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 2 May 2026
- **Scope:** a loss of the primary data centre's index nodes, with detection resumed at the second site and buffered events replayed.
- **Result:** Lookout recovered in 91 minutes, over the objective (91 minutes against 87 minutes).
- **Observation:** The index tier was restored more slowly than planned because shard reallocation was throttled by a default setting.

## Open gaps

1. Shard reallocation throttling is not tuned for failover; a configuration change is planned.
2. Several lower-priority log sources can't buffer events and lose data during an outage.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027 and will start from the tuned settings.
