---
title: "Mooring Disaster Recovery and Resilience Plan"
id: mooring-idp-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Cyber Security"
version: "4.0"
effective: 2026-02-02
review: 2027-02-02
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Mooring."
systems: [mooring-idp, gull, webbank, portside, chorus, open-banking]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [mooring-idp-system-overview, mooring-idp-runbook, gull-recovery-plan, webbank-recovery-plan, portside-recovery-plan]
---

# Mooring Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Mooring is recovered after the loss of its production environment or of a data centre or region. Mooring runs as an active cluster across both primary data centres; the plan covers loss of a data centre, loss of the directory tier and loss of the passcode delivery provider. It is a **confidential** document. Recovery objectives and test results are held here so that the *Mooring System Overview* and *Mooring Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Mooring RTO (recovery time objective) | 45 minutes |
| Mooring RPO (recovery point objective) | 18 seconds |

The Mooring RTO runs from the moment the incident manager declares a disaster to the point at which clients can again log in and sessions are being issued across all channels. The Mooring RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Both sites serve logins at once and each is sized to carry the full peak. The directory tier replicates synchronously and the session store replicates continuously, so active sessions survive a site loss with at most a re-authentication prompt for a few seconds' worth of sessions. Recovery actions are therefore to drain the failed site, confirm the surviving capacity and re-bind the delivery provider if needed. The approved fallback for contact-centre authentication is applied while the platform recovers.

## Dependencies

Mooring can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud and Tideline Network (see the *Drydock Disaster Recovery and Resilience Plan* and the *Tideline Network Disaster Recovery and Resilience Plan*)
- The passcode and push delivery providers
- Helm for privileged access to the cluster
- Signing keys held under key custodians
- Lookout for authentication log visibility

## Recovery sequence

1. The incident manager declares the disaster and the Chief Digital Officer's delegate approves channel messaging.
2. Infrastructure and Cloud drains the failed site from the load balancer.
3. Cyber Security confirms directory replication state and promotes the surviving replica if needed.
4. The delivery provider connection is re-bound from the surviving site.
5. Login success and token latency are watched for 30 minutes before the incident is downgraded.

The technology owner, the Head of Cyber Security, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 15 May 2026
- **Scope:** a simulated loss of the primary data centre during a low-traffic window, with all logins served from the second site.
- **Result:** Mooring recovered in 33 minutes, inside the objective (33 minutes against 45 minutes).
- **Observation:** Logins continued with a brief spike in re-authentication prompts. The delivery provider re-binding took longer than expected because it needed an IP allow-list change.

## Open gaps

1. The delivery provider's allow-list is changed on request; the provider has been asked to accept both sites in advance.
2. Loss of the directory tier at both sites is not exercised and relies on the backup restore, which is slow.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027 and will include the directory restore path.
