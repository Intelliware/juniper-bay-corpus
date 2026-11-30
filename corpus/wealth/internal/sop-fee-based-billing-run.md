---
title: "Quarterly Fee-Based Billing Run and Corrections"
id: sop-fee-based-billing-run
division: wealth
classification: internal
doc_type: sop
owner: "Head of Wealth Operations"
version: "2.2"
effective: 2026-04-20
review: 2027-04-20
summary: "How the quarterly fee-based account billing run is prepared, executed and checked, and how fee corrections and client refunds are handled."
systems: [ballast, tiller]
policies: [suitability-standard, fair-treatment]
refers_to: [fee-based-account-billing, fee-based-account-billing-parameters]
related: [full-service-brokerage-operating-guide, wealth-wealth-operations-procedure, sop-performance-reporting, full-service-brokerage-pricing-and-parameters]
---

# Quarterly Fee-Based Billing Run and Corrections

## Purpose

Fee-based clients pay an asset-based fee for advice and service, accrued daily and billed in arrears each quarter. A billing error is a direct client harm and a regulatory reporting problem. This procedure covers the checks before the run, the run itself, review of exceptions and the correction and refund of errors.

## Scope

Fee-based accounts in Full-Service Brokerage and the managed programmes in Ballast and Tiller. Trailing commissions, trading commissions and fund management fees are out of scope.

## Roles

| Role | Responsibility |
|---|---|
| Billing Analyst | Prepares data, runs the billing, reviews exceptions |
| Billing Reviewer | Independent review of results and approvals of the release |
| Advisor | Confirms fee schedule exceptions and handles client questions |
| Regional Director, Wealth | Approves fee discounts within authority |
| Head of Wealth Operations | Approves release of the run and large refunds |
| Finance Revenue Accounting | Reconciles fee revenue to Anchor |

## Trigger and frequency

Quarterly, in the first week after each calendar quarter end. Daily accruals are computed throughout the quarter.

## Before you start

The household structure as of quarter end, the approved fee schedules by programme (the *Fee-Based Account Billing* methodology) and the *Fee-Based Account Billing: Parameter Schedule*, the list of approved discounts and any pending fee changes.

## Procedure

1. **Freeze the data.** On quarter-end plus one day the Billing Analyst freezes positions, valuations and account closures in Ballast for the billing date.
2. **Run pre-billing checks.** The Analyst runs the pre-billing report: accounts without a fee schedule, new accounts with partial periods, valuation gaps, accounts with stale prices, and accounts excluded by rule (such as in-house funds that already carry a management fee).
3. **Fix the data.** Each exception is cleared by the owning team; prices are refreshed from the pricing source and missing schedules are set by the Advisor with Operations. Fixes are logged.
4. **Confirm householding.** The Analyst checks that household links are current: new spouse accounts, closed accounts and clients who have asked to be billed separately. The tier is set on the household total.
5. **Run the billing.** The Analyst runs billing in Ballast. The system sums daily fee accruals for the quarter, applies the tiered schedule, the minimum fee, discounts and sales tax at the client's provincial rate, and allocates the fee back to accounts.
6. **Review results.** The Analyst reviews exceptions: fees that are more than a tolerance above or below the previous quarter, effective rates outside the approved range, fees greater than the cash available and registered accounts needing a separate payment source.
7. **Second review.** The Billing Reviewer checks a sample and all exceptions above tolerance, and agrees the total billed to the daily accrual control total.
8. **Approve release.** The Head of Wealth Operations approves the release in Ballast. Debits post on the following business day, and registered plan fees are taken from the plan or an approved source.
9. **Notify.** Signal Flag sends the standard billing notice and the fee appears on the statement.
10. **Correct errors.** If a client was overcharged, the Billing Analyst prepares a correction with the cause, the period, the amount and interest if the policy requires it; the Reviewer checks it; and refunds above the Billing Analyst's limit need Head of Wealth Operations approval. The refund is credited with a plain-language letter.
11. **Root cause.** Every correction is coded, and a repeat cause is reported to the Head of Wealth Operations monthly.

## Controls

- Totals reconciled: accrued fees, billed fees and revenue booked in Anchor.
- Maker-checker on release and on every correction.
- A run cannot be released with open pre-billing exceptions above a threshold.
- Annual review of fee schedules against the best-interest and fee disclosure requirements.

## Exceptions and escalation

An error affecting more than a handful of accounts is reported the same day to the Head of Wealth Operations and Wealth Compliance, and considered a breach under the compliance reporting process.

## Records

Pre-billing reports, run logs, approvals and correction packages are retained in Ballast and Archive Bay under the *Records Management and Retention Policy*.

## Service levels and measures

Billing released by business day 10; number of corrections per 10,000 accounts; refunds issued within ten business days of detection; reconciliation breaks cleared before release.

## Related documents

*Full-Service Brokerage Account: Staff Operating Guide*; *Wealth Operations: Unit Overview*; *Annual Client Performance and Fee Reports*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.1 | 2025-04-21 | Householding check added | Head of Wealth Operations |
| 2.2 | 2026-04-20 | Release approval clarified | Head of Wealth Operations |
