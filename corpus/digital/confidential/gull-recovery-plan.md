---
title: "Gull Disaster Recovery and Resilience Plan"
id: gull-recovery-plan
division: digital
classification: confidential:digital
doc_type: recovery-plan
owner: "Head of Mobile Banking"
version: "2.1"
effective: 2026-02-09
review: 2027-02-09
summary: "Recovery objectives, regional failover design, dependencies, last test result and open gaps for the Gull mobile app platform."
systems: [gull]
policies: [bcm-standard, operational-resilience-framework]
related: [gull-system-overview, gull-runbook, api-gateway-recovery-plan, mobile-app-platform-rebuild-status-report, tidewater-recovery-plan]
---

# Gull Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how the Gull mobile app platform is recovered after the loss of a cloud region, a data centre dependency or the production environment. Gull is the Juniper Bay mobile app for iOS and Android. This plan covers the backend-for-frontend services, the session and configuration services, the feature-flag service and the content delivery configuration that the apps call. It does not cover the app binaries held by the app stores, which are re-released rather than recovered.

It is a **confidential** document. The recovery figures are held here so that the *Gull System Overview* and the *Gull Operations Runbook* can stay at internal classification. The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*, and supports the bank's obligations under OSFI Guideline B-13.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Gull RTO (recovery time objective) | 54 minutes |
| Gull RPO (recovery point objective) | 17 seconds |
| Minimum service during recovery | Login, balances, transaction history and bill payments restored first |

The RTO runs from the moment the incident manager declares a disaster to the point at which clients can log in and view balances. The RPO applies to client preferences, device registrations and in-flight session state.

## Recovery design

Gull runs active-active across the two Canadian regions of the public cloud provider, managed through the Skyward landing zone. Under normal conditions traffic splits roughly evenly. If one region fails, the traffic manager drains it and the surviving region scales out to carry full load; the scale-out policy was sized to carry 100 percent of peak payday load in a single region. Device registration and preference data is replicated synchronously between regions. Release artifacts are held in the Shipwright registry, replicated to both regions.

## Dependencies

Gull can only be recovered as fast as the services it depends on:

- Causeway API gateway, which has its own recovery plan (*Causeway Disaster Recovery and Resilience Plan*)
- Mooring for login and multi-factor authentication
- Tidewater, through Causeway and Slipway, for balances and transaction history
- Signal Flag for push alerts and Wavelength for personalized content, both of which degrade gracefully and are restored after core banking functions

## Recovery sequence

1. The incident manager declares a regional disaster and authorizes failover.
2. Infrastructure and Cloud drains the failed region at the traffic manager.
3. The Head of Mobile Banking confirms the surviving region has scaled out and that the feature-flag service is serving the last known good configuration.
4. Mobile Banking switches non-essential features (Spend Insights refresh, personalized banners) off through feature flags.
5. Operations runs the synthetic login, balance and bill payment checks.
6. The service desk announces restoration and the app status banner is cleared.

## Last recovery test

On 12 September 2026 the team failed over from the primary region to the second region with production-like load. Recovery took 48 minutes, inside the objective (48 minutes against 54 minutes). Login, balances and bill payments were restored well inside the objective; the remaining time was spent waiting for the feature-flag service cache to warm.

## Open gaps

| Gap | Owner | Due |
|---|---|---|
| Feature-flag cache warming adds avoidable minutes; pre-warm the standby region | Head of Mobile Banking | 2026-12-18 |
| Test excluded a simultaneous Mooring degradation | Head of Infrastructure and Cloud | 2027-02-26 |
| Document the manual override for the app status banner | Head of Mobile Banking | 2026-12-04 |

Findings feed the *Mobile App Platform Rebuild* programme, whose target architecture is designed to remove the cache dependency.
