---
title: "Quay Disaster Recovery and Resilience Plan"
id: "quay-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "2.1"
effective: 2026-04-26
review: 2027-04-27
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Quay."
systems: ["quay", "ballast", "gull", "mooring-idp", "market-data-hub"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["quay-system-overview", "quay-runbook", "ballast-recovery-plan", "gull-recovery-plan", "mooring-idp-recovery-plan"]
---

# Quay Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Quay is recovered after the loss of its production environment or a data centre or region. Quay is the direct investing platform: web and mobile self-directed trading, order routing and market data display for Juniper Direct Investing clients. It is a **confidential** document. Recovery objectives and test results are held here so that the *Quay System Overview* and *Quay Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Quay RTO (recovery time objective) | 73 minutes |
| Quay RPO (recovery point objective) | 79 seconds |

The Quay RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Quay RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Quay runs in the two Canadian regions of Skyward, active in one region with a warm standby in the other. Data stores are replicated across regions and the application is deployed from the same pipeline to both. Exchange orders already placed persist during a failover, and Ballast remains the book of record for fills.

## Dependencies

Quay can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Skyward cloud platform in both Canadian regions
- Ballast for order recording and positions
- Gull for the mobile experience
- Mooring for client authentication
- Ticker for real-time market data

## Recovery sequence

1. The incident manager declares a regional disaster and authorizes failover.
2. Cloud engineering activates the standby region of Skyward for Quay and promotes replicated data stores.
3. Application Engineering validates the release and configuration in the standby region.
4. Traffic is moved through Causeway and Mooring routes and external connections are checked.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 15 August 2026
- **Scope:** a failover of Quay's trading and market data display from the primary to the secondary Canadian cloud region outside market hours.
- **Result:** Quay recovered in 69 minutes, inside the objective (69 minutes against 73 minutes).
- **Observation:** Order routing and market data both came up in the standby region inside the objective. Clients who were signed in at the time of failover had to sign in again.

## Open gaps

1. The market data display takes longer to warm up in the standby region than the order service.
2. Signed-in clients lose their session during failover and must log in again.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
