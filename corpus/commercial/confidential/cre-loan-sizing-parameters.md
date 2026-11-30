---
title: "Commercial Real Estate Loan Sizing: Parameter Schedule"
id: cre-loan-sizing-parameters
division: commercial
classification: confidential:commercial
doc_type: parameter-schedule
owner: "Head of Commercial Real Estate"
version: "2.1"
effective: 2026-04-06
review: 2026-10-06
summary: "Current loan-to-value, debt service coverage and debt yield limits by property type, plus construction and underwriting parameters for commercial real estate loan sizing."
systems: [fathom, sextant]
products: [cre-lending]
policies: [wholesale-credit-policy]
refers_to: [cre-loan-sizing, cre-lending-pricing-and-parameters]
related: [commercial-credit-forum-minutes-2026-05, commercial-credit-forum-terms-of-reference, commercial-quarterly-review-fy2026-q2]
---

# Commercial Real Estate Loan Sizing: Parameter Schedule

## Purpose and status

This schedule holds the calibrated sizing parameters for *Commercial Real Estate Loan Sizing*. The industrial and necessity retail row carries the headline limits (64.5% loan-to-value and 1.22x debt service coverage) set in *Commercial Real Estate Lending: Pricing and Risk Parameters*; the other property types and the debt yield test are set here. Fathom holds copies, and the Head of Commercial Real Estate confirms the match after each change. Limits for office properties may be reduced further by the Commercial Credit Forum for stress scenarios, as recorded in its minutes.

## Limits by property type

| Property type | Maximum LTV | Minimum DSCR | Minimum debt yield |
|---|---|---|---|
| Industrial and necessity retail | 64.5% loan-to-value | 1.22x debt service coverage | 8.15% |
| Multifamily (purpose-built rental) | 69.5% | 1.17x | 7.35% |
| Other retail | 59.5% | 1.29x | 9.25% |
| Office | 55.5% | 1.38x | 10.35% |

Effective 2026-04-06 for all rows, approved by the Commercial Credit Forum (office rows by the Senior Credit Committee). Previous values: industrial 66.0%, 1.20x and 8.00%; multifamily 70.0%, 1.15x and 7.25%; other retail 61.0%, 1.25x and 9.00%; office 58.0%, 1.30x and 9.75%. The rationale is the higher cost of refinancing risk after the FY2026 rate repricing, and weaker office leasing.

## Other parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Construction loan-to-cost | 71.5% | 2026-04-06 | 72.5% | Commercial Credit Forum | Cost overruns in FY2026 draws |
| Interest reserve lease-up allowance | 4 months beyond construction | 2026-04-06 | 3 months | Commercial Credit Forum | Lease-up took longer in two recent projects |
| Pre-sales before first condominium advance | 68% of units presold | 2026-01-06 | 65% | Chief Commercial Credit Officer | Set in the product parameters |
| Vacancy floor | 5.75% | 2026-04-06 | 5.0% | Commercial Credit Forum | Through-the-cycle vacancy |
| Management fee floor | 3.25% of effective gross income | 2026-04-06 | 3.0% | Commercial Credit Forum | Third-party fee levels |
| Sizing amortization, maximum | 27 years | 2026-04-06 | 30 years | Commercial Credit Forum | Limits balloon risk |
| Stress floor on the underwriting rate | 6.65% | 2026-04-06 | 6.25% | Senior Credit Committee | Protects against refinancing at higher rates |

## Review triggers

Reviewed every six months. An earlier review follows a commercial real estate sector limit change, a rise in watch-list exposure above plan in any property type, a change in the appraisal panel's average capitalization rates of more than 40 basis points, or a Model Risk Committee finding on the sizing calculator.

## Worked example with current values

A purpose-built rental building has gross potential rent of CAD 3,000,000, actual vacancy of 3.0% and other income of CAD 80,000. The note rate is 5.40%, the appraisal capitalization rate is 4.85% and the borrower requests 30-year amortization.

- The vacancy floor of 5.75% overrides actual vacancy: effective gross income = 3,000,000 × 0.9425 + 80,000 = CAD 2,907,500.
- The management fee floor is 3.25% of that, CAD 94,494. Operating costs and taxes are 1,010,000 and the replacement reserve is 150,000. NOI = CAD 1,653,006. Value = CAD 34,082,603.
- The underwriting rate is the greater of 5.40% and the 6.65% stress floor, so 6.65%. Amortization is limited to 27 years. The loan constant is 7.982%.
- Loan by LTV = 69.5% × 34,082,603 = 23,687,409. Loan by DSCR = (1,653,006 ÷ 1.17) ÷ 0.07982 = 17,700,276. Loan by debt yield = 1,653,006 ÷ 0.0735 = 22,489,881.
- The maximum loan is the DSCR result, CAD 17,700,276, rounded down to CAD 17,700,000. Implied LTV is 51.9% and debt yield 9.3%.

For a construction project with costs of CAD 24,000,000, a 7.35% construction rate, an average drawn share of 55% and 24 months of build: the interest period is 24 + 4 = 28 months, k = 0.55 × 0.0735 × 28 ÷ 12 = 0.09433, and Loan = 0.715 × 24,000,000 ÷ (1 − 0.715 × 0.09433) = CAD 18,401,008, including an interest reserve of CAD 1,735,675.

## Governance

Changes are proposed by the Head of Commercial Real Estate, reviewed by the Commercial Credit Forum and approved as shown. Staff must not share these limits outside the bank.
