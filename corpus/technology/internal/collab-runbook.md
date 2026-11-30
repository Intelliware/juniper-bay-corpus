---
title: "Crow's Nest Operations Runbook"
id: collab-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Infrastructure and Cloud"
version: "1.3"
effective: 2026-05-20
review: 2027-05-20
summary: "How to run Crow's Nest: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [collab, helm-iam, records, comms-surveillance, network]
policies: [incident-mgmt-standard, change-mgmt-standard, cloud-standard]
refers_to: [collab-recovery-plan]
related: [collab-system-overview, helm-iam-system-overview, comms-surveillance-system-overview, service-desk-system-overview, incident-mgmt-standard]
---

# Crow's Nest Operations Runbook

## Purpose and scope

This runbook is for the Infrastructure and Cloud collaboration team, the service desk and Cyber Security. It describes how Juniper Bay monitors and supports Crow's Nest, a provider-hosted service. Recovery objectives and test results are in the confidential *Crow's Nest Disaster Recovery and Resilience Plan*, not here. System context is in the *Crow's Nest System Overview*.

## Daily checks

Log in Deckhand before 07:30 Eastern.

1. Review the provider's service health dashboard and any advisories.
2. Check the dedicated connection and the internet fallback status on Tideline Network.
3. Confirm the mail security gateway queue is near zero and no mail is deferred.
4. Check the journal delivery to Earshot (counts for yesterday agree with the tenant's reported volume).
5. Review sign-in failure rates and conditional access blocks from Helm for unusual spikes.

## Schedule

All times Eastern.

| Time | Job or event |
|---|---|
| Continuous | Provider health polling and synthetic sign-in, mail flow and meeting probes |
| 01:00 | Retention and label policy sync |
| 03:00 | Guest account review |
| Monday | Weekly capacity and licence review |
| Monthly | Service review with the provider; roadmap review |
| Quarterly | External sharing and guest access recertification |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Synthetic mail flow failure | Probe mail not delivered within its window | Check gateway and provider health; tell the service desk |
| Sign-in failure spike | Failures above baseline | Check Helm federation; Cyber Security assesses for an attack |
| Journal delivery gap | Earshot count below tenant volume | Notify Compliance; it is a record-keeping risk |
| Dedicated connection down | Primary link fails | Confirm failover to the internet route and conditional access |
| Data loss prevention surge | Rules triggered above normal | Cyber Security reviews; no mass unblock |

## Common incidents

### Mail delays

**Symptom:** Users report slow or missing mail.

**Response:** Check the gateway queue and the provider health. If the provider is degraded, brief the service desk with a user message and do not restart the federation.

### Meetings fail to connect

**Symptom:** Calls drop or cannot start.

**Response:** Check the network path and media relay status; users can dial in as a fallback. A broad failure triggers the continuity channel for incident teams.

### Sign-in loop

**Symptom:** Users cannot complete sign-in after a Helm change.

**Response:** Roll back the last conditional access change after authorization of the on-call; the break-glass account set is used by Cyber Security only.

## Escalation

1. **Service desk** logs the incident and engages the collaboration on-call.
2. **Collaboration team** investigates and opens a provider ticket.
3. **Provider support** through the severity process in the service agreement.
4. **Incident manager** for priority 1 and 2 incidents; a widespread outage is priority 1 and invokes the continuity channel. The Head of Infrastructure and Cloud is the technology owner for the decision to invoke the recovery plan.

## Change windows

Tenant configuration changes use Sunday windows through the Change Advisory Board. Provider-driven feature changes are staged by pilot groups. Emergency security changes, such as blocking a malicious sender, are made immediately by Cyber Security and reviewed afterward.
