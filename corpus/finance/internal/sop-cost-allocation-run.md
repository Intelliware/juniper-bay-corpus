---
title: "Monthly Cost Allocation Run"
id: sop-cost-allocation-run
division: finance
classification: internal
doc_type: sop
owner: "Head of Management Reporting"
version: "2.6"
effective: 2026-06-22
review: 2027-06-22
summary: "How Management Reporting collects driver data, runs the monthly allocation of shared costs, reviews variances and obtains business sign-off."
systems: [anchor, ledgerline]
policies: [accounting-policy-manual]
refers_to: [cost-allocation, cost-allocation-parameters, segment-profitability, segment-profitability-parameters]
related: [sop-month-end-close, finance-financial-planning-and-analysis-procedure, accounting-policy-manual, finance-operating-model]
---

# Monthly Cost Allocation Run

## Purpose

Enterprise functions such as technology, operations, premises and human resources serve every business. This procedure shows how their costs are moved each month to the segments and products that use them, so that segment profit reflects the resources consumed.

## Scope

All shared cost pools in Anchor that are allocated under the *Cost Allocation to Business Segments* methodology, and the reporting of segment results under *Segment Profitability and Attributed Capital*. Direct costs of a business are not allocated.

## Roles

| Role | Responsibility |
|---|---|
| Allocation analyst (Management Reporting) | Runs the allocation and reviews results |
| Driver data owners | Supply volumes: headcount, tickets, accounts, transactions, space |
| Business finance partner | Reviews the business's share and signs it off |
| Head of Management Reporting | Approves the run and any methodology exception |
| Cost pool owner | Explains the pool's cost and the driver |

## Trigger and frequency

Monthly, at WD +3 of the close calendar. Driver data is refreshed quarterly, except where a pool uses monthly volumes.

## Before you start

Check that the driver table version in Anchor matches the one approved in the parameter schedule and that pool costs for the month are posted.

## Procedure

1. The allocation analyst confirms that the cost pools are final for the month in Anchor, and that the support-function accruals are posted.
2. The driver data owners send their volumes by the checklist date. The analyst loads them in Ledgerline and compares them with the prior period.
3. The analyst investigates driver volumes that moved sharply, with the data owner, before the run.
4. The analyst runs the step-down allocation. Support-to-support costs are allocated first in the order defined in the methodology, then to segments, and then to products.
5. The analyst checks that total costs before and after allocation are equal and that each pool is fully allocated, with no remaining balance.
6. The analyst prepares a variance analysis against the prior month and budget, by segment and pool. Variances above the review level are explained by cause: volume, rate, mix or a driver change.
7. The business finance partner for each segment reviews its allocation, challenges driver data it can verify, and either signs it off or raises a dispute.
8. For a dispute, the analyst and the partner review the driver data and methodology. If the data is wrong, the analyst corrects the run. If the dispute is about methodology, it goes to the Head of Management Reporting and is handled through the methodology change process, not by changing numbers.
9. The Head of Management Reporting approves the final run.
10. The analyst posts the allocation entries to Anchor, which are approved under the *Manual Journal Entry Preparation and Approval* procedure when posted manually, and publishes segment results.
11. The analyst archives the driver data, the run, the variance analysis and the sign-offs.

## Controls

- Pool costs before and after allocation reconcile to the ledger.
- Driver tables versioned and approved.
- Business sign-off required each month.
- No driver or rate changes without approval under the parameter schedules.

## Exceptions and escalation

If driver data is late, the analyst uses the prior period's data, flags it and reruns when the data arrives. Late corrections that change a segment's result beyond the review level are approved by the Head of Management Reporting and reported to the Chief Financial Officer.

## Records

Run files, driver data and sign-offs are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Run completed on its calendar day; share of drivers delivered on time; disputes raised and resolved; variance explanations complete.

## Related documents

*Cost Allocation to Business Segments: Parameter Schedule*; *Segment Profitability and Attributed Capital: Parameter Schedule*; *Month-End and Quarter-End Close*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.5 | 2025-11-10 | Dispute path clarified | Head of Management Reporting |
| 2.6 | 2026-06-22 | Driver table versioning | Chief Financial Officer |
