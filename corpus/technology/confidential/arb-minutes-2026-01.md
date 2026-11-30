---
title: "Architecture Review Board: Minutes, 2026-01"
id: "arb-minutes-2026-01"
division: "technology"
classification: "confidential:technology"
doc_type: "minutes"
owner: "Head of Enterprise Architecture"
version: "1.0"
effective: 2026-01-13
summary: "Minutes of the 13 January 2026 Architecture Review Board: exception register, event streaming pattern and a SaaS onboarding request."
systems: [api-gateway, esb, cloud-platform, tributary]
related: [arb-terms-of-reference, technology-enterprise-architecture-procedure, technology-strategy-fy2027]
---

# Architecture Review Board: Minutes, 2026-01

## Attendees

Chair: Head of Enterprise Architecture. Members present: domain architects for Payments, Retail, Wealth and Data; Head of Cyber Security architecture; Head of Infrastructure and Cloud (delegate); Head of Application Engineering (delegate). In attendance: a representative of Third-Party Risk Management. Secretary: Architecture Office.

## 1. Exception register review

The Architecture Office reported **238 open architecture exceptions** at year end, of which a minority had passed their expiry date. The chair asked that exceptions past expiry be re-approved by the board or closed with a plan.

**Decision:** every exception older than two years is to be reviewed in Q2, with the sponsoring Head of Unit attending.

## 2. Event streaming reference pattern

The Payments domain architect proposed a reference pattern for publishing account and payment events from Slipway to consuming services, replacing point-to-point feeds. The Cyber Security architect asked for topic-level access control and encryption in transit and at rest to follow the *Cryptography and Key Management Standard*.

**Decision:** approve the pattern as a reference design, subject to the access control addition. Publish to the architecture repository.

## 3. New SaaS onboarding: client survey tool

A business unit sought to onboard a software-as-a-service survey tool holding client contact data. Third-Party Risk Management had not yet completed due diligence under *Cloud Security and Adoption Standard* expectations.

**Decision:** defer; the request returns once the third-party assessment and a privacy impact assessment are complete.

## 4. Mainframe offload design for reporting

The Application Engineering delegate presented the design for offloading regulatory reporting extracts to Tributary. The board approved the design with a condition that reconciliation tolerances be stated and monitored.

## Actions

| Action | Owner | Due |
|---|---|---|
| Review all exceptions older than two years | Architecture Office | 2026-06-30 |
| Add access control to event streaming pattern | Payments domain architect | 2026-02-10 |
| Define offload reconciliation tolerances | Head of Application Engineering | 2026-02-24 |
