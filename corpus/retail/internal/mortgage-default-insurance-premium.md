---
title: "Mortgage Default Insurance Eligibility and Premium"
id: mortgage-default-insurance-premium
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Mortgages and Home Equity"
version: "1.3"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay determines whether a mortgage must or may be insured, the minimum down payment, and the default insurance premium and provincial sales tax, using public values only."
systems: [bayline]
policies: [residential-mortgage-underwriting]
refers_to: [mortgage-debt-service-qualification, mortgage-payment-calculation]
related: [sop-mortgage-underwriting-debt-service, fixed-mortgage-operating-guide, osfi-b20-compliance-mapping, rates-and-fees-mortgages]
---

# Mortgage Default Insurance Eligibility and Premium

## Purpose and scope

This methodology explains how Bayline decides whether a residential mortgage is eligible for default insurance, what minimum down payment applies, and how the insurance premium and any provincial sales tax are calculated. It applies to purchase mortgages with a loan-to-value above 80%, which a federally regulated lender may only make if the loan is insured, and to lower-ratio mortgages the bank chooses to insure. Every value in this document is public: the insurers publish their premium tables and the federal government sets the eligibility rules. There is no confidential parameter schedule.

## Formula

```text
Step 1  Minimum down payment    Down_min = 5% × min(Price, 500,000) + 10% × max(Price − 500,000, 0)
Step 2  Base loan               Loan = Price − Down
Step 3  Loan-to-value           LTV = Loan / min(Price, AppraisedValue)
Step 4  Premium rate            rate = table rate for the LTV band + 0.20% if amortization > 25 years
Step 5  Premium                 Premium = Loan × rate
Step 6  Total mortgage          Total = Loan + Premium
Step 7  Provincial sales tax    Tax = Premium × provincial rate   (paid in cash at closing)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Price | Purchase price | CAD | Bayline |
| Down | Down payment from the client's own resources | CAD | Bayline |
| Down_min | Minimum down payment for the price | CAD | calculated |
| LTV | Loan-to-value on the base loan, before the premium | percent | calculated |
| rate | Premium rate on the base loan | percent | insurer table held in Bayline |
| Tax | Provincial sales tax on the premium | CAD | calculated |

## Conventions

- **Eligibility.** A mortgage is eligible when the purchase price is under 1.5 million dollars, the amortization is 25 years or less, or up to 30 years for a first-time buyer or a buyer of a new build, and the borrower meets the insurer's credit score and debt service requirements, which are minimum 600 on one borrower and 39% GDS and 44% TDS calculated at the qualifying rate in *Mortgage Debt Service Ratios and Qualifying Rate*. A purchase at or above 1.5 million dollars requires a 20% down payment and cannot be insured.
- **Down payment.** The minimum is 5% of the first 500,000 dollars and 10% of the part above. The down payment may not be borrowed, except where the insurer's programme allows a traditional alternative.
- **LTV basis.** The premium rate is looked up on the loan-to-value before the premium is added. Adding the premium to the loan does not move the loan into a higher band.
- **Premium table.** The insurer table at the effective date applies, in bands of LTV.
- **Surcharge.** An amortization over 25 years adds 0.20% to the premium rate (the rate itself is shown in percent of the loan).
- **Tax.** In provinces that tax the premium (Ontario, Quebec and Saskatchewan), the tax is paid in cash at closing and is not added to the mortgage.
- **Rounding.** The premium is rounded to the cent, half up.
- **Changes.** When an insurer changes its table, Bayline loads the new table with an effective date, and applications use the table in force on the commitment date.

| LTV band | Premium on the loan |
|---|---|
| 65% or less | 0.60% |
| Above 65% to 75% | 1.70% |
| Above 75% to 80% | 2.40% |
| Above 80% to 85% | 2.80% |
| Above 85% to 90% | 3.10% |
| Above 90% to 95% | 4.00% |
| Above 90% to 95%, non-traditional down payment | 4.50% |

## Worked example

Illustrative values, not current parameters. A first-time buyer buys a new build for 750,000 dollars with a 30-year amortization and a down payment of 75,000 dollars in Ontario.

1. Minimum down payment: 5% × 500,000 + 10% × 250,000 = 50,000, so 75,000 is enough.
2. Loan = 750,000 − 75,000 = 675,000.
3. LTV = 675,000 / 750,000 = 90.0%, in the band above 85% to 90%.
4. Rate = 3.10% + 0.20% for the 30-year amortization = 3.30%.
5. Premium = 675,000 × 3.30% = 22,275.00.
6. Total mortgage = 697,275.00.
7. Ontario sales tax at 8% of the premium = 1,782.00, paid in cash at closing.

The monthly payment is then calculated on 697,275.00 as in *Fixed-Rate Mortgage Payment Calculation*. A buyer with a 25-year amortization, a 480,000 dollar purchase and a down payment of 24,000 would have a 95.0% loan-to-value and a premium of 456,000 × 4.00% = 18,240.00.

## Parameters

There are no calibrated Juniper Bay parameters. The insurer premium table and eligibility rules are public values updated when the insurers or the Department of Finance change them. The retail operating values for debt service are in the *Mortgage Debt Service Ratios and Qualifying Rate: Parameter Schedule*.

## Controls and governance

The Head of Mortgages and Home Equity owns the method. Mortgage Operations loads each insurer table change into Bayline within five business days of its published effective date, with a second person verifying the load against the published table. Underwriters may not override the premium. Monthly, Mortgage Operations samples funded insured files and recalculates the premium and the minimum down payment; differences are corrected with the insurer and reported to the Head of Mortgages and Home Equity. Eligibility questions that are not clear from the published rules go to the underwriting desk.

## Regulatory basis

Section 418 of the *Bank Act* prohibits a bank from making a residential mortgage loan above 80% of the property's value unless it is insured. Eligibility for government-backed insurance follows the *National Housing Act* and the federal eligibility regulations, including the price cap, amortization limits and qualifying rate. OSFI Guideline B-20 applies to insured and uninsured mortgages alike for sound underwriting and documentation.

## Related documents

*Mortgage Underwriting: Income Verification and Debt Service Ratios*, *Fixed-Rate Mortgage: Staff Operating Guide*, *Mortgage Debt Service Ratios and Qualifying Rate*, *Mortgage Rates and Prepayment Options*.
