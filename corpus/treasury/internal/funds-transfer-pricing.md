---
title: "Funds Transfer Pricing Methodology"
id: funds-transfer-pricing
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Funds Transfer Pricing"
version: "4.1"
effective: 2026-02-02
review: 2027-02-02
summary: "How Juniper Bay builds internal transfer rates for assets and deposits from the base curve, term liquidity premium, contingent liquidity charge and option cost."
systems: [keystone-alm, anchor]
policies: [ftp-policy]
refers_to: [funds-transfer-pricing-parameters, ftp-policy]
related: [non-maturity-deposit-model, mortgage-prepayment-model, treasury-funds-transfer-pricing-procedure, lcr-calculation, treasury-funds-transfer-pricing-overview]
---

# Funds Transfer Pricing Methodology

## Purpose and scope

Funds transfer pricing (FTP) moves interest rate and liquidity risk from the business lines to Corporate Treasury. Each loan is charged a transfer rate for the funds it uses, each deposit is credited for the funds it supplies, and business lines keep the margin between the client rate and the transfer rate. This methodology explains how Keystone builds the transfer rate for a product, and how Anchor receives it for segment profitability. It applies to all loans, deposits and commitments in Canadian dollars, with US-dollar products using a SOFR-based curve. The principles are in the *Funds Transfer Pricing Policy*. The calibrated premium curve, charge rates and option costs are in the *Funds Transfer Pricing Methodology: Parameter Schedule*.

## Formula

Step 1. The transfer rate for an asset:

```text
FTP rate = Base rate(t*) + Liquidity premium(t*) + Contingent liquidity charge + Option cost
```

where t* is the matched tenor: the contractual term for bullet loans, the principal-weighted average life of the cash flows for amortizing loans, and the repricing date for floating-rate loans.

Step 2. Base rate and premium by interpolation between the curve points either side of t*:

```text
Base(t*)    = z(t1) + ( t* - t1 ) / ( t2 - t1 ) x ( z(t2) - z(t1) )
Premium(t*) = p(t1) + ( t* - t1 ) / ( t2 - t1 ) x ( p(t2) - p(t1) )
```

Step 3. Contingent liquidity charge (CLC), the cost of the liquid assets held against drawdown of a commitment, per year on the undrawn amount:

```text
CLC = LCR run-off rate x HQLA carry cost
HQLA carry cost = marginal funding cost - yield on HQLA
```

Step 4. Credit for deposits:

```text
Deposit FTP credit = Replicating portfolio yield + Premium(behavioural tenor) x ( 1 - LCR run-off rate )
Margin = FTP credit - deposit rate paid
```

Step 5. Asset margin: `Margin = client rate - FTP rate`.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| z(t) | CORRA OIS zero rate at tenor t | percent | Keystone |
| p(t) | Term liquidity premium at tenor t | basis points | ALCO-approved curve |
| t* | Matched tenor | years | Keystone, from Mooring Servicing and loan systems |
| Option cost | Cost of prepayment or drawdown options, by product | basis points | Parameter schedule |
| LCR run-off rate | Public regulatory run-off for the product's liquidity category | percent | OSFI's Liquidity Adequacy Requirements |
| HQLA carry cost | Net cost of holding the liquid buffer | basis points | Parameter schedule |
| Replicating portfolio yield | Yield from the non-maturity deposit model | percent | Keystone |

## Conventions

- The base curve is built daily from CORRA overnight index swap quotes, following the end of CDOR in June 2024. The premium curve is approved by ALCO quarterly and held between reviews.
- Fixed-rate products are priced once, at origination, and the transfer rate is locked. Floating-rate products reset the transfer rate on each repricing date.
- Amortizing mortgages use the principal-weighted average life of the cash flows within the term, with the balance repaid at the end of the term.
- Insured mortgages funded through securitization receive a reduction in the liquidity premium equal to the securitization funding advantage.
- Transfer rates are expressed in annual percentages to four decimals and carried in basis points to one decimal. Spread and margin reports show basis points to one decimal.
- Overrides for a product or client are exceptional. Each is recorded in Keystone with the approver and reported to ALCO.

## Worked example

Illustrative values, not current parameters. A 5-year fixed-rate uninsured mortgage has a contract rate of 4.94%, compounded semi-annually, a 25-year amortization and a balloon at the end of the term.

- Matched tenor: the principal-weighted average life of the 60 monthly payments plus the balloon is 4.73 years.
- Base rate: with illustrative zero rates of 2.86% at 4 years and 3.00% at 5 years, the base at 4.73 years is 2.86 + 0.7272 × 0.14 = 2.9618%.
- Premium: with illustrative premiums of 50 basis points at 3 years and 80 basis points at 5 years, the premium at 4.73 years is 50 + (1.7272 / 2) × 30 = 75.9 basis points.
- Option cost: an illustrative 6.0 basis points for the prepayment option.
- FTP rate = 2.9618% + 0.7591% + 0.0600% = 3.7809%. Margin = 4.94% − 3.7809% = 1.1591%, or 115.9 basis points.

For a CAD 100,000,000 undrawn corporate credit facility, with a 10% run-off rate and an illustrative HQLA carry cost of 55 basis points, the CLC is 10% × 55 = 5.5 basis points a year, or CAD 55,000 a year.

For a retail chequing balance, take the replicating portfolio yield of 2.4923% from the *Non-Maturity Deposit Replicating Portfolio* worked example. With illustrative premiums of 20 basis points at 1 year and 50 basis points at 3 years, the premium at the 2.37-year behavioural tenor is 40.6 basis points. The liquidity credit is 40.6 × (1 − 5%) = 38.5 basis points, giving an FTP credit of 2.8777%. With a deposit rate paid of 0.35%, the deposit margin is 2.5277%.

## Parameters

The calibrated parameters are the term liquidity premium curve, the HQLA carry cost and the resulting CLC rates by commitment type, the option cost by product, and the securitization funding advantage for insured mortgages. Current values are in the *Funds Transfer Pricing Methodology: Parameter Schedule*. ALCO approves the premium curve quarterly.

## Controls and governance

The Head of Funds Transfer Pricing owns the method, and ALCO approves methodology changes under the *Funds Transfer Pricing Policy*. Keystone builds curves and rates, and the premium curve is loaded after ALCO approval with maker-checker review. Business-line finance partners can dispute a rate through the procedure in the *Funds Transfer Pricing: Operating Procedure*. Internal Audit reviews the process, and Finance reconciles total FTP charges and credits to zero in Anchor each month, with any residual held in Treasury. The Retail Pricing Committee is told of any change to the curve that affects retail products.

## Regulatory basis

There is no OSFI guideline specifically on FTP. OSFI Guideline B-6 expects liquidity costs, benefits and risks to be reflected in pricing, performance measurement and new product approval, and Guideline B-12 expects interest rate risk to be transferred to Treasury.

## Related documents

*Funds Transfer Pricing Policy*, *Non-Maturity Deposit Replicating Portfolio*, *Mortgage Prepayment Behavioural Model*, *Funds Transfer Pricing: Operating Procedure*.
