---
title: "Commercial Loan Risk-Based Pricing"
id: commercial-loan-pricing
division: commercial
classification: internal
doc_type: calculation-methodology
owner: "Head of Commercial Banking (mid-market)"
version: "2.0"
effective: 2026-01-12
review: 2027-01-12
summary: "How Juniper Bay builds a risk-based commercial loan price from funding cost, expected loss, capital and cost to serve, and tests it against a return on risk-adjusted capital hurdle."
systems: [fathom, riskrate, keystone-alm]
policies: [wholesale-credit-policy, ftp-policy]
refers_to: [commercial-loan-pricing-parameters, sop-commercial-loan-pricing-exceptions]
related: [commercial-term-loan-operating-guide, commercial-commercial-banking-mid-market-procedure, commercial-debt-service-coverage, cre-loan-sizing]
---

# Commercial Loan Risk-Based Pricing

## Purpose and scope

This methodology shows how a relationship director prices a commercial credit facility so that it earns at least the return the bank requires on the capital it consumes. It applies to term loans, operating lines, equipment loans and commercial real estate loans priced in Fathom. It does not cover small business scored lending, which uses the grid in its own operating guide. The relationship director, the pricing desk and the credit adjudicator rely on the result.

## Formula

**Step 1. Exposure at default.**

```text
EAD = Drawn balance + Credit conversion factor × Undrawn commitment
```

**Step 2. Expected loss.**

```text
Expected loss = PD × LGD × EAD
```

**Step 3. Attributed capital.**

```text
Capital = Risk-weighted assets × Capital attribution ratio
Risk-weighted assets = Risk weight density × EAD
```

**Step 4. Capital charge.** The capital charge is the pre-tax return the facility must earn on its capital, net of the benefit of holding that capital instead of borrowing.

```text
Capital charge = Capital × (Hurdle rate ÷ (1 − Tax rate) − Capital benefit rate)
```

**Step 5. Required margin over funds transfer price.**

```text
Required margin = ( Liquidity premium × Drawn
                  + Expected loss + Capital charge + Operating cost
                  + Target margin × Drawn − Fee income ) ÷ Drawn
Operating cost  = Cost-to-serve rate × Drawn
Required all-in rate = Matched-term funds transfer price + Required margin
```

**Step 6. Return on risk-adjusted capital (RAROC) at the offered price.**

```text
RAROC = ( (Offered margin − Liquidity premium) × Drawn + Fee income
          + Capital × Capital benefit rate − Expected loss − Operating cost )
        × (1 − Tax rate) ÷ Capital
```

A facility passes when RAROC is at or above the hurdle rate. With the target margin set to zero, the required margin returns a RAROC exactly equal to the hurdle.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| PD | One-year probability of default for the borrower risk rating | % | RiskRate |
| LGD | Loss given default for the facility risk rating | % | RiskRate |
| Matched-term funds transfer price | Funding cost for the facility's repricing profile | % a year | Keystone |
| Liquidity premium | Charge for committed and term liquidity | % a year | Keystone, under the Funds Transfer Pricing Policy |
| Cost-to-serve rate | Annual servicing cost as a share of drawn balance | % | Fathom, segment table |
| Tax rate | Combined federal and Ontario general corporate rate, 26.5% | % | Public statutory rate |
| Fee income | Standby, arrangement and other fees allocated to the year | CAD | Fathom |

## Conventions

- Rates are annual and simple (not compounded) for the build-up. The all-in rate is quoted to two decimals and rounded to the nearest basis point, always up.
- Amounts are measured at the expected average over the first twelve months. Arrangement fees are spread over the committed term, straight line.
- Undrawn commitments use the conversion factor for their type under the capital rules.
- Where RAROC fails at relationship level but passes with deposit and cash management revenue included, the pricing file shows both figures, and the relationship figure only counts revenue the client has contracted.

## Worked example

Illustrative values, not current parameters. A term loan has CAD 12,000,000 drawn and CAD 3,000,000 undrawn.

1. EAD = 12,000,000 + 40% × 3,000,000 = 13,200,000.
2. PD 0.60% and LGD 38% give expected loss of 0.006 × 0.38 × 13,200,000 = CAD 30,096.
3. With a risk weight density of 90%, RWA = 11,880,000. At an assumed 9.65% attribution, capital is CAD 1,146,420.
4. Hurdle 15%, tax 26.5% and a capital benefit rate of 3.10%: capital charge = 1,146,420 × (0.15 ÷ 0.735 − 0.031) = CAD 198,424.
5. Liquidity premium 0.15% of drawn = 18,000; cost-to-serve 0.47% = 56,400; target margin 0.22% = 26,400; fee income (standby fee 0.25% on the undrawn amount) = 7,500.
6. Required margin = (18,000 + 30,096 + 198,424 + 56,400 + 26,400 − 7,500) ÷ 12,000,000 = 2.68% over the funds transfer price of 3.40%, so the required all-in rate is about 6.08%. Without the target margin the figure is 2.46%, and RAROC at that price equals the 15% hurdle.
7. If the director offers a margin of 2.55%, RAROC = ((0.0255 − 0.0015) × 12,000,000 + 7,500 + 35,539 − 30,096 − 56,400) × 0.735 ÷ 1,146,420 = 15.7%. The offer clears the hurdle but sits 0.13 percentage points below the required margin, so it is a pricing exception.

## Parameters

The calibrated parameters are the hurdle rate, the capital attribution ratio, the cost-to-serve rate by segment, the target margin, the relationship RAROC floor for exceptions and the pricing exception authority by role. Current values are in the *Commercial Loan Risk-Based Pricing: Parameter Schedule*. Floors for specific products stay in the product pricing and risk parameter documents.

## Controls and governance

The Head of Commercial Banking (mid-market) owns the method with Corporate Treasury, which owns funds transfer pricing, and Risk Management, which owns PD and LGD. Fathom's pricing calculator is validated by Model Risk Management under the Model Risk Management Policy at least every two years. Every exception is logged with the margin shortfall, approver and reason and follows *Commercial Loan Pricing Exceptions* (SOP). The Commercial Credit Forum reviews exceptions quarterly.

## Regulatory basis

Risk weights and credit conversion factors come from OSFI's Capital Adequacy Requirements Guideline. Pricing must also respect the Bank Act and the cost of borrowing disclosure rules that apply to commercial lending to small business. Funding and liquidity charges follow the Funds Transfer Pricing Policy.

## Related documents

*Commercial Term Loan: Staff Operating Guide*, *Annual Credit Review and Covenant Compliance Procedure*, *Commercial Cash Flow and Debt Service Coverage*, *Commercial Real Estate Loan Sizing*.
