---
title: "Data Quality Issue Management"
id: sop-data-quality-issue-management
division: technology
classification: internal
doc_type: sop
owner: "Head of Data and Analytics (including AI)"
version: "1.8"
effective: 2026-08-03
review: 2027-08-03
summary: "How data quality issues are raised, triaged, fixed at source and reported, using Tributary's catalogue, rules and lineage."
systems: [tributary]
policies: [data-governance-policy, data-classification]
refers_to: [data-governance-policy]
related: [data-governance-policy, technology-data-and-analytics-including-ai-overview, technology-data-and-analytics-including-ai-procedure, bcbs-239-compliance-mapping, sop-regulatory-change-management]
---

# Data Quality Issue Management

## Purpose

Decisions, regulatory reports and client communications are only as good as the data under them. This procedure explains how anyone at Juniper Bay can raise a data quality issue, how it is triaged and routed to the person who can fix it at the source, and how the bank tracks and reports its data quality. It supports the *Data Governance Policy* and the bank's risk data aggregation and reporting principles.

## Scope

Governed datasets and critical data elements in Tributary, and the source systems that feed them. Errors in a single client record are corrected by the owning business and are not issues unless they point to a pattern.

## Roles

| Role | Responsibility |
|---|---|
| Issue raiser | Any employee who finds a problem |
| Data steward | Triages issues in their domain; runs the quality rules |
| Data owner (business) | Accountable for the quality of their data; approves fixes and exceptions |
| Source system owner | Fixes the cause in the system of record |
| Data quality analyst | Measures, trends and reports |
| Data and AI Governance Council | Reviews material issues and the quality scorecard |
| Technology lead for downstream consumers | Assesses impact and reruns reports |

## Trigger

An issue is raised from the data catalogue, a failed quality rule, a reconciliation break, a model or report owner, an audit finding or a complaint.

## Procedure

1. **Raise.** The raiser logs an issue in the Tributary catalogue against the dataset or data element, describing what is wrong, where it was seen and the effect.
2. **Acknowledge.** The data steward acknowledges the issue within two business days and asks for evidence if needed.
3. **Classify.** The steward sets the dimension (completeness, accuracy, validity, timeliness, uniqueness or consistency), the critical data elements affected and the severity using the data owner's impact criteria. Issues touching regulatory reporting, risk measures or client-facing statements are marked high.
4. **Find the root cause.** The steward uses lineage in Tributary to trace the issue upstream to the first point where it entered, and records whether it is a source error, a transformation defect, a missing control or a definition problem.
5. **Contain.** Where bad data is being used, the data owner decides on a temporary measure, such as a warning flag, a manual adjustment or holding a report, and informs downstream users.
6. **Assign.** The steward assigns the fix to the source system owner or the pipeline team, with a due date based on severity and agreed with the data owner.
7. **Fix and correct.** The owner fixes the cause through change control and corrects historical data where the data owner requires it. Data corrections follow the same approvals as other production data fixes.
8. **Add a rule.** The steward adds or tunes a quality rule in Tributary so the problem is detected automatically in future.
9. **Verify.** The data quality analyst confirms the rule passes over a full cycle and the data owner accepts closure.
10. **Report.** The analyst updates the scorecard each month: open issues by age and severity, rule pass rates and repeat issues. High severity items and overdue issues go to the Data and AI Governance Council.
11. **Accept the risk.** If an issue cannot be fixed, the data owner may accept it with a written rationale, the compensating control and an expiry. The Chief Data and Analytics Officer approves acceptance for issues affecting regulatory reporting.

## Controls

- Quality rules for critical data elements run on each load; failures raise issues automatically.
- Closure requires the rule to pass and the data owner to accept; a steward cannot close their own fix.
- Monthly reconciliation of the issue log to rule failures, to detect unlogged breaks.
- Annual review of ownership for every critical data element.

## Exceptions and escalation

An issue unresolved past its due date goes to the data owner's executive, then to the Data and AI Governance Council. If wrong data has already left the bank, for example in a regulatory return, the data owner informs the Chief Compliance Officer and the Chief Financial Officer the same day so corrections can be considered.

## Records

Issue records, evidence and decisions are retained in Tributary and under the *Records Management and Retention Policy*.

## Service levels and measures

Acknowledgement within two business days; high severity issues with a contained workaround within five business days; share of issues past due; repeat issues; rule pass rate on critical data elements, reported against the target in the scorecard.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.7 | 2025-08-04 | Added root-cause categories | Head of Data and Analytics (including AI) |
| 1.8 | 2026-08-03 | Added risk acceptance with expiry | Chief Data and Analytics Officer |
