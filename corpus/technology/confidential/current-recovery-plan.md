---
title: "Current Disaster Recovery and Resilience Plan"
id: current-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-05-03
review: 2027-05-03
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Current."
systems: [current, lynx-gateway, rtr-gateway, acss-gateway, swift-gateway, beacon, breakwater, tidewater, portside]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [current-system-overview, current-runbook, lynx-gateway-recovery-plan, rtr-gateway-recovery-plan, acss-gateway-recovery-plan]
---

# Current Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Current is recovered after the loss of its production environment or of a data centre or region. Current is the hub through which every payment rail is orchestrated; the plan covers the message engine, its queues and the routing and settlement data. It is a **confidential** document. Recovery objectives and test results are held here so that the *Current System Overview* and *Current Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Current RTO (recovery time objective) | 75 minutes |
| Current RPO (recovery point objective) | 9 seconds |

The Current RTO runs from the moment the incident manager declares a disaster to the point at which the hub accepts, routes and posts new payments across all four rails. The Current RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Current runs on the Drydock private cloud in the two primary data centres as an active and standby pair. Message queues and the routing database are replicated synchronously within the metro pair and the standby pool is kept at the production release. Failover is a controlled site switch run by Infrastructure and Cloud with Application Engineering and Payments Operations. Gateways are repointed to the surviving site before inbound traffic is released, so no rail receives instructions before the hub can reconcile them.

## Dependencies

Current can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud and its storage replication (see the *Drydock Disaster Recovery and Resilience Plan*)
- The four rail gateways, each recovered under its own plan, starting with the *Lynx Gateway Disaster Recovery and Resilience Plan*
- Beacon and Breakwater, because a payment can't be released unscreened
- Tidewater for funds checks and posting
- Tideline Network links between the two data centres and to Payments Canada

## Recovery sequence

1. The incident manager declares a site disaster and authorizes the site switch.
2. Infrastructure and Cloud promotes the standby message queues and routing database at the surviving site.
3. Application Engineering starts the dispatcher pools and checks that in-flight payment states match the last replicated checkpoint.
4. Gateways are repointed one rail at a time, Lynx first, then Real-Time Rail, ACSS and SWIFT, and each owner confirms connectivity.
5. Payments Operations releases held queues and runs a reconciliation against each rail and Tidewater.

The technology owner, the Head of Application Engineering, leads the recovery. The President, Juniper Bay Payments is informed at declaration and at restoration, and Payments Operations notifies affected clients using the approved templates.

## Last recovery test

- **Date:** 20 June 2026
- **Scope:** a controlled site switch of the production hub from the primary data centre to the second primary data centre, with synthetic payments on all four rails in a rail test window.
- **Result:** Current recovered in 63 minutes, inside the objective (63 minutes against 75 minutes).
- **Observation:** Routing resumed inside the objective. The reconciliation of in-flight items took longer than planned because the duplicate-message guard had to be reset by hand at the new site.

## Open gaps

1. The duplicate-message guard's state is not replicated, so it is reset manually after failover. A replicated guard is in the FY2027 plan.
2. Full-volume end-of-month EFT processing has not been exercised at the surviving site.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is planned for the first half of FY2027 and will include an end-of-month volume profile.
