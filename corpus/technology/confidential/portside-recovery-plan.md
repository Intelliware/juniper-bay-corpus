---
title: "Portside Disaster Recovery and Resilience Plan"
id: "portside-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.1"
effective: 2025-12-27
review: 2026-12-28
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Portside."
systems: ["portside", "current", "tidewater", "mooring-idp", "beacon"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["portside-system-overview", "portside-runbook", "current-recovery-plan", "tidewater-recovery-plan", "mooring-idp-recovery-plan"]
---

# Portside Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Portside is recovered after the loss of its production environment or a data centre or region. Portside is the business online banking and cash management portal: payments, payroll files, positive pay, account reporting and user administration for business clients. It is a **confidential** document. Recovery objectives and test results are held here so that the *Portside System Overview* and *Portside Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Portside RTO (recovery time objective) | 79 minutes |
| Portside RPO (recovery point objective) | 73 seconds |

The Portside RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Portside RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Portside is a vendor package on Drydock in an active and standby arrangement across the two primary data centres, with its database replicated continuously. Business clients keep their payment files in their own systems; for urgent payments during an outage they can use the branch or their relationship manager. Beacon fraud checks apply to all payments once Portside is back.

## Dependencies

Portside can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Mooring for business client authentication
- Current for payment processing
- Tidewater for balances and transactions
- Beacon for fraud scoring

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Portside database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 4 July 2026
- **Scope:** failing Portside over to the second primary data centre during a business day, with Business Banking clients using a test group.
- **Result:** Portside recovered in 84 minutes, over the objective (84 minutes against 79 minutes).
- **Observation:** Recovery ran a few minutes past the objective because the payment approval service started last. Business clients in the test group could sign in and view balances well before then.

## Open gaps

1. The payment approval service starts after the main portal, which extends the time clients wait to approve files.
2. Client communication templates for an extended outage need refreshing.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
