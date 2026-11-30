---
title: "Business Account Analysis Billing and Adjustments"
id: sop-account-analysis-billing
division: commercial
classification: internal
doc_type: sop
owner: "Head of Cash Management Services"
version: "1.8"
effective: 2026-01-26
review: 2027-01-26
summary: "How the monthly account analysis is run and checked, fees are billed or waived, rate changes applied and client queries resolved."
systems: [portside, tidewater]
policies: [fair-treatment]
refers_to: [cash-management-account-analysis, cash-management-account-analysis-parameters]
related: [cash-management-operating-guide, commercial-cash-management-services-procedure, cash-management-pricing-and-parameters, sop-cash-management-onboarding]
---

# Business Account Analysis Billing and Adjustments

## Purpose

Business clients with cash management services receive a monthly account analysis statement that shows the services used, the fees due and any earnings credit applied to the balances they hold. This procedure describes how Cash Management Operations runs the analysis, checks it, bills clients and corrects mistakes.

## Scope

Business clients on analysed accounts in Tidewater with services delivered through Portside. Accounts on a flat monthly plan are billed by Tidewater directly and are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Account Analysis Analyst | Runs the analysis, reviews exceptions, posts adjustments |
| Treasury Services Officer | Handles client queries and fee waiver requests |
| Relationship Manager | Sponsors waivers and rate changes for their clients |
| Head of Cash Management Services | Approves waivers above officer and relationship manager authority |
| Finance Revenue Accounting | Reconciles billed fees to Anchor |

## Trigger and frequency

The analysis runs on the second business day after month end, once the statement cycle closes in Tidewater. Rate changes take effect on the first day of a cycle.

## Before you start

Closed balances and the service volume feed from Portside, the current fee schedule and earnings credit rate loaded in the analysis tool, and any client-specific pricing agreements.

## Procedure

1. **Confirm the feeds.** The Analyst checks that the Tidewater balance file and the Portside volume file have both loaded for the month and that record counts agree to control totals. If a feed is missing the run is held.
2. **Run the analysis.** The Analyst starts the monthly run. For each client the tool applies the calculation in *Business Account Analysis and Earnings Credit*: average collected balances, the earnings credit, service volumes times unit prices and the net fee or surplus.
3. **Review exceptions.** The tool lists exceptions: a fee swing from last month beyond a tolerance, a client with no service activity, a client with negative collected balances and a missing price. The Analyst resolves or explains each exception in the tool. Tolerances and rates are in the *Business Account Analysis and Earnings Credit: Parameter Schedule*.
4. **Second review.** A second Analyst reviews all exceptions that change a fee and a sample of the remaining clients before release.
5. **Release statements.** The statements are published to clients in Portside the third business day, and the fee is debited from the nominated account in Tidewater two business days later.
6. **Handle queries.** Clients query a fee through their Relationship Manager or the cash management help desk. The Treasury Services Officer re-checks the service counts against Portside and either explains the charge or raises an adjustment.
7. **Waivers.** A Relationship Manager may request a waiver of a fee for a reason such as a service failure or a pricing promise. The officer records the request, and waivers within each role's authority are approved in the tool. Authority levels are in the *Cash Management Services: Pricing and Risk Parameters*; above them the Head of Cash Management Services decides.
8. **Correct errors.** If the bank has overcharged, the Analyst posts a credit adjustment in the next cycle's run, or immediately where the error is large, and the Treasury Services Officer writes to the client. The root cause is coded for monthly review.
9. **Apply rate changes.** When Treasury changes the earnings credit rate, the Analyst updates the table, runs a test client set and has a second Analyst confirm results before the next cycle.
10. **Reconcile.** Finance Revenue Accounting reconciles total billed fees to the Anchor revenue entry by the sixth business day.

## Controls

- Run held until control totals match.
- Maker-checker on exceptions that change a fee, and on all adjustments.
- Waivers recorded with approver; the tool refuses a waiver above the authority entered for the user.
- Monthly report of waivers by Relationship Manager to the Head of Cash Management Services.

## Exceptions and escalation

A systemic error (more than a handful of clients affected) is reported the same day to the Head of Cash Management Services and Finance. A client alleging unfair charging is handled under the *Complaint Handling Policy*.

## Records

Run logs, exception notes, adjustment approvals and statements are retained under the *Records Management and Retention Policy*.

## Service levels and measures

Statements by business day 3; billing accuracy rate; adjustments per 1,000 clients; queries resolved within five business days.

## Related documents

*Cash Management Services: Staff Operating Guide*; *Cash Management Services: Unit Overview*; *Cash Management Service Onboarding*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.7 | 2025-01-27 | Added second analyst sample | Head of Cash Management Services |
| 1.8 | 2026-01-26 | Reconciliation moved to day 6 | Head of Cash Management Services |
