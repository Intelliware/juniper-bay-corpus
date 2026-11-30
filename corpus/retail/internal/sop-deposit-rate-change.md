---
title: "Deposit Rate Change Implementation"
id: sop-deposit-rate-change
division: retail
classification: internal
doc_type: sop
owner: "Head of Everyday Banking and Deposits"
version: "1.6"
effective: 2026-05-04
review: 2027-05-04
summary: "How an approved change to a savings or GIC rate is loaded in Tidewater, published on Shorefront and branch rate sheets, notified to clients and tested after go-live."
systems: [tidewater, webbank]
products: [everyday-savings, high-interest-savings, gic]
policies: [change-mgmt-standard, fair-treatment]
refers_to: [deposit-interest-accrual, deposit-interest-accrual-parameters]
related: [everyday-savings-pricing-and-parameters, high-interest-savings-pricing-and-parameters, gic-pricing-and-parameters, personal-fee-guide, sop-gic-maturity-and-redemption]
---

# Deposit Rate Change Implementation

## Purpose

When the bank changes a posted deposit rate, the new rate must reach the core system, the website, the branches and the client at the same time and in the right order. This procedure describes the steps from approval through the post-change accrual test.

## Scope

Posted-rate changes on personal savings accounts and GIC rate sheets, including promotional rates. Changes to a fee, the product design or the interest method are outside scope and follow the *New Product and Initiative Approval Policy*.

## Roles

| Role | Responsibility |
|---|---|
| Product Manager, Deposits | Raises the rate change request and owns the content |
| Retail Pricing Committee | Approves the rate within its mandate |
| Deposit Operations Analyst | Loads the rate table in Tidewater |
| Digital Content Specialist | Publishes the rate on Shorefront |
| Branch Network Communications | Issues the branch rate sheet |

## Trigger and frequency

An approved rate decision, normally effective on a Monday. Promotional changes follow the campaign's start date.

## Procedure

1. **Submit the request.** The Product Manager completes the rate change form giving product, tier, old and new rate, effective date and the approval reference. The approval is the minute or delegated decision under the pricing governance described in the product's *Pricing and Risk Parameters* document.
2. **Pre-check.** The Deposit Operations Analyst confirms the approval exists, the effective date is a business day and the new rate lies within the approved range.
3. **Stage in Tidewater.** The analyst enters the new rate in the staging table with the effective date. A second analyst compares the staging table to the request line by line and signs it off in the change record.
4. **Prepare the notice.** For a rate cut on a product the client holds, the notice must reach the client before the change; the Product Manager drafts the text and Compliance approves it at least seven days before the effective date. Increases need no advance notice.
5. **Send the notice.** On the notice date, Signal Flag sends the notice to affected clients and Tidewater logs the batch count.
6. **Prepare the public rates.** The Digital Content Specialist stages the new rates in Shorefront and the Branch Network Communications team prepares the rate sheet. Both are held until 06:00 ET on the effective date.
7. **Go live.** At 06:00 ET on the effective date the analyst activates the table. Shorefront publication follows within 15 minutes, and branches receive the sheet by email and in the intranet before opening.
8. **Test accrual.** At close of business the analyst selects a sample accounts per tier, computes one day's interest with the *Deposit Interest Accrual* method and compares it with Tidewater's accrued amount. The sample covers each tier boundary.
9. **Resolve differences.** A difference above one cent per account is investigated the same day. If the rate was loaded wrongly, the analyst reverses and reloads under emergency change and the correction is applied to accrued interest.
10. **Close.** The Team Lead signs the closeout record listing the test result and the date the rates were published.

## Controls

- Maker-checker on every rate load.
- Rate tables can be changed only through change management; direct database updates are blocked.
- Reconciliation of Shorefront, the branch sheet and Tidewater on the effective date.
- Notice text is approved by Compliance.

## Exceptions and escalation

If the website or branch sheet cannot be updated by 06:00 ET, the Head of Everyday Banking and Deposits decides whether to delay the go-live. A published rate that differs from the system rate is treated as a client-impacting error and escalated to Compliance the same day.

## Records

Requests, approvals, staging sign-offs, notices and test results are kept under the *Records Management and Retention Policy*.

## Service levels and measures

- Rate loaded and verified before 06:00 ET on the effective date.
- Notices delivered at least the required number of days before a cut.
- Zero published-rate discrepancies.

## Related documents

*Everyday Savings: Pricing and Risk Parameters*, *High Interest Savings: Pricing and Risk Parameters*, *GIC Maturity, Renewal and Early Redemption*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.5 | 2025-07-14 | Added tier-boundary sample | Head of Everyday Banking and Deposits |
| 1.6 | 2026-05-04 | Added Shorefront publication step | Head of Everyday Banking and Deposits |
