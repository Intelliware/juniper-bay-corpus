---
title: "Lynx Gateway Disaster Recovery and Resilience Plan"
id: lynx-gateway-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-10-05
review: 2027-10-05
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Lynx Gateway."
systems: [lynx-gateway, current, anchor]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [lynx-gateway-system-overview, lynx-gateway-runbook, current-recovery-plan, anchor-recovery-plan]
---

# Lynx Gateway Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Lynx Gateway is recovered after the loss of its production environment or of a data centre or region. Lynx Gateway has two on-premises nodes, one per primary data centre; the plan covers node failure, loss of one data centre and loss of the participant network connection. It is a **confidential** document. Recovery objectives and test results are held here so that the *Lynx Gateway System Overview* and *Lynx Gateway Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Lynx Gateway RTO (recovery time objective) | 55 minutes |
| Lynx Gateway RPO (recovery point objective) | 10 seconds |

The Lynx Gateway RTO runs from the moment the incident manager declares a disaster to the point at which the Lynx session is re-established and high-value payments can be released again. The Lynx Gateway RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The gateway runs active and standby, one node in each primary data centre. The idempotent message store and session state replicate between the nodes, and the signing keys are held in hardware security modules at both sites under dual control. Failover to the standby node is a participant-session switch coordinated with the Payments Canada participant desk, because only one node may hold the session at a time. If the primary data centre is lost, Infrastructure and Cloud confirms the network path before the session switch begins.

## Dependencies

Lynx Gateway can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Hardware security modules and key custodians at the surviving site
- Tideline Network connection to Payments Canada (see the *Tideline Network Disaster Recovery and Resilience Plan*)
- Current for payment orchestration; the two plans are exercised together so the session is ready when Current resumes sending (see the *Current Disaster Recovery and Resilience Plan*)
- Anchor for the settlement posting at day end
- The Payments Canada participant desk for session coordination

## Recovery sequence

1. The incident manager declares the disaster and the Wires and High-Value Payments shift lead stops releases.
2. Infrastructure and Cloud confirms the network path from the surviving data centre to Payments Canada.
3. Application Engineering activates the standby node and the key custodians confirm the modules are online.
4. The Payments Canada participant desk is asked to move the session to the standby node.
5. Messages in doubt are checked against the participant view before Current is released to send.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 11 September 2026
- **Scope:** a session switch from the active node to the standby node in the second data centre during a Payments Canada test window, with test payments in both directions.
- **Result:** Lynx Gateway recovered in 62 minutes, over the objective (62 minutes against 55 minutes).
- **Observation:** The session switch itself was fast. The overrun came from waiting on a participant-desk callback that was not pre-arranged for the test window.

## Open gaps

1. The participant desk callback is made by phone and has no agreed response time. A standing arrangement is being negotiated.
2. Recovery with the primary data centre fully lost, including its modules, has been walked through on paper but not exercised.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 and will include the loss of the primary site's hardware security modules.
