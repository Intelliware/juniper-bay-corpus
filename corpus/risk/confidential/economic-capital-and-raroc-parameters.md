---
title: "Economic Capital and Risk-Adjusted Return: Parameter Schedule"
id: economic-capital-and-raroc-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Enterprise Risk and Risk Appetite"
version: "2.5"
effective: 2026-04-01
review: 2027-04-01
summary: "Current economic capital confidence level, diversification matrix and cap, capital benefit rate and hurdle rate."
systems: [meridian-risk, capital-calc]
refers_to: [economic-capital-and-raroc]
related: [economic-capital-and-raroc, risk-appetite-framework-limits-schedule, capital-management-policy-limits-schedule, erc-minutes-2026-05]
supersedes: [economic-capital-and-raroc-parameters-v1]
---

# Economic Capital and Risk-Adjusted Return: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Economic Capital and Risk-Adjusted Return* methodology. It is confidential because the confidence level, correlations and hurdle rate reveal the bank's internal capital view and its return expectations for each business. The Board capital floors are in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule* and the management capital targets are in the *Capital Management Policy: Limits and Delegated Authorities Schedule*.

## Parameters

| Parameter | Current value | Previous value | Effective | Approved by |
|---|---|---|---|---|
| Target confidence level, one year | 99.94% | 99.95% | 2026-04-01 | Risk Committee of the Board |
| Diversification benefit cap | 24.5% of stand-alone capital | 27% | 2026-04-01 | Enterprise Risk Committee |
| Capital benefit rate | 3.35% | 3.60% | 2026-04-01 | Enterprise Risk Committee |
| RAROC hurdle rate | 10.6% | 10.2% | 2026-04-01 | Enterprise Risk Committee |

The capital benefit rate follows the five-year Treasury funding rate set in the *Funds Transfer Pricing Policy* process and is reset at each annual review.

## Diversification matrix

Correlations between stand-alone economic capital by risk type.

| Pair | Correlation | Previous |
|---|---|---|
| Credit and market | 0.37 | 0.40 |
| Credit and operational | 0.18 | 0.20 |
| Credit and business | 0.27 | 0.30 |
| Credit and interest rate | 0.41 | 0.40 |
| Market and operational | 0.14 | 0.15 |
| Market and business | 0.31 | 0.30 |
| Market and interest rate | 0.52 | 0.50 |
| Operational and business | 0.23 | 0.25 |
| Operational and interest rate | 0.08 | 0.10 |
| Business and interest rate | 0.34 | 0.35 |

If the matrix produces a benefit above the cap, the benefit is limited to the cap and the aggregated capital rises accordingly.

## Rationale

- The confidence level moved from 99.95% to 99.94% to align with the target rating in the internal capital adequacy assessment after the annual rating agency capital benchmarking. The Risk Committee of the Board approved it.
- Correlations were re-estimated from the 2008 to 2025 history of quarterly losses and from the stress test. Credit and market fell as trading book credit exposure shrank; credit and interest rate rose after the FY2025 renewal-shock analysis.
- The hurdle rate rose with the bank's cost of equity estimate.

## Review triggers

The matrix and hurdle rate are reviewed each April. They are reopened if the diversification benefit approaches the cap, if a risk type changes by more than 15% in a quarter, or if the cost of equity changes by more than 0.5 percentage points.

## Worked example

Current values. Stand-alone economic capital in CAD millions is credit 6,000, market 900, operational 1,200, business 700 and interest rate risk 800 (sum 9,600).

1. Aggregating with the matrix gives EC_total = 7,384.8, a diversification benefit of 2,215.2 or 23.1%, below the 24.5% cap.
2. Attributed capital is credit 5,741.0, market 477.9, operational 427.5, business 298.3 and interest rate 440.0.

A segment has economic capital 1,000, revenue 380, expenses 215 and expected loss 28. With the 26.5% statutory blended tax rate:

3. Pre-tax result = 137; taxes = 36.3; capital benefit = 1,000 × 3.35% = 33.5.
4. RAROC = (137 − 36.3 + 33.5) / 1,000 = 13.42%, which is 2.82 percentage points above the 10.6% hurdle. Economic profit is CAD 28.2 million.
