---
title: "Helm Disaster Recovery and Resilience Plan"
id: helm-iam-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Cyber Security"
version: "1.0"
effective: 2026-05-24
review: 2027-05-24
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Helm."
systems: [helm-iam, crewlist, service-desk]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [helm-iam-system-overview, helm-iam-runbook, service-desk-recovery-plan]
---

# Helm Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Helm is recovered after the loss of its production environment or of a data centre or region. Helm runs on the Drydock private cloud; the plan covers the sign-on tier, the governance database and the privileged access vault. It is a **confidential** document. Recovery objectives and test results are held here so that the *Helm System Overview* and *Helm Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Helm RTO (recovery time objective) | 104 minutes |
| Helm RPO (recovery point objective) | 40 seconds |

The Helm RTO runs from the moment the incident manager declares a disaster to the point at which employees can sign in to applications and privileged access is again available through the vault. The Helm RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The sign-on tier runs in both data centres at once. The governance database and the vault replicate synchronously and the vault's master key is split among custodians in a quorum arrangement. A break-glass procedure gives the incident manager and Cyber Security dual-controlled access to the infrastructure without Helm, using sealed credentials stored under physical control. This break-glass route is how the recovery of Helm and other systems can start when Helm itself is unavailable.

## Dependencies

Helm can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud and its network (see the *Drydock Disaster Recovery and Resilience Plan*)
- Sealed break-glass credentials and the key custodians
- Crewlist for identity data
- Deckhand for request fulfilment
- Lookout for session logging

## Recovery sequence

1. The incident manager declares the disaster and Cyber Security confirms break-glass access for the recovery teams.
2. Infrastructure and Cloud removes the failed site from the load balancer and promotes the surviving database replica.
3. Cyber Security starts the vault with the key custodians present.
4. The sign-on tier is confirmed healthy and sign-on rates are watched.
5. Break-glass use during the incident is reviewed and the credentials are resealed.

The technology owner, the Head of Cyber Security, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 6 June 2026
- **Scope:** a loss of the primary data centre with the sign-on tier served from the second, and a vault start that required custodian quorum.
- **Result:** Helm recovered in 99 minutes, inside the objective (99 minutes against 104 minutes).
- **Observation:** The sign-on tier recovered easily. Vault start took the largest share of time as two custodians were needed in person.

## Open gaps

1. Custodian availability out of hours depends on travel time; a remote-quorum method is being assessed.
2. Break-glass credentials have not been rotated since the last exercise.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 and will trial the remote-quorum method.
