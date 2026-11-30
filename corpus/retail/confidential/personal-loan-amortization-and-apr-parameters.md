---
title: "Personal Loan Amortization and Cost of Borrowing: Parameter Schedule"
id: personal-loan-amortization-and-apr-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Personal Lending"
version: "2.1"
effective: 2026-09-01
review: 2027-03-01
summary: "Current personal loan rate grid by risk tier and term and maximum loan amount by tier."
systems: [keelson]
products: [personal-loan, personal-loc]
refers_to: [personal-loan-amortization-and-apr, personal-loan-pricing-and-parameters]
related: [personal-loan-pricing-and-parameters, personal-loc-pricing-and-parameters, sop-personal-loan-funding, retail-credit-policy-limits-schedule]
---

# Personal Loan Amortization and Cost of Borrowing: Parameter Schedule

This schedule holds the current calibrated values for the *Personal Loan Amortization and Cost of Borrowing* methodology. The tier margins over the Treasury funding rate of 2.40 and 3.95 percentage points, the auto-decline cut-off of 560, the maximum term of 84 months and the maximum unsecured exposure per client are set in *Personal loan: Pricing and Risk Parameters* and are the basis of the grid below. All figures are fictional and illustrative.

## Rate grid

Rates are nominal annual rates compounded monthly, fixed for the term, in force from 1 September 2026. Tier A is a bureau score of 720 and above, tier B 640 to 719 and tier C the referred and approved band of 560 to 639, which adds a premium of 2.35 points to the tier B rate.

| Term | Tier A | Tier B | Tier C | Previous tier A rate |
|---|---|---|---|---|
| 12 to 36 months | 6.99% | 8.54% | 10.89% | 7.14% |
| 37 to 60 months | 7.14% | 8.69% | 11.04% | 7.29% |
| 61 to 84 months | 7.34% | 8.89% | 11.24% | 7.49% |

The Retail Pricing Committee approved the grid after the Treasury funding rate fell. A branch manager may discount a loan by up to 0.25 percentage points under the *Retail Pricing Exception Authorities*, and the rate may not go below the funding floor.

## Maximum loan amounts

| Tier | Maximum loan amount | Effective | Previous value | Approving body |
|---|---|---|---|---|
| A | 50,000 dollars, the client exposure cap | 2024-01-01 | 50,000 dollars | Chief Retail Credit Officer |
| B | CAD 32,500 | 2026-03-02 | CAD 35,000 | Chief Retail Credit Officer |
| C | CAD 11,750 | 2026-03-02 | CAD 15,000 | Chief Retail Credit Officer |

A loan above the tier maximum is referred to Retail Credit Underwriting. The minimum loan amount is a product configuration in Keelson and is not set here.

## Review triggers

The Head of Personal Lending reviews the schedule when:

- the Treasury funding rate for any term bucket moves by 0.25 percentage points or more;
- first-payment default on loans originated in the last 6 months rises above the amber trigger in the *Retail Credit Policy: Limits and Delegated Authorities Schedule*;
- tier C loans exceed 8% of new loan volume in a quarter;
- a regulator changes the APR or cost of borrowing rules.

## Worked example with current values

A tier A client borrows 15,000 dollars for 48 months, in the 37 to 60 month bucket, at 7.14%, with monthly payments and no fees.

1. r = 7.14% / 12 = 0.595% a month.
2. PMT = 15,000 × 0.00595 / (1 − 1.00595^−48) = 360.17.
3. Total interest = 2,288.08, so C = 2,288.08.
4. P_avg = 8,011.52 and APR = 2,288.08 / (4 × 8,011.52) × 100 = 7.14%, which rounds to 7.125% for disclosure.

A tier B client borrows 8,000 dollars for 24 months at 8.54%. The payment is 363.79 and the total interest is 730.99. A tier C client who borrows the tier C maximum of 11,750 dollars for 60 months at 11.04% pays 255.71 a month and 3,592.45 in total interest.
