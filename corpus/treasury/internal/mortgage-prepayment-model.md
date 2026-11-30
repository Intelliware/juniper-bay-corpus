---
title: "Mortgage Prepayment Behavioural Model"
id: mortgage-prepayment-model
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Asset-Liability Management"
version: "2.5"
effective: 2026-06-01
review: 2027-06-01
summary: "How Juniper Bay projects mortgage prepayments from a conditional prepayment rate driven by rate incentive, seasoning, season and burnout."
systems: [keystone-alm, mooring-servicing]
policies: [irrbb-policy, model-risk-policy]
refers_to: [mortgage-prepayment-model-parameters, irrbb-policy-limits-schedule]
related: [irrbb-eve-and-nii, funds-transfer-pricing, irrbb-policy, model-risk-policy, treasury-asset-liability-management-overview]
---

# Mortgage Prepayment Behavioural Model

## Purpose and scope

Borrowers can repay part or all of a mortgage before it is contractually due, using prepayment privileges, breaking the term and paying a charge, or renewing early. Because prepayment shortens the life of the bank's assets, it changes both the economic value and the earnings sensitivity measured in *Interest Rate Risk in the Banking Book: EVE and NII*, and the option cost in *Funds Transfer Pricing Methodology*. This model estimates future prepayment on the fixed-rate mortgage book held in Mooring Servicing, and on variable and home equity lines where they have a repayment pattern of their own. It is run monthly in Keystone and reviewed annually by Model Risk Management. Base rates and coefficients are held in the *Mortgage Prepayment Behavioural Model: Parameter Schedule*.

## Formula

Step 1. The conditional prepayment rate (CPR), an annualized rate, for a cohort in month m:

```text
CPR = Base CPR(product, term) x Seasonal(month) x Incentive(I) x Ramp(age) x Burnout
Incentive(I) = min( exp( gamma x max(I, 0) ) , cap )
Ramp(age)    = min( 1 , age / ramp months )
Burnout      = 1 - phi x min( 1 , months in the money / burnout window )
```

I is the refinance incentive: the contract rate less the market rate offered today for the remaining term, in percentage points.

Step 2. Convert to a single monthly mortality (SMM) and project the balance:

```text
SMM            = 1 - (1 - CPR)^(1/12)
Prepayment(m)  = SMM x ( Balance(m-1) - Scheduled principal(m) )
Balance(m)     = Balance(m-1) - Scheduled principal(m) - Prepayment(m)
```

Step 3. A floor from the Interest Rate Risk in the Banking Book Policy applies: the annual CPR used in sensitivity measurement is never below the floor in the policy's limits schedule.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Base CPR | Underlying annual prepayment rate by product and term | decimal | Parameter schedule |
| Seasonal(month) | Multiplier by calendar month | decimal | Parameter schedule |
| I | Refinance incentive | percentage points | Keystone, from Bayline rates |
| gamma, cap | Sensitivity of prepayment to incentive and its maximum multiplier | per point, decimal | Parameter schedule |
| age | Months since origination | months | Mooring Servicing |
| ramp months | Months for new loans to reach full prepayment speed | months | Parameter schedule |
| phi, burnout window | Reduction for loans that have been in the money for long, and the window it builds over | decimal, months | Parameter schedule |
| Scheduled principal | Contractual principal due in the month | CAD | Mooring Servicing |

## Conventions

- Prepayment includes lump sums up to the annual privilege, full repayment on sale or refinance, and early renewals. Prepayment charges (three months' interest or the interest rate differential) and the privileges themselves reduce rate-driven refinancing, which is why the cap on the incentive multiplier is low.
- Cohorts are grouped by product, original term, remaining term and origination quarter. Insured and uninsured loans are modelled separately.
- Renewal is modelled apart from prepayment. A fixed share of loans renew early, as much as 120 days before the end of their term, and the rest renew at term. Switching to another lender at term is part of the renewal assumption.
- Rate holds on mortgage commitments, typically 90 to 120 days, carry their own pipeline fallout assumption in the same model.
- Month 1 of the projection is the month after the run date. Rates, CPR and balances are carried to six decimals and shown to the dollar.
- A CPR below the policy floor is raised to the floor before conversion to SMM in sensitivity runs. The unfloored CPR is kept for backtesting.

## Worked example

Illustrative values, not current parameters. A cohort of fixed-rate mortgages has a balance of CAD 1,000,000,000, a loan age of 30 months, a refinance incentive of 0.80 percentage points and six months in the money. Illustrative coefficients are a base CPR of 10.0%, gamma of 0.50, a cap of 2.0, a ramp of 12 months, phi of 0.20 and a burnout window of 24 months. Seasonal multipliers for January, February and March are 0.90, 0.95 and 1.05.

- Incentive = exp(0.50 × 0.80) = 1.4918. Ramp = 1 because age exceeds 12 months. Burnout = 1 − 0.20 × 6 / 24 = 0.95.
- January CPR = 10.0% × 0.90 × 1.4918 × 1 × 0.95 = 12.76%. SMM = 1 − (1 − 0.1276)^(1/12) = 1.131%. With scheduled principal of CAD 3,300,000, prepayment is SMM × (1,000,000,000 − 3,300,000) = CAD 11,269,208, and the balance falls to CAD 985,430,792.
- February: CPR 13.46%, SMM 1.198%, scheduled principal 3,310,000, prepayment CAD 11,764,057, balance CAD 970,356,735.
- March: CPR 14.88%, SMM 1.334%, scheduled principal 3,320,000, prepayment CAD 12,897,250, balance CAD 954,139,486.

Three months of prepayment total CAD 35,930,514, or 3.6% of the starting balance. SMM values are carried unrounded in the calculation.

## Parameters

The calibrated parameters are the base CPR by product and term, the seasonal multipliers, the incentive coefficient and cap, the ramp, the burnout factor and window, and the early renewal share. Current values are in the *Mortgage Prepayment Behavioural Model: Parameter Schedule*. The floor on the annual CPR is in the *Interest Rate Risk in the Banking Book Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Asset-Liability Management owns the model. It is a Tier 1 model under the *Model Risk Management Policy*, validated at least annually by Model Risk Management, and ALCO approves each recalibration. Observed prepayments from Mooring Servicing are backtested against projections every month; a persistent difference prompts an early review. Keystone applies the model through a controlled release, and the output feeds hedging decisions and the *Funds Transfer Pricing Methodology*.

## Regulatory basis

OSFI Guideline B-12 requires banks to document and validate behavioural assumptions such as prepayment and to disclose them. OSFI Guideline E-23 sets expectations for model risk management. Prepayment charges are governed by the Interest Act and the terms of the mortgage contract.

## Related documents

*Interest Rate Risk in the Banking Book: EVE and NII*, *Funds Transfer Pricing Methodology*, *Interest Rate Risk in the Banking Book Policy*, *Model Risk Management Policy*.
