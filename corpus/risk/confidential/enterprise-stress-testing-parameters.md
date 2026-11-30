---
title: "Enterprise Stress Testing and Capital Projection: Parameter Schedule"
id: enterprise-stress-testing-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Enterprise Risk and Risk Appetite"
version: "3.2"
effective: 2026-06-01
review: 2027-06-01
summary: "Current severe scenario quarterly paths, translation multipliers, revenue and RWA sensitivities and management buffer for the enterprise stress test."
systems: [meridian-risk, capital-calc, ifrs9-engine]
refers_to: [enterprise-stress-testing]
related: [enterprise-stress-testing, stress-testing-policy-limits-schedule, risk-appetite-framework-limits-schedule, irb-risk-weighted-assets-parameters]
---

# Enterprise Stress Testing and Capital Projection: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Enterprise Stress Testing and Capital Projection* methodology. It is confidential because the translation of macroeconomic variables into losses, revenue and risk-weighted assets shows the bank's capital sensitivity. The scenario peak values (GDP, unemployment, house prices and the others), the depletion tolerance, the post-stress CET1 floor, the liquidity horizon and the management action caps are in the *Enterprise Stress Testing Policy: Limits and Delegated Authorities Schedule* and are not repeated. The quarterly paths below end in those peaks.

## Severe scenario quarterly paths (FY2027 cycle)

| Quarter | Unemployment rate | House prices, change from peak | Real GDP, change from start |
|---|---|---|---|
| Q1 | 7.0% | −4% | −1.2% |
| Q2 | 8.6% | −10% | −2.9% |
| Q3 | 10.1% | −17% | −4.4% |
| Q4 | 11.2% | −23% | −5.2% |
| Q5 | 11.8% | −28% | −5.4% |
| Q6 | 11.6% | −31% | −5.1% |
| Q7 | 11.0% | −31% | −4.3% |
| Q8 | 10.3% | −30% | −3.2% |
| Q9 | 9.6% | −28% | −2.1% |

The base unemployment rate at the start of the horizon is 6.1%.

## Translation parameters

The PD multiplier for quarter q is 1 + (peak multiplier − 1) × (unemployment in q − 6.1%) / (11.8% − 6.1%). The LGD uplift for quarter q is the peak uplift times the house price fall in q divided by 31%.

| Segment | Peak PD multiplier | Peak LGD uplift |
|---|---|---|
| Residential mortgage | 3.4 | 10.5 percentage points |
| Home equity line of credit | 3.1 | 9.0 percentage points |
| Credit cards | 2.2 | 0 |
| Other retail | 2.5 | 0 |
| Large corporate | 3.0 | 0 |
| Mid-market commercial | 3.8 | 6.0 percentage points |
| Commercial real estate | 4.6 | 13.5 percentage points |
| Agriculture | 2.9 | 4.0 percentage points |

## Revenue, RWA and management parameters

| Parameter | Current value | Previous value |
|---|---|---|
| Net interest income, change against base over the horizon | −4.2% | −3.5% |
| Fee and other revenue, change against base | −12% | −10% |
| Credit RWA inflation from rating migration at peak | +8.5% | +7.0% |
| Market risk RWA at the instant shock | +24% | +20% |
| Management buffer above the internal floor | 0.30 percentage points | 0.25 |

The Enterprise Risk Committee approved the translation parameters on 2026-05-19. The PD multipliers were re-estimated on the 2008 to 2010 and 2020 episodes and a Canadian regional housing downturn; the commercial real estate multiplier rose after office valuations fell further than assumed.

## Review triggers

The schedule is refreshed each May for the FY cycle, and reopened when a back-test of the prior year's translation shows losses outside the severe-scenario estimate by more than 20%, when a segment's EAD changes by more than 15% in a year, or when the Risk Committee of the Board changes the severe scenario.

## Worked example

Current values. Take the residential mortgage book with EAD CAD 100,000 million, a base PD of 0.37% and a base LGD of 14.8% (from the *Credit Risk-Weighted Assets under the Internal Ratings-Based Approach: Parameter Schedule*), in quarter Q3.

1. Unemployment is 10.1%, so the fraction of the way to the peak is (10.1 − 6.1) / (11.8 − 6.1) = 0.7018. The PD multiplier is 1 + 2.4 × 0.7018 = 2.684 and the stressed PD is 0.993%.
2. House prices are 17% below peak, so the LGD uplift is 10.5 × 17 / 31 = 5.76 percentage points and the stressed LGD is 20.56%.
3. Quarterly loss = 0.993% × 20.56% × 100,000 / 4 = CAD 51.0 million, against a base quarterly loss of CAD 13.7 million.

