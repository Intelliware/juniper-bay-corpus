---
title: "Cheque Image Exchange Disaster Recovery and Resilience Plan"
id: image-clearing-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Operations Centres"
version: "3.1"
effective: 2026-03-05
review: 2027-03-05
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Cheque Image Exchange."
systems: [image-clearing, acss-gateway, teller-one, gull]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [image-clearing-system-overview, image-clearing-runbook, acss-gateway-recovery-plan, teller-one-recovery-plan, gull-recovery-plan]
---

# Cheque Image Exchange Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Cheque Image Exchange is recovered after the loss of its production environment or of a data centre or region. Cheque Image Exchange runs on-premises in the primary data centres; the plan covers the intake, exception and clearing tiers and the image archive. It is a **confidential** document. Recovery objectives and test results are held here so that the *Cheque Image Exchange System Overview* and *Cheque Image Exchange Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Cheque Image Exchange RTO (recovery time objective) | 188 minutes |
| Cheque Image Exchange RPO (recovery point objective) | 1 hour 10 minutes |

The Cheque Image Exchange RTO runs from the moment the incident manager declares a disaster to the point at which branches and the mobile app can again capture cheque images and clearing packages can be sent. The Cheque Image Exchange RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The intake and clearing tiers run in the first data centre with a warm copy in the second. Image storage and the item database replicate asynchronously on a short interval, which is why this system has a recovery point measured in minutes rather than seconds. Where images are lost between replications, the originating channel re-sends from its local cache. Failover is a controlled site switch by Infrastructure and Cloud, followed by a re-registration of the capture endpoints.

## Dependencies

Cheque Image Exchange can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud storage at the second site (see the *Drydock Disaster Recovery and Resilience Plan*)
- ACSS Gateway for the clearing exchange (see the *ACSS Gateway Disaster Recovery and Resilience Plan*)
- Teller One and Gull for capture
- Tideline Network links to branches
- The vendor's recognition service licence server

## Recovery sequence

1. The incident manager declares a site disaster; Operations Centres tells branches to hold items on paper.
2. Infrastructure and Cloud promotes the replicated storage and item database.
3. Application Engineering starts the intake and clearing tiers and registers the capture endpoints.
4. Branches and Gull resend any batches not acknowledged since the failure.
5. Operations Centres balances the day's batches and sends the clearing package to ACSS Gateway.

The technology owner, the Head of Operations Centres, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 14 February 2026
- **Scope:** a switch to the second data centre on a Saturday with test batches captured at two branches and from the mobile app.
- **Result:** Cheque Image Exchange recovered in 184 minutes, inside the objective (184 minutes against 188 minutes).
- **Observation:** Services came up within the objective. The last step took longest because the capture endpoints at two branches still held the old site's address.

## Open gaps

1. Capture endpoint addresses are configured per branch rather than discovered; a discovery service is in the FY2027 plan.
2. The licence server for the recognition service is a single instance and is not covered by the failover.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027 and will include the licence server dependency.
