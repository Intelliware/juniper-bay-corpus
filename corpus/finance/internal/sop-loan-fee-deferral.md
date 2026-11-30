---
title: "Loan Fee and Cost Deferral"
id: sop-loan-fee-deferral
division: finance
classification: internal
doc_type: sop
owner: "Head of Accounting Policy"
version: "2.1"
effective: 2026-03-09
review: 2027-03-09
summary: "How deferrable loan fees and directly attributable costs are identified, amortized through the effective interest method, updated for behavioural life and trued up each quarter."
systems: [anchor, keelson, mooring-servicing]
policies: [accounting-policy-manual]
refers_to: [effective-interest-rate, effective-interest-rate-parameters]
related: [accounting-policy-manual, finance-accounting-policy-procedure, ifrs-compliance-mapping, sop-month-end-close, sop-quarterly-ecl-run]
---

# Loan Fee and Cost Deferral

## Purpose

Under IFRS 9, fees that are an integral part of a loan's yield, and the costs of originating it, are not recognized when they are paid or received. They are spread over the loan's expected life as part of its interest income. This procedure explains how the bank captures those items and amortizes them.

## Scope

Retail and commercial loans, mortgages and lines of credit held at amortized cost, including loans sold later to other entities if held at origination. It covers origination fees, commitment fees that will likely lead to a loan, broker and referral commissions, and other costs paid to third parties that are directly attributable to a loan. Fees for services performed over a period are recognized as that service is delivered.

## Roles

| Role | Responsibility |
|---|---|
| Product accountant | Defines the treatment for each product and fee |
| Loan operations analyst | Confirms that systems tag the fee types correctly |
| Finance systems analyst | Runs the amortization in Anchor and checks feeds |
| Head of Accounting Policy | Approves policies, behavioural life assumptions and the true-up |
| Head of Financial Reporting | Reviews the entries at close |

## Trigger and frequency

Fees and costs are captured when a loan is funded. Amortization runs monthly after the loan system cut-off. The behavioural life assumptions are updated at least annually, and the true-up is done each quarter.

## Procedure

1. When a new product or fee is introduced, the product accountant decides whether it is deferrable using the criteria in the *Accounting Policy Manual*, and records the decision in the fee classification table.
2. Loan operations configures the fee code in Keelson for consumer loans or Mooring Servicing for mortgages so that deferrable fees and costs are tagged at origination.
3. At each month end, the finance systems analyst receives the origination feed from each loan system and checks that the number of fundings agrees with the loan system's control total.
4. The analyst loads the deferrable amounts to the loan-level record in Anchor, with the funding date, the amount, the sign (fee or cost) and the loan's contractual terms.
5. Anchor calculates the effective interest rate on each loan or pool of similar loans, using the expected cash flows, and the period's amortization, according to the *Effective Interest Rate Method for Loan Fees and Costs* methodology.
6. The analyst reviews the monthly amortization against the prior month and the expected pattern. Large movements are investigated.
7. The analyst posts the interest income adjustment through the standard accounting template, and reconciles the unamortized balance to the deferred fee control account in Anchor.
8. When a loan is repaid early, modified or written off, the system accelerates the remaining balance to income or cost, and the analyst checks a sample of these entries each month.
9. Each year, the product accountant analyzes actual prepayment and renewal behaviour from the loan systems, proposes updated behavioural lives for each product and presents them to the Head of Accounting Policy.
10. Once approved, the analyst updates the assumptions in Anchor and records the date and the reason. The effect on past loans is dealt with through the quarterly true-up.
11. Each quarter, the analyst re-estimates the expected cash flows for pools with changes, calculates the cumulative catch-up adjustment and prepares the entry for review.
12. The Head of Accounting Policy reviews the true-up calculation and the supporting analysis, and the Head of Financial Reporting approves the entry in line with the manual journal process.

## Controls

- Fee classification table approved by Accounting Policy and reviewed annually.
- Funding counts reconciled to the loan systems at each month end.
- Unamortized balances reconciled monthly in Anchor.
- Assumption changes approved and dated; Internal Audit tests them annually.

## Exceptions and escalation

A loan system that cannot tag a fee is corrected before the next cut-off, and the item is added manually with approval. A true-up above the review level in the parameter schedule is reported to the Chief Financial Officer and to the Audit Committee if it is material. Disagreement between the business and Accounting Policy on a fee goes to the Head of Accounting Policy.

## Records

Classification decisions, assumption papers and true-up calculations are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Reconciliations completed at WD +3; true-ups posted by quarter-end close; number of manual fee entries.

## Related documents

*Effective Interest Rate Method for Loan Fees and Costs*; its parameter schedule; *Accounting Policy Manual*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 2.0 | 2025-09-08 | Behavioural life review annual | Head of Accounting Policy |
| 2.1 | 2026-03-09 | Quarterly true-up step | Chief Financial Officer |
