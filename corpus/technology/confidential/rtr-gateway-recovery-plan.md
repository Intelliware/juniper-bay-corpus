---
title: "RTR Gateway Disaster Recovery and Resilience Plan"
id: rtr-gateway-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "4.0"
effective: 2026-04-03
review: 2027-04-03
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for RTR Gateway."
systems: [rtr-gateway, current, beacon]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [rtr-gateway-system-overview, rtr-gateway-runbook, current-recovery-plan, beacon-recovery-plan]
---

# RTR Gateway Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how RTR Gateway is recovered after the loss of its production environment or of a data centre or region. RTR Gateway runs active in both data centres; the plan covers loss of one data centre, loss of the stateful tier and loss of the participant connection. It is a **confidential** document. Recovery objectives and test results are held here so that the *RTR Gateway System Overview* and *RTR Gateway Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| RTR Gateway RTO (recovery time objective) | 31 minutes |
| RTR Gateway RPO (recovery point objective) | 22 seconds |

The RTR Gateway RTO runs from the moment the incident manager declares a disaster to the point at which the gateway is again answering all real-time messages within the rail's time budget. The RTR Gateway RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

Message services run in both primary data centres behind a load balancer, so loss of a data centre removes half the capacity rather than the service. Capacity at one site is sized for the peak day. The stateful tier replicates between sites and a promotion of the surviving replica is the main recovery action. The participant session is held from both sites. Real-time payment limits are lowered under the *Payments Risk Policy* while one site carries the full load.

## Dependencies

RTR Gateway can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud and its network fabric (see the *Drydock Disaster Recovery and Resilience Plan*)
- Beacon for real-time scoring, whose degraded scoring mode applies until its own recovery completes (see the *Beacon Disaster Recovery and Resilience Plan*)
- Current for posting and orchestration, recovered alongside the gateway
- Tideline Network links to Payments Canada
- The Treasury Operations prefunding arrangement

## Recovery sequence

1. The incident manager declares the incident and the Head of Real-Time Payments lowers rail limits per the Payments Risk Policy.
2. Infrastructure and Cloud removes the failed site from the load balancer.
3. Application Engineering promotes the surviving replica of the stateful tier if it was the failed one.
4. The participant session at the surviving site is confirmed with the Payments Canada participant desk.
5. Reject rates and response times are watched for 30 minutes before limits are restored.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 29 May 2026
- **Scope:** a simulated loss of the primary data centre during a low-traffic Friday window, with the second data centre carrying all production traffic.
- **Result:** RTR Gateway recovered in 29 minutes, inside the objective (29 minutes against 31 minutes).
- **Observation:** The service held through the exercise and the response-time budget was never breached. The reported recovery time reflects the time to promote the stateful tier replica and clear a stale load-balancer health check.

## Open gaps

1. The stateful tier is promoted by script run from the incident bridge; promotion should be automatic and is planned for FY2027.
2. A simultaneous loss of the second data centre's uplink and Beacon scoring has not been exercised.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 and will pair the gateway with a Beacon degradation.
