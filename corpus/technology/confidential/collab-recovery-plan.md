---
title: "Crow's Nest Disaster Recovery and Resilience Plan"
id: collab-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Infrastructure and Cloud"
version: "1.5"
effective: 2026-09-15
review: 2027-09-15
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Crow's Nest."
systems: [collab, helm-iam, records, comms-surveillance, network]
policies: [bcm-standard, operational-resilience-framework]
related: [collab-system-overview, collab-runbook, helm-iam-recovery-plan, network-recovery-plan, comms-surveillance-system-overview]
---

# Crow's Nest Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how the workforce can keep working if Crow's Nest, the collaboration suite for email, chat, meetings and file sharing, is disrupted. Crow's Nest is delivered as software-as-a-service by a provider, so most of the service's resilience belongs to the provider; this plan covers the parts Juniper Bay controls: identity, mail routing, the continuity channel and the order in which services are restored. The plan is **confidential**; the *Crow's Nest System Overview* and *Crow's Nest Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Crow's Nest RTO (recovery time objective) | 181 minutes |
| Crow's Nest RPO (recovery point objective) | 13 minutes |

The RTO covers the restoration of email and chat for staff in critical business functions after a service-wide provider outage or a failure of the Juniper Bay connection to the provider. The RPO applies to the mail archive journal copy that Juniper Bay keeps for supervision.

## Recovery design

The provider operates the service across several regions in Canada. Juniper Bay's controls are:

- Identity: Helm federation to the provider, with a break-glass administrator account set held offline.
- Mail routing: inbound mail is received first by the bank's mail security gateway, which can queue mail for several days if the provider is unavailable.
- A continuity channel: a separate alerting and messaging service for incident managers and critical staff, independent of Crow's Nest.
- Journalling: a copy of all in-scope messages is delivered to Earshot, and the compliance archive in Archive Bay is separate from the provider's store.

## Dependencies

- Helm for single sign-on
- Tideline Network internet edge and the dedicated provider connection
- The provider's regional failover
- Earshot, as the recipient of the journal copy
- The mail security gateway

## Recovery sequence

1. The incident manager declares a disaster after the provider confirms a service-wide impact or the dedicated connection is lost.
2. Communications switch to the continuity channel for the incident management team and critical functions.
3. Infrastructure and Cloud restores the connection path, or fails over to the internet route with conditional access controls.
4. The provider's recovery is tracked; the mail gateway releases queued mail once the service is confirmed healthy.
5. Compliance verifies the journal in Earshot is complete for the outage period.

## Last recovery test

- **Date:** 6 June 2026
- **Scope:** loss of the dedicated provider connection, with failover to the internet route, and an exercise of the continuity channel.
- **Result:** recovery took 177 minutes, inside the objective (177 minutes against 181 minutes).
- **Observation:** mail queued correctly, but the continuity channel contact list was missing a number of new critical staff.

## Open gaps

1. The continuity channel contact list is being synchronised with Crewlist.
2. Break-glass account credentials have not been rotated since the last exercise and the rotation is scheduled.
3. Meeting continuity for the Board and its committees has not been exercised.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is scheduled for the second half of FY2027.
