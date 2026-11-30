---
title: "Post-Incident Review: Tributary Pipeline Defect Misstated Regulatory Return Inputs (September 2026)"
id: "technology-incident-review-11"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-10-09
summary: "Review of a data pipeline defect that misstated inputs to a regulatory liquidity return, caught before submission."
systems: [tributary, ledgerline, anchor]
related: [bcbs-239-compliance-mapping, data-council-minutes-2026-09, data-governance-policy]
---

# Post-Incident Review: Tributary Pipeline Defect Misstated Regulatory Return Inputs (September 2026)

## Summary

On 9 September 2026, during month-end preparation, a Finance analyst noticed that a liquidity return input drawn from Tributary understated an inflow category by **CAD 611 million**. The error came from a pipeline defect introduced three weeks earlier. The return was corrected before submission to OSFI. Severity 2, classified as a data incident.

## Timeline

| Date | Event |
|---|---|
| 19 August | Pipeline change deployed to handle a new product code from Keelson |
| 9 September | Analyst flags a variance against the ledger in Ledgerline |
| 9 September | Data incident opened; the Data Governance Office confirms the defect |
| 10 September | Pipeline fixed and the affected period reprocessed |
| 11 September | Reconciliation to Anchor completed; return inputs reissued |

## Impact

No incorrect return was submitted. Two internal management reports were circulated with the incorrect figure and recalled. The incident is a BCBS 239 accuracy exception and is recorded in the compliance mapping.

## Root cause

The new product code mapped to a default category that the inflow calculation excluded. The pipeline's data quality rules checked completeness and format but had no reconciliation rule between Tributary and Anchor totals for the category.

## What went well

An analyst's reconciliation instinct caught the variance, and the Data Governance Office used the data incident process from the *Data Governance Policy*.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add automated reconciliation between Tributary and Anchor for return inputs | Head of Data and Analytics (including AI) | 2026-11-30 |
| New product codes require a data impact check before pipeline release | Chief Data and Analytics Officer | 2026-10-31 |
| Report data incident to the Data and AI Governance Council | Data Governance Office | 2026-10-14 |
