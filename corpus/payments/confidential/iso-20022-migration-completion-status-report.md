---
title: "ISO 20022 Migration Completion: Steering Committee Status Report"
id: iso-20022-migration-completion-status-report
division: payments
classification: "confidential:payments"
doc_type: programme-status
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-09-30
summary: "September 2026 steering-committee status report for ISO 20022 Migration Completion: budget, RAG, milestones, risks, issues and decisions."
systems: [current, swift-gateway, acss-gateway, lynx-gateway, portside]
related: [iso-20022-migration-completion-charter, payments-strategy-fy2027, payments-canada-rules-compliance-mapping, payments-quarterly-review-fy2026-q3]
---

# ISO 20022 Migration Completion: Steering Committee Status Report

## Overall status

Overall status is **amber**. Scope and quality are green; schedule is amber and cost is amber. The programme completes the move of Juniper Bay Payments to ISO 20022 messages on every rail, as defined in *ISO 20022 Migration Completion: Programme Charter*.

## Budget

| Item | CAD million |
|---|---|
| Approved programme budget | 24.8 |
| Spent to 30 September 2026 | 19.6 |
| Forecast at completion | 25.9 |
| Forecast overrun | 1.1 (4.4 percent) |

The overrun comes from client file conversion support and extended parallel running of the legacy message formats in SWIFT Gateway.

## Milestones

| Milestone | Date | Status |
|---|---|---|
| All outgoing Lynx traffic on ISO 20022 | April 2026 | Complete |
| Current native ISO 20022 for wires | June 2026 | Complete |
| ACSS Gateway file mapping for EFT | December 2026 | On track |
| Commercial client file conversion, 212 clients | January 2027 | Amber, 138 converted |
| Retire legacy message formats in SWIFT Gateway | 31 March 2027 | Amber |

## Risks

1. Client readiness: 74 of the 212 commercial clients still send legacy-format files. Relationship managers contact them weekly.
2. Correspondent banks may delay their own migration, extending parallel running.
3. The programme and Real-Time Rail phase 2 share the same Current engineering team in the first half of FY2027.

## Issues

- Structured address data is incomplete for part of the incoming wire flow. The Wires and High-Value Payments repair queue absorbs the exceptions, which holds the wire straight-through rate under its target.
- Two test environments were unavailable for three weeks in August.

## Decisions needed

1. Approve the forecast increase of CAD 1.1 million. The Payments Risk Committee has endorsed it (see *Payments Risk Committee: Minutes, 2026-09*).
2. Confirm that clients not converted by 31 March 2027 will be offered a managed conversion service, not a time extension.
