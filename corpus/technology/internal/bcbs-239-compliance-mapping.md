---
title: "Meeting BCBS 239 Principles for effective risk data aggregation and risk reporting: Compliance Mapping"
id: "bcbs-239-compliance-mapping"
division: "technology"
classification: "internal"
doc_type: "regulatory-mapping"
owner: "Chief Operating and Technology Officer"
version: "2.0"
effective: 2026-07-15
review: 2027-07-15
summary: "How Juniper Bay's data governance and reporting practices address the BCBS 239 principles, with evidence and known gaps."
systems: [tributary, ledgerline, meridian-risk]
policies: [data-governance-policy, data-classification]
related: [data-governance-policy, data-council-terms-of-reference, technology-data-and-analytics-including-ai-overview, data-council-minutes-2026-09]
---

# Meeting BCBS 239 Principles for effective risk data aggregation and risk reporting: Compliance Mapping

## Purpose

This mapping shows how Juniper Bay meets the BCBS 239 Principles for effective risk data aggregation and risk reporting, which apply to the bank as a D-SIB. It describes the principles in plain terms and is not regulatory guidance.

## Mapping

| Principle area in plain terms | Owner | Where it is addressed | Evidence |
|---|---|---|---|
| Governance: board and senior management own risk data and reporting | Chief Data and Analytics Officer; Chief Risk Officer | *Data Governance Policy*; Data and AI Governance Council | Council terms and minutes |
| Data architecture and IT infrastructure support aggregation, including in stress | Head of Enterprise Architecture; Head of Data and Analytics (including AI) | Tributary as the enterprise data platform; Ledgerline for finance reporting | Architecture documents; reconciliation reports |
| Accuracy and integrity | Data owners | Quality rules on critical data elements; reconciliation of risk and ledger totals | Data quality dashboard |
| Completeness | Data owners | Coverage checks that all material portfolios feed the reports | Coverage reports |
| Timeliness | Head of Data and Analytics (including AI) | Batch schedules, service levels for return inputs | Service level reports |
| Adaptability: ability to meet ad hoc requests and stress needs | Head of Data and Analytics (including AI) | Self-service query layer on Tributary | Request log |
| Risk reporting: accurate, clear, comprehensive, frequent and distributed to the right people | Chief Risk Officer | Risk reporting calendar; Meridian | Pack records |
| Supervisory review and tools | Chief Compliance Officer | Regulatory relationship management | Correspondence with OSFI |

## Known gaps

| Gap | Remediation | Due |
|---|---|---|
| Lineage is incomplete for some critical data elements feeding liquidity and capital returns | Council-approved remediation plan with milestones | 2027-04-30 |
| Automated reconciliation between Tributary and Anchor is missing for some return inputs, as seen in a September 2026 data incident | Build reconciliation rules for all return inputs | 2026-11-30 |
| Manual spreadsheet steps remain in two risk reports | Replace with governed pipelines | 2027-06-30 |

## Reporting

Progress is reported to the Data and AI Governance Council monthly and to the Risk Committee of the Board twice a year. Targets for data quality and lineage are held in the Council's confidential minutes.
