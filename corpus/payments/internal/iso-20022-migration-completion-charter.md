---
title: "ISO 20022 Migration Completion: Programme Charter"
id: iso-20022-migration-completion-charter
division: payments
classification: internal
doc_type: programme-charter
owner: "President, Juniper Bay Payments"
version: "1.2"
effective: 2026-03-01
review: 2027-03-01
summary: "Charter for the ISO 20022 Migration Completion programme: problem, objectives, scope, milestones, governance, dependencies and risks."
systems: [current, swift-gateway, acss-gateway, lynx-gateway, portside]
refers_to: [iso-20022-migration-completion-status-report]
related: [iso-20022-migration-completion-status-report, payments-strategy-fy2027, payments-canada-rules-compliance-mapping, payments-wires-and-high-value-payments-overview]
---

# ISO 20022 Migration Completion: Programme Charter

## Problem

The payments industry is moving to ISO 20022, a richer data standard for payment messages. Juniper Bay Payments already sends and receives native ISO 20022 for Lynx and wires. Some flows still use older message formats or translation: parts of the SWIFT Gateway, ACSS Gateway file mapping for EFT and the files that some commercial clients still send. Translation loses data, creates repair work and holds back straight-through processing. The *ISO 20022 Migration Notes* describe the early stages of the migration.

## Objectives

1. Make ISO 20022 the native format for every rail operated by Juniper Bay Payments.
2. Retire the legacy message formats in SWIFT Gateway and ACSS Gateway after a managed parallel running period.
3. Help commercial clients move from legacy files to ISO 20022 files through Portside.
4. Improve straight-through processing and reduce manual repair of wires.
5. Keep payments flowing and meeting the rules of Payments Canada and the correspondent network during the change.

## Scope

In scope: Current message handling, SWIFT Gateway, ACSS Gateway mapping for EFT, Lynx Gateway conformance, Portside file formats for clients, client conversion support, operational procedures and training. Out of scope: Real-Time Rail (already ISO 20022), card processing and Capital Markets messaging, which has its own plan.

## Milestones

| Milestone | Target date |
|---|---|
| All outgoing Lynx traffic on ISO 20022 | April 2026 |
| Current native ISO 20022 for wires | June 2026 |
| ACSS Gateway file mapping for EFT complete | December 2026 |
| Commercial client file conversion complete | January 2027 |
| Retire legacy message formats in SWIFT Gateway | 31 March 2027 |
| Programme closure and lessons learned | May 2027 |

## Governance

The President, Juniper Bay Payments is the sponsor. The Head of Payments Technology is the programme director with the Head of Wires and High-Value Payments as business lead. A steering committee meets monthly and reports to the Payments Risk Committee. Budget, schedule and status are reported in the confidential *ISO 20022 Migration Completion: Steering Committee Status Report*.

## Dependencies

- Application Engineering capacity for Current and the gateways.
- Infrastructure and Cloud for test environments.
- Correspondent banks and Payments Canada milestones.
- Relationship managers in Business and Commercial Banking for client conversion.
- Real-Time Rail phase 2, which uses the same engineering team.

## Risks

1. Clients may not convert files in time.
2. Correspondent banks may delay their own migration.
3. Resource conflicts with other programmes in the first half of FY2027.
4. Message mapping errors may cause payment failures; mitigated by parallel running and conformance testing.
