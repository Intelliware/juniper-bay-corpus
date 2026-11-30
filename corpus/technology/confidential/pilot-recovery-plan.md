---
title: "Pilot Disaster Recovery and Resilience Plan"
id: "pilot-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.0"
effective: 2025-11-04
review: 2026-11-05
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Pilot."
systems: ["pilot", "bayline", "keelson", "cardinal", "bureau-gateway", "lighthouse"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["pilot-system-overview", "pilot-runbook", "bayline-recovery-plan", "keelson-recovery-plan", "cardinal-recovery-plan"]
---

# Pilot Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Pilot is recovered after the loss of its production environment or a data centre or region. Pilot is the retail credit decision engine. It applies scorecards, policy rules and limit assignment for credit card, personal loan, line of credit and overdraft applications and for limit reviews. It is a **confidential** document. Recovery objectives and test results are held here so that the *Pilot System Overview* and *Pilot Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Pilot RTO (recovery time objective) | 83 minutes |
| Pilot RPO (recovery point objective) | 53 seconds |

The Pilot RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The Pilot RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

Pilot runs as an active and standby deployment on Drydock across the two primary data centres. Decision services are stateless and rebuilt from images; the rules and scorecard repository is replicated. Callers keep their requests in a retry queue so that decisions replay in order. If Pilot is unavailable for longer than its objective, channels fall back to the manual referral process described in the *Retail Credit Policy*.

## Dependencies

Pilot can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Bureau Gateway for credit reports
- Estuary for model scoring features
- Slipway for decision events
- Lighthouse for client context

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the Pilot database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 9 May 2026
- **Scope:** failing the Pilot decision services and rules repository over to the second primary data centre and running replay of 400 queued decisions.
- **Result:** Pilot recovered in 77 minutes, inside the objective (77 minutes against 83 minutes).
- **Observation:** Decision services were available inside the objective. Replay of queued decisions completed without duplicates.

## Open gaps

1. Bureau Gateway fail-over is tested separately and not yet in the same exercise.
2. Scorecard releases in flight at the time of failover need a manual check against the model registry.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
