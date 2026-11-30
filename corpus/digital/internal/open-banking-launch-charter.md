---
title: "Open Banking Launch: Programme Charter"
id: open-banking-launch-charter
division: digital
classification: internal
doc_type: programme-charter
owner: "Chief Digital Officer"
version: "1.1"
effective: 2026-02-16
review: 2027-02-16
summary: "Programme charter for Open Banking Launch: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [open-banking, api-gateway, mooring-idp, gull, webbank, tidewater]
products: [open-banking-connect]
policies: [privacy-policy, new-product-approval]
refers_to: [open-banking-launch-status-report]
related: [open-banking-system-overview, open-banking-connect-product-sheet, digital-open-banking-consumer-driven-banking-overview, digital-council-terms-of-reference]
---

# Open Banking Launch: Programme Charter

## Problem and purpose

Canada's consumer-driven banking framework gives clients the right to share their account data with accredited third parties. Juniper Bay, as a data holder, must provide secure data sharing with client consent when the framework applies to it. Without a platform to manage consent and serve data, the bank cannot take part and clients cannot use accredited apps with their Juniper Bay accounts. The Open Banking Launch programme builds and launches that capability.

## Objectives

1. Launch Connected Apps for personal clients with a consent journey in Gull and Shorefront.
2. Provide data sharing APIs through Causeway for accredited third parties.
3. Make consent and revocation reliable: a revoked consent stops all sharing immediately.
4. Meet the bank's privacy, security and resilience obligations.
5. Prepare the organization to handle partner onboarding, support and complaints.

## Scope

**In scope:** Openwater consent service and ledger; data sharing APIs for deposit account data; consent dashboard in Gull and Shorefront; partner onboarding and sandbox; reconciliation and monitoring; staff guides and training.

**Out of scope:** data categories beyond those required at launch; business and commercial clients; write-access and payment initiation; commercial arrangements with partners beyond accreditation.

## Milestones

| Milestone | Planned |
|---|---|
| Consent journey complete in test | April 2026 |
| Privacy impact assessment signed off | July 2026 |
| Partner accreditation rehearsal | September 2026 |
| Consent dashboard in Gull and Shorefront | November 2026 |
| Limited launch to accredited partners | January 2027 |
| Broader availability | By end of FY2027 |

The current forecast is reported to the steering committee in the confidential *Open Banking Launch: Steering Committee Status Report*.

## Governance

A steering committee chaired by the Chief Digital Officer meets monthly and includes the Chief Privacy Officer, the Head of Enterprise Architecture, the Chief Compliance Officer's delegate and the Head of Open Banking (consumer-driven banking). Funding is released in tranches by the Digital Product Council. The programme reports risks to the Operational Risk Committee through the Chief Digital Officer. The *New Product and Initiative Approval Policy* applies to Connected Apps.

## Dependencies

- **Causeway** for external API exposure, authentication and quotas.
- **Mooring** for client authentication in the consent journey.
- **Tidewater** and **Slipway** for the data to be shared.
- **Gull** and **Shorefront** for the client experience.
- **Signal Flag** for consent confirmations and reminders.
- Privacy Office and Compliance for approvals, and the Technology Resilience team for the recovery plan.

## Risks

| Risk | Response |
|---|---|
| Consent revocation not honoured | Concurrency testing, continuous reconciliation, suspension switch at Causeway |
| Partner readiness is slower than planned | Dedicated onboarding team and an early rehearsal |
| Data minimization disagreements | Weekly privacy review |
| Capacity of Causeway at peak | Capacity work and traffic shedding policies |
| Regulatory interpretation changes | Compliance monitors guidance and reports to the steering committee |
