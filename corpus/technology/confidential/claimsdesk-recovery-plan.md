---
title: "ClaimsDesk Disaster Recovery and Resilience Plan"
id: "claimsdesk-recovery-plan"
division: "technology"
classification: "confidential:technology"
doc_type: "recovery-plan"
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-08-25
review: 2027-08-26
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for ClaimsDesk."
systems: ["claimsdesk", "lifeline", "creditor-link", "current", "anchor"]
policies: ["bcm-standard", "operational-resilience-framework"]
refers_to: ["bcm-standard", "operational-resilience-framework", "osfi-b13-compliance-mapping"]
related: ["claimsdesk-system-overview", "claimsdesk-runbook", "lifeline-recovery-plan", "current-recovery-plan"]
---

# ClaimsDesk Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how ClaimsDesk is recovered after the loss of its production environment or a data centre or region. ClaimsDesk handles claims intake, adjudication and payment for creditor, life, health and travel insurance. It is a **confidential** document. Recovery objectives and test results are held here so that the *ClaimsDesk System Overview* and *ClaimsDesk Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| ClaimsDesk RTO (recovery time objective) | 331 minutes |
| ClaimsDesk RPO (recovery point objective) | 58 minutes |

The ClaimsDesk RTO runs from the moment the incident manager declares a disaster to the point at which business users can transact. The ClaimsDesk RPO is the maximum data loss the business has accepted, measured at the point of failure.

## Recovery design

ClaimsDesk is delivered as software as a service, and the provider fails over between two Canadian regions. Juniper Bay Insurance owns the integrations through Slipway, the payment instruction path to Current and the manual claim payment procedure. During an outage, adjusters work from the last claim queue extract and authorize urgent payments under dual control, with the details entered after recovery.

## Dependencies

ClaimsDesk can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- The provider's secondary Canadian region
- Lifeline for policy and coverage data
- Creditor Link for creditor insurance enrolment
- Current for claim payment instructions
- Anchor for claim accounting
- Helm single sign-on

## Recovery sequence

1. The incident manager confirms the provider has declared a regional failover, or requests one under the service agreement.
2. Application Engineering confirms the tenant in the secondary region and updates the allow-lists, certificates and federation settings.
3. Integrations are re-established through Slipway and tested with sample transactions.
4. The owning business runs its post-recovery checks and replays work captured during the outage.
5. The service desk announces restoration.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 25 April 2026
- **Scope:** the provider's failover of ClaimsDesk to the second Canadian region.
- **Result:** ClaimsDesk recovered in 323 minutes, inside the objective (323 minutes against 331 minutes).
- **Observation:** The tenant came up in the secondary region inside the objective. Claim payments queued during the test were released in order after Insurance Claims confirmed the control totals.

## Open gaps

1. Manual payment capacity during an outage is limited to a small team and has not been tested at volume.
2. The claim queue extract is daily, so adjusters can lack the most recent claims during an outage.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the second half of FY2027, with the scope widened to cover the gaps above.
