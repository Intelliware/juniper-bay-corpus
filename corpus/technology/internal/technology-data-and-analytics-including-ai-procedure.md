---
title: "Data Quality Issue Management Procedure"
id: "technology-data-and-analytics-including-ai-procedure"
division: "technology"
classification: "internal"
doc_type: "procedure"
owner: "Head of Data and Analytics (including AI)"
version: "2.0"
effective: 2026-04-20
review: 2027-04-20
summary: "How data quality issues are logged, rated, fixed and reported, including those that affect regulatory returns."
systems: [tributary, ledgerline, anchor]
policies: [data-governance-policy]
related: [data-governance-policy, technology-incident-review-11, bcbs-239-compliance-mapping, data-council-terms-of-reference]
---

# Data Quality Issue Management Procedure

## Purpose

To make sure that errors in critical data are found, assessed and corrected consistently, and that those that threaten regulatory reporting get immediate attention.

## Scope

Quality issues in data sets on Tributary and in source systems, with priority on critical data elements and inputs to regulatory returns and risk reports.

## Roles

- **Data steward:** owns the quality rules and triages issues for their domain.
- **Data owner:** accountable for the data and approves remediation priorities.
- **Data custodian (Data Platform Engineering or source system team):** fixes pipelines and systems.
- **Data Governance Office:** keeps the issue log and reports.

## Steps

1. **Detect and log.** An issue is detected by an automated rule, a reconciliation, a user or a report reviewer. Anyone can log it in the data issue log with a description, data elements, systems and reports affected.
2. **Rate.** The data steward rates severity within two working days (one working day if a regulatory return or board report may be affected):
   - **High:** a regulatory return, risk report or client-impacting calculation could be wrong.
   - **Medium:** wrong data in management information with a workaround.
   - **Low:** cosmetic or limited effect.
3. **Contain.** For high severity issues, the steward tells report owners, holds affected reports and agrees interim figures or manual adjustments. Finance and Risk report owners are informed immediately.
4. **Diagnose.** The custodian finds the root cause, such as a mapping error, a late feed or a changed source code value.
5. **Fix and reprocess.** The custodian fixes through the change process under the *Technology Change Management Standard*, reprocesses affected periods and reconciles back to the ledger or source.
6. **Verify.** The steward confirms totals reconcile, for example Tributary to Anchor, and signs off.
7. **Prevent.** Add or adjust quality rules so that the same condition is detected in future. New product codes require a data impact check before pipeline release.
8. **Report.** High-severity issues are escalated as data incidents under the incident standard and reported to the Data and AI Governance Council. The Data Governance Office reports open issues by severity and age monthly.

## Controls and records

The issue log keeps the full history. Issues open longer than the agreed time to remediate are escalated to the data owner and the Chief Data and Analytics Officer.
