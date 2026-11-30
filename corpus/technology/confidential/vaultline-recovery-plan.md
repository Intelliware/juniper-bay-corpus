---
title: "Vaultline Disaster Recovery and Resilience Plan"
id: "vaultline-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Operations Centres"
version: "1.3"
effective: 2026-01-18
review: 2027-01-19
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Vaultline."
systems: ["vaultline", "teller-one", "atm-fleet", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["vaultline-system-overview", "vaultline-runbook", "teller-one-recovery-plan", "atm-fleet-recovery-plan", "anchor-recovery-plan"]
---

# Vaultline Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Vaultline is recovered after the loss of its production environment or a data centre or region. Vaultline manages cash for branches and ATMs: cash orders, vault balances, cash-centre logistics and reconciliation of what was ordered, delivered and counted. It is a **confidential** document. Recovery objectives and test results are held here so that the *Vaultline System Overview* and *Vaultline Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Vaultline RTO (recovery time objective) | 223 minutes |
| Vaultline RPO (recovery point objective) | 26 minutes |

The Vaultline RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Vaultline RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Vaultline is built in-house on Drydock. The tier 2 pattern applies: a standby in the second primary data centre, with the database replicated asynchronously. If the system is down, cash orders are placed by phone and email to the cash centres using the manual order form, and vault balances are held on a spreadsheet template.

## Dependencies

Vaultline can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Teller One day-end feed
- Shoreline ATM replenishment data
- Cash-centre carrier schedules
- Anchor for postings

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Vaultline database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 7 March 2026
- **Scope:** rebuilding Vaultline on the second primary data centre from replicated storage, then reconciling a day of cash orders.
- **Result:** Vaultline recovered in 213 minutes, inside the objective (213 minutes against 223 minutes).
- **Observation:** Recovery was inside the objective. Cash orders placed manually during the test were reconciled with no breaks.

## Open gaps

1. The manual order form depends on branch contact lists maintained by Branch Operations being current.
2. The carrier delivery interface is not covered by the annual exercise.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
