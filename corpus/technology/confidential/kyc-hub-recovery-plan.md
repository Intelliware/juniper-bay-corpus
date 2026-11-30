---
title: "Mariner KYC Disaster Recovery and Resilience Plan"
id: kyc-hub-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-09-24
review: 2027-09-24
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Mariner KYC."
systems: [kyc-hub, lighthouse, undertow, verity, compass, fathom]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [kyc-hub-system-overview, kyc-hub-runbook, lighthouse-recovery-plan, undertow-recovery-plan, verity-recovery-plan]
---

# Mariner KYC Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Mariner KYC is recovered after the loss of its production environment or of a data centre or region. Mariner KYC runs on the Drydock private cloud; the plan covers the record service, the rating engine, the workflow tier and the feeds. It is a **confidential** document. Recovery objectives and test results are held here so that the *Mariner KYC System Overview* and *Mariner KYC Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Mariner KYC RTO (recovery time objective) | 178 minutes |
| Mariner KYC RPO (recovery point objective) | 1 hour 25 minutes |

The Mariner KYC RTO runs from the moment the incident manager declares a disaster to the point at which records can be read and written and the onboarding systems can verify client status. The Mariner KYC RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The record service and database run in the first data centre with a warm standby in the second, replicating on a short interval. The rating engine is stateless and can be started at either site. Onboarding contingency, used while the service is down, lets branches open accounts with manual identity verification under the *Know Your Client Standard* and queue the record for entry afterward. The contingency is controlled by KYC Operations.

## Dependencies

Mariner KYC can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud (see the *Drydock Disaster Recovery and Resilience Plan*)
- Slipway for event feeds
- Lighthouse and Verity for onboarding and client view
- Undertow and Fathom, as downstream consumers
- Helm for privileged recovery access

## Recovery sequence

1. The incident manager declares the disaster and the Head of Operations Centres activates the manual onboarding contingency.
2. Infrastructure and Cloud promotes the standby database.
3. Application Engineering starts the record service and rating engine and checks the last replicated change.
4. Feeds to Lighthouse, Undertow and Fathom are resumed.
5. KYC Operations enters contingency records and rating is recalculated for them.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 21 February 2026
- **Scope:** a failover of the record service and database to the second data centre, with a branch verification and a record entry from contingency forms.
- **Result:** Mariner KYC recovered in 182 minutes, over the objective (182 minutes against 178 minutes).
- **Observation:** The recovered service did not meet the objective. The standby database needed a long log replay and the rating engine started before the replay had finished, which required a restart.

## Open gaps

1. The replication interval produces a log backlog during month-end that extends replay time.
2. The rating engine start is not gated on the database state; a health check gate is in the FY2027 plan.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027 once the health-check gate is in place.
