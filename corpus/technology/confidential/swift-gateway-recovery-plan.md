---
title: "SWIFT Gateway Disaster Recovery and Resilience Plan"
id: swift-gateway-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Infrastructure and Cloud"
version: "3.0"
effective: 2026-09-21
review: 2027-09-21
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for SWIFT Gateway."
systems: [swift-gateway, current, tradewind, clearpoint]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [swift-gateway-system-overview, swift-gateway-runbook, current-recovery-plan, tradewind-recovery-plan, clearpoint-recovery-plan]
---

# SWIFT Gateway Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how SWIFT Gateway is recovered after the loss of its production environment or of a data centre or region. SWIFT Gateway lives in a segregated secure zone in both primary data centres; the plan covers loss of the primary zone, an appliance failure and loss of the network access link. It is a **confidential** document. Recovery objectives and test results are held here so that the *SWIFT Gateway System Overview* and *SWIFT Gateway Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| SWIFT Gateway RTO (recovery time objective) | 123 minutes |
| SWIFT Gateway RPO (recovery point objective) | 32 seconds |

The SWIFT Gateway RTO runs from the moment the incident manager declares a disaster to the point at which international messages can be sent and received again through the surviving secure zone. The SWIFT Gateway RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The secure zone is built twice, once in each primary data centre, each with its own interface appliances, hardware security modules and message database. The databases replicate and the secondary zone is hot but connected to the network only at failover. Failover is a controlled switch coordinated with Infrastructure and Cloud and the key custodians, because the zone's segregation rules apply at the recovery site just as in production.

## Dependencies

SWIFT Gateway can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Secure zone appliances and hardware security modules at the surviving site
- Tideline Network link to the network access provider (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Current for payment orchestration (see the *Current Disaster Recovery and Resilience Plan*)
- Key custodians, who must attend in person or through the approved remote method
- Helm privileged access for the recovery team

## Recovery sequence

1. The incident manager declares the disaster and notifies Wires and High-Value Payments and Trade Finance operations.
2. Infrastructure and Cloud enables the secondary zone's network connection.
3. Key custodians load the signing keys under dual control.
4. Application Engineering starts the message services and checks the last acknowledged sequence numbers.
5. Messages in doubt are reconciled with correspondents before outbound traffic is released.

The technology owner, the Head of Infrastructure and Cloud, leads the recovery. The Chief Information Security Officer's delegate is informed at declaration because the secure zone is in scope of the security programme.

## Last recovery test

- **Date:** 25 July 2026
- **Scope:** a switch of live traffic from the primary secure zone to the secondary zone, with test messages exchanged with a correspondent and the key custodians present.
- **Result:** SWIFT Gateway recovered in 118 minutes, inside the objective (118 minutes against 123 minutes).
- **Observation:** The recovered zone passed the connectivity checks. The extra time was spent verifying the last acknowledged sequence numbers with the network's service bureau.

## Open gaps

1. Remote attendance of the key custodians depends on an approved method that has not been exercised in a real incident.
2. Loss of both secure zones is not covered; the response relies on the network's service bureau interim connection, which is untested.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is planned for the second half of FY2027 and will include a custodian-remote scenario.
