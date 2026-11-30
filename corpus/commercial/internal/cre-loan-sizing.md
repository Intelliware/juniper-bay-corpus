---
title: "Commercial Real Estate Loan Sizing"
id: cre-loan-sizing
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Commercial Real Estate"
version: "2.1"
effective: 2026-04-06
review: 2027-04-06
summary: "How Commercial Real Estate sizes a loan as the lowest of the loan-to-value, debt service coverage and debt yield limits, and sizes construction loans on cost with an interest reserve."
systems: [fathom, sextant]
products: [cre-lending]
policies: [wholesale-credit-policy]
refers_to: [cre-loan-sizing-parameters, cre-lending-pricing-and-parameters]
related: [cre-lending-operating-guide, sop-cre-construction-draws, commercial-commercial-real-estate-procedure, commercial-debt-service-coverage]
---

# Commercial Real Estate Loan Sizing

## Purpose and scope

This methodology sets out how Commercial Real Estate decides the largest loan it will offer against an income-producing property or a construction project. It applies to term loans on stabilized property, bridge loans and construction facilities. The relationship team, adjudicators and the collateral group in Sextant rely on it to set the loan amount before pricing. It sits under the product limits in *Commercial Real Estate Lending: Pricing and Risk Parameters*.

## Formula

**Step 1. Stabilized net operating income (NOI).**

```text
Effective gross income = Gross potential rent × (1 − Vacancy rate) + Other income
NOI = Effective gross income − Operating expenses − Property taxes − Management fee − Replacement reserve
```

The vacancy rate used is the greater of the property's actual vacancy and the floor in the parameter schedule. The management fee is the greater of the actual fee and the schedule floor, applied to effective gross income.

**Step 2. Value.**

```text
Value = NOI ÷ Capitalization rate
```

The capitalization rate comes from the independent appraisal and is checked against market evidence in Sextant.

**Step 3. Three constraints for a stabilized loan.**

```text
Loan by LTV        = Maximum LTV × Value
Loan by DSCR       = (NOI ÷ Minimum DSCR) ÷ Loan constant
Loan by debt yield = NOI ÷ Minimum debt yield

Loan constant = 12 × i ÷ (1 − (1 + i)^−n)     (monthly payment per dollar, annualized)
i = underwriting rate ÷ 12,  n = sizing amortization in months

Maximum loan = lowest of the three
```

The underwriting rate is the greater of the note rate and the stress floor in the schedule.

**Step 4. Construction loan.**

```text
Interest reserve = Loan × Average drawn share × Rate × Months ÷ 12
Maximum loan     = Loan-to-cost × (Hard and soft costs + Interest reserve)
```

Because the interest reserve depends on the loan, solve it directly:

```text
Loan = Loan-to-cost × Costs ÷ (1 − Loan-to-cost × k),  where k = Average drawn share × Rate × Months ÷ 12
```

For condominium projects the first advance is also conditional on pre-sales.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Gross potential rent | Rent roll at full occupancy | CAD a year | Fathom, borrower rent roll |
| Capitalization rate | Appraiser's market rate for the property type and location | % | Sextant appraisal |
| Loan constant | Annual debt service per dollar of loan | % | Calculated in Fathom |
| Average drawn share | Average outstanding over the build period as a share of the loan | % | Construction budget |
| Months | Construction period plus the schedule's lease-up allowance | months | Fathom |

## Conventions

- Mortgage payments are monthly, in arrears, with interest compounded monthly for sizing. Actual commercial mortgages may compound semi-annually; the monthly basis is slightly conservative and is used throughout for consistency.
- Appraised value is the lesser of the appraisal and the purchase price for acquisitions, and as-stabilized value for construction, discounted by the cost to complete.
- The sizing amortization is the lesser of the requested amortization and the schedule maximum.
- Amounts are rounded down to the nearest CAD 10,000 in the offer letter.
- Where a property has two uses (for example retail with residential above), the loan is the sum of loans for each portion, sized separately.

## Worked example

Illustrative values, not current parameters. A multi-tenant stabilized property.

1. Gross potential rent 2,460,000; vacancy 5.0%; other income 90,000. Effective gross income = 2,460,000 × 0.95 + 90,000 = 2,427,000.
2. Expenses, taxes, management and reserve total 38.5% of effective gross income (934,395). NOI = 1,492,605.
3. At a 5.60% capitalization rate, value = 26,653,661.
4. Underwriting rate 5.80%, 300-month amortization: monthly rate 0.4833333%, loan constant 7.586%.
5. Loan by LTV at an assumed 60% = 15,992,196. Loan by DSCR at an assumed 1.30x = (1,492,605 ÷ 1.30) ÷ 0.07586 = 15,136,063. Loan by debt yield at an assumed 8.0% = 18,657,563.
6. The lowest is the DSCR loan, CAD 15,136,063, rounded down to 15,130,000. Implied LTV is 56.8% and debt yield 9.9%.

Construction case: costs of CAD 18,400,000, an assumed 70% loan-to-cost, a 7.30% rate, 24 months and an average drawn share of 55%. k = 0.55 × 0.073 × 2 = 0.0803. Loan = 0.70 × 18,400,000 ÷ (1 − 0.70 × 0.0803) = CAD 13,647,104, with an interest reserve of CAD 1,095,862. Check: 13,647,104 ÷ (18,400,000 + 1,095,862) = 70.0%.

## Parameters

The calibrated parameters are the maximum loan-to-value, minimum debt service coverage and minimum debt yield by property type, the construction loan-to-cost, the interest reserve lease-up allowance, the vacancy and management fee floors, the sizing amortization and the stress floor on the underwriting rate. Current values are in the *Commercial Real Estate Loan Sizing: Parameter Schedule*. Headline limits are also in *Commercial Real Estate Lending: Pricing and Risk Parameters*.

## Controls and governance

The Head of Commercial Real Estate owns the method. An adjudicator independent of the deal team re-performs the NOI and the three constraints for every loan above the Relationship Director's authority. Appraisals are ordered through Sextant from the approved panel. The Commercial Credit Forum reviews parameters, and construction draws follow *CRE Construction Draws* (SOP).

## Regulatory basis

OSFI's Capital Adequacy Requirements Guideline sets risk weights for income-producing real estate and for land development and construction, and OSFI expects prudent appraisal and loan-to-value practices for commercial property lending.

## Related documents

*Commercial Real Estate Lending: Staff Operating Guide*, *CRE Construction Draws* (SOP), *Construction Loan Draw Procedure*, *Commercial Cash Flow and Debt Service Coverage*.
