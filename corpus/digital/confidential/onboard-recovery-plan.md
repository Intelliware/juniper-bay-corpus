---
title: "Gangway Disaster Recovery and Resilience Plan"
id: onboard-recovery-plan
division: digital
classification: confidential:digital
doc_type: recovery-plan
owner: "Head of Digital Onboarding and Identity"
version: "1.5"
effective: 2026-03-30
review: 2027-03-30
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for the Gangway digital account opening platform."
systems: [onboard]
policies: [bcm-standard, operational-resilience-framework]
related: [onboard-system-overview, onboard-runbook, verity-recovery-plan, kyc-hub-recovery-plan, tidewater-recovery-plan]
---

# Gangway Disaster Recovery and Resilience Plan

## Purpose and scope

This plan covers the recovery of Gangway, the digital account opening platform used for chequing, savings, cards and the newcomer package. It covers the application flow service, the application state store, the document upload store and the orchestration layer that calls Verity, Mariner KYC, Pilot and Tidewater. It is a **confidential** document held under the *Business Continuity and Disaster Recovery Standard*, so that the *Gangway System Overview* and *Gangway Operations Runbook* can stay internal.

Gangway is a **resilience tier 2** system. A client who cannot open an account online can use a branch or the contact centre, and unfinished applications are saved so that they can be resumed.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Gangway RTO (recovery time objective) | 206 minutes |
| Gangway RPO (recovery point objective) | 9 minutes |

The RPO is the maximum window of in-progress application data that may need to be re-entered by clients. Submitted applications are written to Mariner KYC and Tidewater before a client sees a confirmation, so no completed account is lost.

## Recovery design

Gangway runs in the primary Canadian region of the public cloud provider with a pilot-light environment in the second region: infrastructure is defined as code and the data store is replicated, but application compute is not running. On declaration, Infrastructure and Cloud deploys the last released version into the second region through Shipwright and promotes the replicated data store.

## Dependencies

- Verity, which is SaaS and has its own recovery plan; Gangway cannot complete identity verification without it
- Mariner KYC for client due diligence and Pilot for credit decisions on cards
- Tidewater, reached through Causeway and Slipway, for account creation
- Skyward for the landing zone and Mooring for login of existing clients

## Recovery sequence

1. The incident manager declares the disaster.
2. Infrastructure and Cloud deploys the application tier to the second region.
3. The replicated state store is promoted and the replication position recorded.
4. Digital Onboarding and Identity runs the synthetic application, which stops before account creation.
5. The Gangway entry points are re-enabled and the *Open an account online* page banner is removed.

While Gangway is down, the Branch Network and Contact Centre are asked to take identification in person, using the manual procedures in the *Gangway Operations Runbook*.

## Last recovery test

On 20 June 2026 the team deployed Gangway into the second region from a cold pilot-light state. Recovery took 194 minutes, inside the objective (194 minutes against 206 minutes). Most of the time was the data store promotion and the approvals for the production data copy.

## Open gaps

| Gap | Owner | Due |
|---|---|---|
| Promotion of the data store is manual; script it | Head of Digital Onboarding and Identity | 2027-01-29 |
| Test did not include a simultaneous Verity outage | Head of Digital Onboarding and Identity | 2027-03-19 |
