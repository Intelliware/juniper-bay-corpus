---
title: "Economic Capital and Risk-Adjusted Return"
id: economic-capital-and-raroc
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Enterprise Risk and Risk Appetite"
version: "2.5"
effective: 2026-04-01
review: 2027-04-01
summary: "How Juniper Bay measures economic capital by risk type, aggregates it with a diversification matrix, attributes it to business segments and calculates risk-adjusted return on capital."
systems: [meridian-risk, capital-calc]
policies: [risk-appetite-framework, capital-management-policy]
refers_to: [economic-capital-and-raroc-parameters]
related: [capital-ratio-calculation, funds-transfer-pricing, risk-enterprise-risk-and-risk-appetite-procedure, risk-appetite-framework, enterprise-stress-testing]
---

# Economic Capital and Risk-Adjusted Return

## Purpose and scope

This methodology explains how Enterprise Risk measures the capital the bank needs to cover unexpected losses over one year at a chosen confidence level, and how that capital is used to judge business returns. It covers credit, market, operational, business and interest rate risk in the banking book. Results feed the internal capital adequacy assessment, segment reporting, deal pricing and the capital plan. Corporate Treasury allocates regulatory capital separately and the two are compared in the *Regulatory Capital Ratio Calculation*.

## Formula

```text
Step 1  Stand-alone economic capital by risk type i:  EC_i = Unexpected loss at the target confidence level  =  (loss quantile at confidence) − expected loss
Step 2  Aggregation:     EC_total = √( Σ_i Σ_j ρ_ij × EC_i × EC_j )              (ρ_ij from the diversification matrix; ρ_ii = 1)
Step 3  Diversification: Benefit = Σ_i EC_i − EC_total;   Benefit % = Benefit / Σ_i EC_i
Step 4  Attribution:     EC_i attributed = EC_i × ( Σ_j ρ_ij × EC_j ) / EC_total         (the parts sum to EC_total)
Step 5  Segment capital: segment EC = Σ_i  (segment share of risk type i) × EC_i attributed
Step 6  RAROC:           RAROC = ( Revenue − Expenses − Expected loss − Taxes + Capital benefit ) / Economic capital
          Taxes = tax rate × (Revenue − Expenses − Expected loss)
          Capital benefit = Economic capital × capital benefit rate
Step 7  Spread:          Economic profit = ( RAROC − Hurdle rate ) × Economic capital
```

Credit economic capital comes from the portfolio loss distribution simulated in Meridian. Market risk uses stressed expected shortfall, operational risk uses scenario and loss data, business risk uses the volatility of earnings, and interest rate risk uses the economic value sensitivity from Keystone.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| EC_i | Stand-alone economic capital for risk type i | CAD millions | Meridian |
| ρ_ij | Correlation between risk types i and j | Decimal | Diversification matrix |
| Revenue, Expenses | Segment revenue and non-interest expenses, after funds transfer pricing | CAD millions | Ledgerline |
| Expected loss | Annual expected credit loss for the segment | CAD millions | Provision |
| Capital benefit rate | Rate credited on allocated capital | Decimal | Schedule |
| Hurdle rate | Required return on economic capital | Decimal | Schedule |

## Conventions

- The measurement horizon is one year. Quarterly figures are annualized.
- Economic capital is recalculated each quarter. Segment results use the quarter-end allocation and annual returns use the average of four quarters.
- The sum of attributed capital always equals the aggregated total, so no capital is left unallocated. Capital for goodwill and intangibles is added separately by Corporate Treasury.
- Tax is calculated at the statutory blended rate on the pre-tax result and is not reduced by tax-exempt items for RAROC.
- Where a segment's revenue is negative or its capital is below a minimum amount, RAROC is reported as not meaningful.

## Worked example

Illustrative values, not current parameters. CAD millions.

Stand-alone economic capital: credit 6,000, market 900, operational 1,200, business 700 and interest rate risk 800. The sum is 9,600. With an illustrative correlation matrix (credit with market 0.40, operational 0.20, business 0.30, interest rate 0.40; market with operational 0.20, business 0.30, interest rate 0.50; operational with business 0.30, interest rate 0.10; business with interest rate 0.30):

1. EC_total = 7,450.0.
2. Diversification benefit = 9,600 − 7,450.0 = 2,150.0, or 22.40%.
3. Attributed capital: credit 5,742.3, market 501.3, operational 462.3, business 316.6, interest rate 427.4, which sum to 7,450.0.

A segment has allocated economic capital 1,000, revenue 640, expenses 310 and expected loss 70. With a 26.5% tax rate and a 3.0% capital benefit rate:

4. Pre-tax result = 640 − 310 − 70 = 260; taxes = 68.9; capital benefit = 30.0.
5. RAROC = (260 − 68.9 + 30.0) / 1,000 = 22.11%.

## Parameters

The calibrated parameters are the target confidence level, the diversification matrix and its cap, the capital benefit rate and the hurdle rate. Current values are in the *Economic Capital and Risk-Adjusted Return: Parameter Schedule*.

## Controls and governance

The Head of Enterprise Risk and Risk Appetite owns the method. The Enterprise Risk Committee approves the correlation matrix and the hurdle rate, and the Risk Committee of the Board approves the confidence level. Model Risk Management validates the loss distribution models and the aggregation each year under the *Model Risk Management Policy*. Finance reconciles segment inputs to Ledgerline each quarter, and a change in a segment's RAROC of more than a set amount in a quarter is explained to the Enterprise Risk Committee.

## Regulatory basis

Economic capital is not a regulatory measure. OSFI's guideline on the internal capital adequacy assessment (E-19) expects a board-owned assessment of all material risks, including those outside the regulatory minimum, and OSFI's model risk guideline (E-23) applies to the models used. This document is not regulatory guidance.

## Related documents

*Regulatory Capital Ratio Calculation*, *Funds Transfer Pricing Methodology*, *Enterprise Stress Testing and Capital Projection*, *Risk Appetite Framework*.
