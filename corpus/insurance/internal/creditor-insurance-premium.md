---
title: "Creditor Insurance Premium Calculation"
id: creditor-insurance-premium
division: insurance
classification: internal
doc_type: calculation-methodology
owner: "Head of Creditor Insurance"
version: "2.2"
effective: 2026-03-23
review: 2027-03-23
summary: "How Creditor Link calculates monthly creditor insurance premiums on outstanding balances, with age bands, joint coverage, maximum insured amounts, premium tax and cancellation refunds, and how the gross rate is derived."
systems: [creditor-link, lifeline]
products: [creditor-mortgage, creditor-loc, card-balance-protection]
policies: [insurance-distribution]
refers_to: [creditor-insurance-premium-parameters, creditor-mortgage-pricing-and-parameters, creditor-loc-pricing-and-parameters, card-balance-protection-pricing-and-parameters, sop-creditor-insurance-cancellation-refund]
related: [creditor-mortgage-operating-guide, creditor-loc-operating-guide, card-balance-protection-operating-guide, insurance-creditor-insurance-procedure, creditor-insurance-fair-treatment-review-charter]
---

# Creditor Insurance Premium Calculation

## Purpose and scope

This methodology sets out how the monthly premium is calculated for the three creditor insurance products distributed by Juniper Bay: Mortgage Protection Insurance, Loan and Line Protection, and Card Balance Protection. It covers the premium on an outstanding balance, age banding, joint coverage, maximum insured amounts, provincial tax, billing and refunds, and it explains how the gross rate is built from claim costs. Premiums are calculated in Creditor Link, which receives balances from the lending systems each month; Lifeline holds the policies. Creditor Insurance staff, the Billing team and Finance rely on it. Coverage is optional and is offered under the *Insurance Distribution and Fair Treatment Policy*.

## Formula

**Step 1. Insured balance.**

```text
Insured balance = lesser of (Outstanding balance at the billing date, Maximum insured amount)
```

The maximum is applied per loan or line and per person across loans, where the product sets both.

**Step 2. Premium per month, balance-based products.**

```text
Mortgage Protection:  Premium = (Insured balance ÷ 1,000) × Rate per 1,000 × Age-band factor × Joint factor
Loan and Line:        Premium = (Insured balance ÷ 100) × Rate per 100 × Age-band factor
Card Balance:         Premium = Statement balance × Monthly rate
```

The base rates, by coverage type, are in each product's pricing document. The age-band factor adjusts the base rate for the borrower's age band. Joint coverage for two borrowers uses a joint factor on the single-life rate, and the older borrower's age band applies. Card Balance Protection has one rate for all ages.

**Step 3. Tax.**

```text
Premium billed = Premium × (1 + Provincial premium tax rate)
```

Where a province charges a retail sales tax or premium tax on creditor insurance, it is added; where none applies, the factor is 1.

**Step 4. Minimum premium.** If the calculation gives less than the minimum monthly premium, the minimum is charged while the cover is in force.

**Step 5. Refund of unearned premium.**

```text
Refund = Premium billed for the month × (Days remaining after cancellation ÷ Days in the month)
```

**Step 6. Gross rate (pricing basis).** The actuaries build the rate from claim costs.

```text
Net premium (per month, per unit of balance) = Σ over months t [ v^t × survival probability × claim probability × expected balance ]
Gross premium = Net premium ÷ (1 − Expense loading − Distribution fee − Profit margin)
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Outstanding balance | Loan or card balance at the billing date | CAD | Mooring Servicing, Keelson, card system via Creditor Link |
| Rate | Monthly rate by product and coverage type | CAD per 1,000 or 100, or % | Product pricing document |
| Age-band factor | Relativity for the borrower's age band | factor | Parameter schedule |
| Joint factor | Multiplier for two borrowers | factor | Mortgage pricing document |
| Provincial premium tax | Tax by province of residence | % | Public statutory rates |

## Conventions

- Age is the age at the last birthday on the enrolment date; the band is fixed until the next mortgage renewal or line review, when it is re-set.
- Balances are the closing balance on the billing date. Premiums are billed monthly with the loan payment or card statement.
- The monthly premium is rounded to the cent after tax.
- Cancelled cover is refunded pro rata by days. Premium charged after a discharge or maturity is refunded automatically with interest, following the Creditor Insurance Fair Treatment Review.
- Maximum entry ages and coverage end ages are set in the product documents, not in this method.
- Provincial tax rates for the premiums that attract them are public: for example 8% in Ontario, 9% in Quebec and 7% in Manitoba; Finance confirms them each year.

## Worked example

Illustrative values, not current parameters.

1. Mortgage Protection, single life. Outstanding balance CAD 386,420, an assumed base rate of CAD 0.40 per 1,000 and an assumed age-band factor of 1.10. Premium = 386.42 × 0.40 × 1.10 = CAD 170.02. With Ontario tax at 8%, the premium billed is 170.02 × 1.08 = CAD 183.63.
2. Joint coverage at an assumed joint factor of 1.70: 170.02 × 1.70 = 289.04 before tax and 312.17 after.
3. Loan and Line Protection. Balance CAD 18,400, an assumed rate of CAD 0.32 per 100 and an age-band factor of 1.20. Premium = 184 × 0.32 × 1.20 = CAD 70.66.
4. Cancellation after 12 days in a 31-day month: the billed premium of 183.63 is refunded for 19 days, 183.63 × 19 ÷ 31 = CAD 112.55.
5. Gross rate: with a net rate of 0.28 per 1,000 per month, an expense loading of 18%, a distribution fee of 22% and a profit margin of 6%, the gross rate is 0.28 ÷ (1 − 0.46) = 0.5185 per 1,000.

## Parameters

The calibrated parameters are the age-band factors, the minimum monthly premium and the provincial tax mapping, together with the maximum insured amounts. The base rates and the maximum amounts per product are in *Mortgage Protection Insurance: Pricing and Risk Parameters*, *Loan and Line Protection: Pricing and Risk Parameters* and *Card Balance Protection: Pricing and Risk Parameters*. The remaining values are in the *Creditor Insurance Premium Calculation: Parameter Schedule*. This document states none of them.

## Controls and governance

The Head of Creditor Insurance owns the method; Actuarial signs off the gross rates and any change. Creditor Link reconciles the premium feed to the lending systems each month, and an escalation trigger applies to rejected records. Refunds follow *Creditor Insurance Cancellation and Refund* (SOP). The Insurance Risk and Conduct Committee reviews premium complaints, and the New Product Approval Committee reviews changes to products.

## Regulatory basis

Creditor insurance is regulated under the Insurance Companies Act and the Bank Act's insurance business restrictions for banks; sales practices are overseen by the Financial Consumer Agency of Canada and, in Quebec, the Autorité des marchés financiers. The Insurance Distribution and Fair Treatment Policy applies the fair treatment guidance of the Canadian Council of Insurance Regulators. Rates are filed as the regulators require.

## Related documents

*Mortgage Protection Insurance: Staff Operating Guide*, *Loan and Line Protection: Staff Operating Guide*, *Card Balance Protection: Staff Operating Guide*, *Creditor Insurance: Monthly Premium and Discharge Reconciliation Procedure*, *Creditor Insurance Cancellation and Refund* (SOP).
