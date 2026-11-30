---
title: "Mortgage Debt Service Ratios and Qualifying Rate"
id: mortgage-debt-service-qualification
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Retail Credit Risk Strategy"
version: "3.0"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay calculates gross and total debt service ratios at the minimum qualifying rate, applies the straight-switch exemption and measures loan-to-income for the portfolio limit."
systems: [pilot, bayline]
policies: [residential-mortgage-underwriting, retail-credit-policy]
refers_to: [mortgage-debt-service-qualification-parameters, residential-mortgage-underwriting-limits-schedule]
related: [sop-mortgage-underwriting-debt-service, sop-loan-to-income-monitoring, osfi-b20-compliance-mapping, mortgage-payment-calculation, mortgage-default-insurance-premium]
---

# Mortgage Debt Service Ratios and Qualifying Rate

## Purpose and scope

This methodology sets out how Pilot and Bayline measure whether a mortgage applicant can carry the debt: the gross debt service ratio (GDS), the total debt service ratio (TDS), the minimum qualifying rate, and the loan-to-income measure that Juniper Bay reports against the OSFI limit on high loan-to-income uninsured mortgages. It applies to every new insured and uninsured residential mortgage and to refinances and switch-ins. Underwriters, mortgage specialists, Retail Credit Risk Strategy and the loan-to-income monitoring team rely on it.

## Formula

```text
Step 1  Qualifying rate           Q = max(c + 2.00%, 5.25%)
Step 2  Qualifying payment        P&I_q = payment on the loan at rate Q over the contract amortization
                                  (semi-annual compounding, monthly payments; see Fixed-Rate Mortgage Payment Calculation)
Step 3  Housing cost              H = P&I_q + PropertyTax + Heat + 50% × CondoFees
Step 4  Gross debt service        GDS = H / GrossMonthlyIncome
Step 5  Total debt service        TDS = (H + OtherDebtPayments) / GrossMonthlyIncome
Step 6  Loan-to-value             LTV = TotalSecuredLoans / min(PurchasePrice, AppraisedValue)
Step 7  Loan-to-income            LTI = AllLoansSecuredOnProperty / GrossAnnualIncome
Step 8  Portfolio LTI measure     Share = new uninsured volume with LTI > 4.5 / total new uninsured volume
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| c | Contract rate offered | decimal | Bayline |
| Q | Qualifying rate | decimal | calculated in Pilot |
| PropertyTax | Monthly property tax, actual | CAD | Bayline |
| Heat | Actual heating cost or the standard allowance | CAD | Bayline |
| CondoFees | Monthly condominium fees; 50% included | CAD | Bayline |
| OtherDebtPayments | Monthly payments on other debts | CAD | bureau report through Bureau Gateway |
| GrossMonthlyIncome | Verified gross income per month | CAD | Bayline |

## Conventions

- **Qualifying rate.** The greater of the contract rate plus 2 percentage points and 5.25% applies to insured and uninsured mortgages. The bank may also apply an internal stress overlay; its value is in the *Residential Mortgage Underwriting Policy: Limits and Delegated Authorities Schedule*, and Pilot uses whichever is higher. The worked example below uses the regulatory rate only.
- **Straight switch.** An uninsured mortgage moved to a new lender at renewal with the same loan amount, no longer amortization and only small costs added is exempt from the qualifying rate. Pilot tags these files and qualifies them on the contract rate. A top-up, an amortization extension or a switch within the bank that adds credit is tested in full.
- **Heating.** Use the actual heating cost when documented, otherwise the standard allowance.
- **Condominium fees.** Half of the monthly fee is included in H.
- **Other debts.** Credit card balances, unsecured lines and loans are included at a payment assumption; car loans and leases at the actual payment; a home equity line at the qualifying payment on its limit; support obligations at the actual amount. Debts the client will clear from the proceeds are excluded when the payout is a condition.
- **Income.** Guaranteed salary at the current rate; variable and self-employed income at the average of two years; rental income at a recognized share of gross.
- **Rounding.** Ratios are carried to four decimals and shown to two. A ratio is compared with a limit without rounding.
- **LTI.** The loan includes all loans secured on the property from any lender, including home equity lines at their limit. It excludes insured loans, reverse mortgages, renewals and pure amortization extensions.

## Worked example

Illustrative values, not current parameters. An applicant has gross income of 150,000 dollars a year, 12,500 a month. The mortgage is 600,000 dollars at a contract rate of 4.80% over 25 years. Property tax is 450 a month, heat 125 and condominium fees 400. The applicant owes 8,000 on a credit card, assumed at 3% of the balance, and pays 520 a month on a car loan.

1. Qualifying rate: max(4.80% + 2.00%, 5.25%) = 6.80%.
2. Qualifying payment on 600,000 over 300 months at 6.80% semi-annual: 4,128.67. At the contract rate the payment would be 3,421.63.
3. H = 4,128.67 + 450 + 125 + 200 = 4,903.67.
4. GDS = 4,903.67 / 12,500 = 39.23%.
5. Other debt payments: 240 + 520 = 760. TDS = 5,663.67 / 12,500 = 45.31%.
6. LTI = 600,000 / 150,000 = 4.00 times.

For a contract rate of 3.09% the qualifying rate is the 5.25% floor, and the same loan has a qualifying payment of 3,575.51.

## Parameters

The calibrated parameters are named here and valued in the *Mortgage Debt Service Ratios and Qualifying Rate: Parameter Schedule*:

- standard heating allowance;
- credit card and unsecured line payment assumption;
- rental income recognition rate;
- retail auto-approval limits for GDS and TDS;
- loan-to-income portfolio limit and internal early-warning level.

The policy maximum ratios, the credit score floors for uninsured mortgages and the internal stress overlay are in the *Residential Mortgage Underwriting Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Retail Credit Risk Strategy owns the method and the Chief Retail Credit Officer approves changes. Pilot logs the inputs and outputs of every calculation, and an underwriter may not override an input without a reason code. Each quarter, Retail Credit Risk Strategy re-performs 100 files, including the straight-switch exemption, and reports differences to the Credit Risk Committee. The loan-to-income share is measured monthly and reported to Risk Management quarterly, using *Loan-to-Income Limit Monitoring and Reporting*. A breach of the portfolio limit is escalated to the Chief Risk Officer.

## Regulatory basis

OSFI Guideline B-20 sets the qualifying rate for uninsured mortgages and expects documented income verification and debt service tests. OSFI's loan-to-income framework limits the share of new uninsured originations above 4.5 times income, with each institution's limit set separately and reported quarterly. For insured mortgages, the Minister of Finance sets the qualifying rate and the 39% and 44% ratios, and the *National Housing Act* framework governs eligibility. The *Bank Act* requires default insurance above 80% loan-to-value.

## Related documents

*Mortgage Underwriting: Income Verification and Debt Service Ratios*, *Loan-to-Income Limit Monitoring and Reporting*, *Meeting OSFI Guideline B-20 Residential Mortgage Underwriting Practices and Procedures: Compliance Mapping*, *Mortgage Default Insurance Eligibility and Premium*.
