---
title: "RiskRate Disaster Recovery and Resilience Plan"
id: "riskrate-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "1.2"
effective: 2026-02-12
review: 2027-02-13
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for RiskRate."
systems: ["riskrate", "fathom", "crestline", "meridian-risk"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["riskrate-system-overview", "riskrate-runbook", "fathom-recovery-plan", "crestline-recovery-plan", "meridian-risk-recovery-plan"]
---

# RiskRate Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how RiskRate is recovered after the loss of its production environment or a data centre or region. RiskRate calculates borrower and facility risk ratings for commercial and corporate exposures. It runs the approved rating models and stores the ratings, supporting capital and provisioning calculations. It is a **confidential** document. Recovery objectives and test results are held here so that the *RiskRate System Overview* and *RiskRate Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| RiskRate RTO (recovery time objective) | 307 minutes |
| RiskRate RPO (recovery point objective) | 38 minutes |

The RiskRate RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The RiskRate RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

RiskRate is built in-house and runs on Drydock with a warm standby in the second primary data centre. The model repository is snapshotted daily and the ratings database is replicated asynchronously. If RiskRate is unavailable, Fathom accepts a manually entered rating under the override procedure in the *Credit Risk Policy*, which is reviewed after recovery.

## Dependencies

RiskRate can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud
- Fathom for rating requests
- Crestline and Meridian for counterparty ratings and exposure
- Model Registry for approved model versions
- Provision for downstream provisioning inputs

## Recovery sequence

1. The incident manager declares a site disaster and authorizes failover.
2. Infrastructure and Cloud activates the Drydock standby capacity and promotes the RiskRate database replica.
3. Application Engineering starts the application tier from images and validates the configuration against the production release.
4. Integrations are repointed through Slipway and external connections are re-established.
5. Business users complete the post-recovery checks and the service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 28 March 2026
- **Scope:** restoring the RiskRate scoring service in the second primary data centre and replaying a day of rating requests.
- **Result:** RiskRate recovered in 297 minutes, inside the objective (297 minutes against 307 minutes).
- **Observation:** Model versions matched the Model Registry after recovery. A day of rating requests was replayed with no differences in output.

## Open gaps

1. Override ratings entered during an outage are reviewed by hand after recovery.
2. The model repository is snapshotted daily, not replicated continuously.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
