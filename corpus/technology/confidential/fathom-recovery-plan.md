---
title: "Fathom Disaster Recovery and Resilience Plan"
id: "fathom-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-06-09
review: 2027-06-10
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Fathom."
systems: ["fathom", "sextant", "bollard", "riskrate", "lighthouse", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["fathom-system-overview", "fathom-runbook", "sextant-recovery-plan", "bollard-recovery-plan", "riskrate-recovery-plan"]
---

# Fathom Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Fathom is recovered after the loss of its production environment or a data centre or region. Fathom is the commercial loan origination and adjudication platform: credit applications, risk rating requests, approval workflow, covenant set-up and handoff to Bollard. It is a **confidential** document. Recovery objectives and test results are held here so that the *Fathom System Overview* and *Fathom Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Fathom RTO (recovery time objective) | 143 minutes |
| Fathom RPO (recovery point objective) | 41 seconds |

The Fathom RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Fathom RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Fathom runs on Drydock with synchronous database replication between the two primary data centres, which gives a short recovery point. The application tier is deployed in both sites. Credit underwriters work from the last case export during an outage, and urgent approvals follow the manual credit approval path in the *Wholesale Credit Policy*.

## Dependencies

Fathom can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Sextant for collateral
- Bollard for booking approved facilities
- RiskRate for ratings
- Mariner KYC and Lighthouse for client context

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Fathom database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 9 May 2026
- **Scope:** failover of Fathom's application tier and database to the second primary data centre, including the credit-approval workflow.
- **Result:** Fathom recovered in 138 minutes, inside the objective (138 minutes against 143 minutes).
- **Observation:** Recovery was inside the objective. A few in-flight workflow tasks needed a status refresh after the application tier came up in the second data centre.

## Open gaps

1. Document storage fails over more slowly than the database, so attachments can lag.
2. Approval workflow tasks in flight need a manual refresh after failover.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
