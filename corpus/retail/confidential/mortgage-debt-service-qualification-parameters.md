---
title: "Mortgage Debt Service Ratios and Qualifying Rate: Parameter Schedule"
id: mortgage-debt-service-qualification-parameters
division: retail
classification: confidential:retail
doc_type: parameter-schedule
owner: "Head of Retail Credit Risk Strategy"
version: "3.0"
effective: 2026-09-01
review: 2027-03-01
summary: "Current heating allowance, debt payment assumptions, retail auto-approval ratios and loan-to-income early-warning level used in mortgage qualification."
systems: [pilot, bayline]
refers_to: [mortgage-debt-service-qualification, residential-mortgage-underwriting-limits-schedule]
related: [residential-mortgage-underwriting-limits-schedule, sop-mortgage-underwriting-debt-service, sop-loan-to-income-monitoring, retail-credit-policy-limits-schedule]
supersedes: [mortgage-debt-service-qualification-parameters-v1]
---

# Mortgage Debt Service Ratios and Qualifying Rate: Parameter Schedule

This schedule holds the retail operating values for the *Mortgage Debt Service Ratios and Qualifying Rate* methodology. The policy maximum GDS and TDS ratios, the internal stress overlay on the qualifying rate, the minimum bureau score for uninsured mortgages and the portfolio limit on loan-to-income are set in the *Residential Mortgage Underwriting Policy: Limits and Delegated Authorities Schedule* and are not restated here. The values below are tighter than those limits for files that Pilot approves automatically; a file between the auto-approval ratio and the policy maximum goes to an underwriter. All figures are fictional and illustrative.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Standard heating allowance | CAD 142 a month | 2026-09-01 | CAD 128 | Head of Retail Credit Risk Strategy | Energy costs rose; the allowance is reviewed each September |
| Credit card and unsecured line payment assumption | 3.25% of the reported balance | 2026-09-01 | 3.00% | Chief Retail Credit Officer | Bureau data show minimum payments above 3% for new cards |
| Rental income recognition | 65% of gross rent | 2025-09-01 | 65% | Head of Retail Credit Risk Strategy | Allows for vacancy and operating costs |
| Pilot auto-approval GDS | 35.5% | 2026-09-01 | 36.0% | Chief Retail Credit Officer | Margin below the policy maximum |
| Pilot auto-approval TDS | 41.0% | 2026-09-01 | 41.5% | Chief Retail Credit Officer | Margin below the policy maximum |
| Senior underwriter referral on loan-to-income | 4.2 times income | 2026-09-01 | 4.3 times | Head of Retail Credit Risk Strategy | Early review of files approaching 4.5 times |
| Loan-to-income early-warning level | 8.2% of monthly new uninsured volume above 4.5 times income | 2026-09-01 | 7.8% | Chief Retail Credit Officer | Leaves room before the portfolio limit |

## Review triggers

The Head of Retail Credit Risk Strategy reviews the schedule when:

- OSFI or the Minister of Finance changes the qualifying rate or the loan-to-income framework;
- the average heating cost in documented files differs from the allowance by more than 15%;
- the share of automatically approved files that reach 90 days past due within 12 months exceeds the plan by 20%;
- the monthly share above 4.5 times income stays over the early-warning level for two months.

## Worked example with current values

An applicant earns 165,000 dollars a year, 13,750 a month, and takes a 520,000 dollar mortgage at the 4.54% five-year special rate over 25 years. Property tax is 410 a month and condominium fees 360 a month. The standard heating allowance of 142 applies. The applicant has a credit card with a balance of 10,400 and a car loan payment of 475.

1. Regulatory qualifying rate: max(4.54% + 2.00%, 5.25%) = 6.54%.
2. Qualifying payment: 3,495.70.
3. Housing cost: 3,495.70 + 410 + 142 + 180 = 4,227.70.
4. GDS = 4,227.70 / 13,750 = 30.75%, below the auto-approval GDS of 35.5%.
5. Card payment: 3.25% × 10,400 = 338.00. Other debt payments: 338 + 475 = 813.
6. TDS = (4,227.70 + 813) / 13,750 = 36.66%, below the auto-approval TDS of 41.0%.
7. Loan-to-income: 520,000 / 165,000 = 3.15 times, below the 4.2 times referral.

Pilot would then also test the internal stress overlay in the policy schedule; the example shows the regulatory test only.

For the portfolio measure, if a month has 1,210 million dollars of new uninsured originations of which 102 million are above 4.5 times income, the share is 8.43%, which is above the 8.2% early-warning level.
