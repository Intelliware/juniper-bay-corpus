---
title: "Bureau Gateway Disaster Recovery and Resilience Plan"
id: bureau-gateway-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "1.4"
effective: 2026-09-08
review: 2027-09-08
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Bureau Gateway."
systems: [bureau-gateway, pilot, fathom, verity, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [bureau-gateway-system-overview, bureau-gateway-runbook, pilot-recovery-plan, fathom-recovery-plan, verity-recovery-plan]
---

# Bureau Gateway Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how Bureau Gateway, the connectivity layer to the Canadian credit bureaus, is recovered after a disruption. Bureau Gateway sits in the path of every credit decision in Pilot, every identity check in Verity and the fraud scoring checks in Fathom that use bureau data. It is a **confidential** document; the *Bureau Gateway System Overview* and *Bureau Gateway Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Bureau Gateway RTO (recovery time objective) | 157 minutes |
| Bureau Gateway RPO (recovery point objective) | 21 minutes |

The RTO ends when credit reports can be requested again through the gateway. The RPO applies to the response cache and the request log; because bureau reports can be requested again, the loss of cache entries is accepted, and the request log is reconstructed from the audit store.

## Recovery design

Bureau Gateway is built in-house on Drydock as stateless services behind a load balancer, with a cache and a request audit store. The application runs in both primary data centres in an active/passive pattern; the passive site's configuration, certificates and bureau network allow-lists are maintained to match the active site. Each bureau has a dedicated connection and certificate pair per site, and the bureaus have registered both sites' addresses. A bureau-side outage is out of scope but is handled by the degraded-mode rules in Pilot.

## Dependencies

- Each credit bureau's service and its network connection to the bank's secondary site
- Certificate management and the bureau-issued credentials
- Pilot, Verity and Fathom as callers
- Drydock and Tideline Network at the secondary site

## Recovery sequence

1. The incident manager declares a disaster and tells the Pilot and Verity owners to switch to degraded mode where needed.
2. Infrastructure and Cloud activates the passive site and confirms network paths.
3. Application Engineering enables each bureau connection in turn and checks a test enquiry against each bureau.
4. Pilot and Verity resume live bureau calls and Retail Credit Risk Strategy releases the degraded-mode overrides.
5. The audit store is checked for completeness before the incident closes.

## Last recovery test

- **Date:** 13 June 2026
- **Scope:** switch of live enquiries to the passive site, with a test enquiry to each bureau.
- **Result:** recovery took 151 minutes, inside the objective (151 minutes against 157 minutes).
- **Observation:** one bureau needed a certificate refreshed on the passive site, which delayed that connection.

## Open gaps

1. Certificate expiry at the passive site is not yet monitored as it is at the active site.
2. The degraded-mode decision rules in Pilot have not been exercised alongside the gateway.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is scheduled for the first half of FY2027.
