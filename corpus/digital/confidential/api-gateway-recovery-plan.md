---
title: "Causeway Disaster Recovery and Resilience Plan"
id: api-gateway-recovery-plan
division: digital
classification: confidential:digital
doc_type: recovery-plan
owner: "Head of Enterprise Architecture"
version: "1.4"
effective: 2026-02-23
review: 2027-02-23
summary: "Recovery objectives, multi-region failover design, dependencies, last test result and open gaps for the Causeway API gateway."
systems: [api-gateway]
policies: [bcm-standard, operational-resilience-framework]
related: [api-gateway-system-overview, api-gateway-runbook, gull-recovery-plan, webbank-recovery-plan, open-banking-recovery-plan]
---

# Causeway Disaster Recovery and Resilience Plan

## Purpose and scope

Causeway is the enterprise API gateway that every Juniper Bay digital channel, partner and open banking call passes through. If Causeway is down, Gull, Shorefront and Openwater are down with it, so its recovery objectives are the tightest in the Digital Banking portfolio. This **confidential** plan covers the gateway runtime, the policy and routing configuration store, the developer portal and the certificate and key material used by the gateway. It is held under the *Business Continuity and Disaster Recovery Standard*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Causeway RTO (recovery time objective) | 41 minutes |
| Causeway RPO (recovery point objective) | 11 seconds |

Because the gateway holds configuration rather than client transactions, the RPO describes the maximum loss of policy and routing changes made through the deployment pipeline.

## Recovery design

Causeway is a vendor package run on the public cloud provider's Kubernetes platform in two Canadian regions, both serving traffic. Configuration is stored in Git in the Shipwright platform and promoted to both regions by the pipeline, so the stored state is reproducible. Rate limits, quotas and routing for each upstream (Tidewater through Slipway, Mooring, Openwater services) are declared as code. Runtime counters for rate limiting are local to a region and rebuilt after failover.

Loss of one region halves capacity. The gateway is sized so that one region carries 100 percent of the normal weekday peak but only about 70 percent of a payday peak; the plan therefore sheds low-priority traffic first (Wavelength content calls, Spend Insights refresh) through priority policies.

## Dependencies

- Skyward cloud landing zone, networking and Kubernetes clusters
- Mooring for token validation and Slipway for mainframe-bound calls
- Shipwright for configuration promotion; if Shipwright is unavailable, a break-glass procedure applies configuration from a signed bundle
- Certificate and key management under the *Cryptography and Key Management Standard*

## Recovery sequence

1. The incident manager declares the disaster and the Head of Enterprise Architecture is paged.
2. The failed region is removed from the global load balancer.
3. Capacity in the surviving region is raised and priority shedding policies are enabled.
4. Gateway health is verified with synthetic calls from each channel.
5. Channel owners confirm that Gull, Shorefront and Openwater have recovered.

## Last recovery test

On 18 July 2026 the team removed one region under simulated weekday load. Recovery took 39 minutes, inside the objective (39 minutes against 41 minutes). Priority shedding behaved as designed.

## Open gaps

| Gap | Owner | Due |
|---|---|---|
| The break-glass signed bundle was last refreshed 140 days before the test; automate refresh | Head of Enterprise Architecture | 2026-12-15 |
| Payday-peak capacity in a single region is below 100 percent | Head of Enterprise Architecture | 2027-03-31 |
