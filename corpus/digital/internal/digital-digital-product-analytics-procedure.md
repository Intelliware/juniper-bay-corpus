---
title: "Digital Funnel Metric Definition and Change Procedure"
id: digital-digital-product-analytics-procedure
division: digital
classification: internal
doc_type: procedure
owner: "Head of Digital Product Analytics"
version: "1.4"
effective: 2026-07-20
review: 2027-07-20
summary: "How the Digital Product Analytics unit defines, approves and changes the metrics that Digital Banking reports."
systems: [gull, webbank, onboard]
policies: [data-governance-policy]
related: [digital-digital-product-analytics-overview, onboard-system-overview, digital-operating-model, digital-council-terms-of-reference]
---

# Digital Funnel Metric Definition and Change Procedure

## Purpose

Executives and programme steering committees compare numbers over time. This procedure sets out how a metric is defined, who approves it and how a change is introduced so that trends remain comparable. It applies to every metric reported to the Digital Product Council, to the Executive Committee and in the quarterly review.

## Roles

| Role | Responsibility |
|---|---|
| Metric owner | A named product or unit lead accountable for the metric's meaning |
| Analyst | Writes the definition and the query |
| Data steward | Confirms the data source, quality rules and lineage in Tributary |
| Head of Digital Product Analytics | Approves definitions and changes |
| Finance partner | Confirms alignment with financial reporting where the metric is used there |

## Steps

1. **Raise a request** for a new metric or a change, stating the decision it supports.
2. **Write the definition:** numerator, denominator, population, time window, exclusions, grain and the source tables. Examples include what counts as an active user, a completed application or a successful sign-in.
3. **Validate the data.** The data steward checks lineage, quality and permissions under the *Data Governance Policy*; the analyst reconciles to an independent source where one exists.
4. **Review with the metric owner** and, for client-facing or financial metrics, with the finance partner.
5. **Approve** the definition in the metric catalogue. The catalogue records the version, the owner and the effective date.
6. **Implement** in the dashboards. For a change to an existing metric, calculate both the old and new definitions in parallel for at least one quarter.
7. **Restate history** where the change is material, and record the difference between the old and new values.
8. **Communicate** the change to the Digital Product Council and to every dashboard user, with a plain explanation of what moved and why.
9. **Review annually** each reported metric for relevance.

## Controls

- A metric is not reported to the Executive Committee unless it has a catalogue entry.
- Changes are never applied silently to history.
- Metrics that rely on personal information are reviewed by the Privacy Office.
- Dashboards are reconciled to source at each quarter close.

## Records

The metric catalogue, approvals, parallel-run comparisons and restatement notes are retained under the *Records Management and Retention Policy*.
