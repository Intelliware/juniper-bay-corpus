---
title: "Card Statement Cycle and Interest Charge Review"
id: sop-card-statement-and-interest-review
division: retail
classification: internal
doc_type: sop
owner: "Head of Card Services"
version: "2.0"
effective: 2026-02-09
review: 2027-02-09
summary: "How each statement cycle is cut, how interest and minimum payments are tested on a sample, how disclosures are checked and how statements are reprinted or corrected."
systems: [cardinal]
products: [credit-card, cash-back-card, travel-rewards-card, low-rate-card, secured-card]
policies: [fair-treatment, records-retention]
refers_to: [card-interest-and-grace-period, card-interest-and-grace-period-parameters, card-minimum-payment-and-allocation, card-minimum-payment-and-allocation-parameters]
related: [sop-card-interest-reversal, sop-card-limit-increase-consent, credit-card-operating-guide, personal-fee-guide]
---

# Card Statement Cycle and Interest Charge Review

## Purpose

Statements are how clients see what they owe and what they were charged. This procedure keeps the cycle run accurate: that interest and minimum payments agree with the published methods, that mandatory disclosures are present and that errors are fixed quickly.

## Scope

Every personal credit card cycle processed in Cardinal. The calculation rules themselves are in *Credit Card Interest and Grace Period* and *Credit Card Minimum Payment and Payment Allocation*; this procedure is about running and checking them.

## Roles

| Role | Responsibility |
|---|---|
| Card Cycle Operator | Runs the cycle jobs and monitors them |
| Card Validation Analyst | Recalculates the sample independently |
| Card Operations Team Lead | Reviews the validation result and approves release |
| Statement Production Coordinator | Manages print and electronic delivery |
| Head of Card Services | Approves corrections affecting more than one account |

## Trigger and frequency

Cardinal cuts statements for each billing cycle group every business day. The validation sample is drawn after each cycle cut and before release to delivery.

## Before you start

Have the sample plan for the month and the published tolerance in *Credit Card Interest and Grace Period: Parameter Schedule*. Check the cycle calendar for holidays that move a due date.

## Procedure

1. **Start the cycle.** The Card Cycle Operator launches the cycle cut job in Cardinal at the scheduled time and confirms completion messages.
2. **Check control totals.** Compare accounts processed, total interest posted and total fees posted against the previous cycle of the same group; investigate any movement outside the normal range.
3. **Draw the sample.** The Card Validation Analyst draws accounts across balance types: full-payers, revolvers, cash advance users, balance transfer holders and accounts with partial payments.
4. **Recalculate interest.** For each sampled account, rebuild the daily balances, apply the grace-period test and the daily rate by balance type, and compare to the Cardinal figure to the cent.
5. **Recalculate minimum payment.** Rebuild the minimum payment and check that payment allocation above the minimum went first to the highest-rate balance.
6. **Check dates.** Confirm the due date is at least 21 days after the statement date, as the Bank Act requires, and that the grace period shown matches the product.
7. **Check disclosures.** On a sample of rendered statements, confirm the statement shows the amount to pay to avoid interest, the interest charged by type, and the repayment estimate for minimum payments.
8. **Record results.** Differences are logged in the validation workbook with a cause code: rate table, day count, rounding, allocation or data.
9. **Approve release.** If the sample is clean, the Card Operations Team Lead approves delivery. If any difference exceeds tolerance, hold the group and go to Exceptions.
10. **Deliver.** The Statement Production Coordinator releases electronic statements to Shorefront and Gull, and mail to the print vendor queue, and confirms counts.
11. **Reprint and correct.** For a client request, reprint from Cardinal the same day and mark it as a copy. If a statement was wrong, correct it in Cardinal, issue a corrected statement and refund any excess interest.

## Controls

- Independent recalculation by someone who did not run the cycle.
- Release is blocked in Cardinal until a Team Lead approval is recorded.
- Rate tables are compared to the approved table before every month end cycle.
- Quarterly review of the validation sample size by the Head of Card Services.

## Exceptions and escalation

A systematic difference is held, the Team Lead informs the Head of Card Services within the hour, and the cause is fixed before release. If statements already left, the Head decides on a mass correction and Compliance decides on any regulatory notice. Single-account errors follow *Interest and Fee Reversal Requests*.

## Records

Validation workbooks, control totals, approvals and correction logs are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Statements released on their scheduled day; reprints the same business day. Measures: sample error rate, corrected statements, held cycles and late deliveries.

## Related documents

*Credit Card Interest and Grace Period*; *Credit Card Minimum Payment and Payment Allocation*; *Interest and Fee Reversal Requests*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.9 | 2025-06-30 | Added allocation check | Head of Card Services |
| 2.0 | 2026-02-09 | Disclosure sample at step 7 | Head of Card Services |
