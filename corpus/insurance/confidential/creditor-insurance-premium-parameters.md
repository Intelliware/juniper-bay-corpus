---
title: "Creditor Insurance Premium Calculation: Parameter Schedule"
id: creditor-insurance-premium-parameters
division: insurance
classification: confidential:insurance
doc_type: parameter-schedule
owner: "Head of Creditor Insurance"
version: "2.2"
effective: 2026-03-23
review: 2026-09-23
summary: "Current age-band factors, minimum premium and joint coverage rules for creditor insurance, with the base rates and maximum insured amounts they are applied to."
systems: [creditor-link, lifeline]
products: [creditor-mortgage, creditor-loc, card-balance-protection]
policies: [insurance-distribution]
refers_to: [creditor-insurance-premium, creditor-mortgage-pricing-and-parameters, creditor-loc-pricing-and-parameters, card-balance-protection-pricing-and-parameters]
related: [insurance-risk-committee-minutes-2026-05, insurance-business-plan-fy2027, creditor-insurance-fair-treatment-review-status-report]
---

# Creditor Insurance Premium Calculation: Parameter Schedule

## Purpose and status

This schedule holds the calibrated parameters for *Creditor Insurance Premium Calculation* that are not in the product pricing documents. The base rates and maximums are owned by the product documents and are repeated here only so that the worked example is complete: Mortgage Protection Insurance charges CAD 0.47 per CAD 1,000 of insured balance monthly for life only and CAD 0.69 for life and disability, with joint cover at 1.78 times the single-life rate and a maximum insured balance of CAD 1,000,000 per person; Loan and Line Protection charges CAD 0.34 per CAD 100 for life, CAD 0.78 for life and disability and CAD 1.12 with job loss, with maximum insured balances of CAD 265,000 per loan or line and CAD 412,000 per client; Card Balance Protection costs 0.89% of the month-end statement balance, up to CAD 15,500 per cardholder. Creditor Link and Lifeline carry copies, and Actuarial confirms the match after each change.

## Age-band factors

The factors apply to the base rates of Mortgage Protection Insurance and Loan and Line Protection. The base rates correspond to the age band 35 to 44. Card Balance Protection is not age banded.

| Age at enrolment | Factor | Previous factor |
|---|---|---|
| 18 to 34 | 0.78 | 0.82 |
| 35 to 44 | 1.00 | 1.00 |
| 45 to 54 | 1.32 | 1.28 |
| 55 to 64 | 1.71 | 1.62 |

Effective 2026-03-23, approved by the Insurance Risk and Conduct Committee on the Appointed Actuary's recommendation. The change follows the FY2026 experience study, which showed higher claims at older ages than the earlier factors assumed, and is neutral to total premium at the current age mix.

## Other parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Minimum monthly premium | CAD 2.40 | 2026-03-23 | CAD 2.00 | Head of Creditor Insurance | Covers the fixed cost of billing and reporting a policy |
| Joint coverage age band | age band of the older borrower | 2026-03-23 | average age | Appointed Actuary | Joint claims are driven by the older borrower |
| Age-band reset | at mortgage renewal or line review | 2026-03-23 | at enrolment only | Insurance Risk and Conduct Committee | Keeps premiums in step with age |

## Review triggers

Reviewed every six months and after each annual experience study. An earlier review follows a complaint-rate breach of the escalation trigger, a premium feed rejection above the committee's trigger, a regulatory change to creditor insurance pricing or disclosure, or a claims ratio outside the pricing band for a product.

## Worked example with current values

- Mortgage Protection, life and disability, single borrower aged 52 (band 45 to 54, factor 1.32), balance CAD 412,000, in Ontario. Premium = 412 × 0.69 × 1.32 = CAD 375.25. With 8% tax, the premium billed is CAD 405.27.
- Joint life-only cover with the older borrower aged 41 (band 35 to 44, factor 1.00), same balance: 412 × 0.47 × 1.00 × 1.78 = CAD 344.68, or CAD 372.25 with tax.
- Loan and Line Protection with life, disability and job loss, borrower aged 58 (factor 1.71), balance CAD 21,500: 215 × 1.12 × 1.71 = CAD 411.77 before tax.
- A borrower aged 30 with life-only cover on a line of CAD 290,000: the insured balance is capped at CAD 265,000. Premium = 2,650 × 0.34 × 0.78 = CAD 702.78 before tax.
- Card Balance Protection on a statement balance of CAD 6,300: 6,300 × 0.89% = CAD 56.07. No age band applies.

## Governance

Changes are proposed by the Head of Creditor Insurance with Actuarial, reviewed by the Insurance Risk and Conduct Committee and approved as shown. The Head of Insurance Distribution Compliance confirms disclosure. Staff must not discuss age-band factors with clients.
