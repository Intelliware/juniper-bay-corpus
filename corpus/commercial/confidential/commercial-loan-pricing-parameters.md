---
title: "Commercial Loan Risk-Based Pricing: Parameter Schedule"
id: commercial-loan-pricing-parameters
division: commercial
classification: confidential:commercial
doc_type: parameter-schedule
owner: "Head of Commercial Banking (mid-market)"
version: "2.0"
effective: 2026-01-12
review: 2026-07-13
summary: "Current RAROC hurdle, capital attribution ratio, cost-to-serve rates, target margin and pricing exception authority for commercial loans."
systems: [fathom, riskrate, keystone-alm]
policies: [wholesale-credit-policy, ftp-policy]
refers_to: [commercial-loan-pricing]
related: [commercial-term-loan-pricing-and-parameters, commercial-credit-forum-minutes-2026-01, sop-commercial-loan-pricing-exceptions]
supersedes: [commercial-loan-pricing-parameters-v1]
---

# Commercial Loan Risk-Based Pricing: Parameter Schedule

## Purpose and status

This schedule gives the current calibrated parameters for *Commercial Loan Risk-Based Pricing*. It is confidential to Business and Commercial Banking. Product rate floors (for example the term loan and operating line floors) remain in each product's *Pricing and Risk Parameters* document; this schedule governs the model price above those floors. Funds transfer prices and liquidity premiums are set by Corporate Treasury under the Funds Transfer Pricing Policy and are not repeated here.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| RAROC hurdle rate (after tax) | 14.25% | 2026-01-12 | 14.75% | Asset-Liability Committee | Lowered when the group cost of equity assumption fell |
| Capital attribution ratio | 10.75% of risk-weighted assets | 2026-01-12 | 10.5% | Asset-Liability Committee | Carries a management buffer over the regulatory minimum |
| Cost-to-serve, mid-market | 0.43% of average drawn balance | 2026-01-12 | 0.46% | Commercial Credit Forum | FY2026 activity-based cost study |
| Cost-to-serve, commercial real estate | 0.31% of average drawn balance | 2026-01-12 | 0.33% | Commercial Credit Forum | Larger average ticket |
| Cost-to-serve, agriculture | 0.57% of average drawn balance | 2026-01-12 | 0.55% | Commercial Credit Forum | Seasonal servicing and site visits |
| Cost-to-serve, equipment finance | 0.64% of average drawn balance | 2026-01-12 | 0.60% | Commercial Credit Forum | Asset tracking and remarketing effort |
| Target margin | 0.22% of drawn balance | 2026-01-12 | 0.25% | Commercial Credit Forum | Contribution above hurdle return |
| Relationship RAROC floor for exceptions | 11.25% | 2026-01-12 | 11.0% | Senior Credit Committee | Lowest return accepted on a client relationship |
| Exception authority, Relationship Director | up to 0.12 percentage points below the required margin | 2026-01-12 | 0.10 | Chief Commercial Credit Officer | Routine competitive adjustments |
| Exception authority, Head of Commercial Banking (mid-market) | up to 0.27 percentage points below the required margin | 2026-01-12 | 0.25 | Chief Commercial Credit Officer | Senior pricing discretion |
| Exception authority, Chief Commercial Credit Officer | up to 0.45 percentage points below the required margin | 2026-01-12 | 0.40 | Senior Credit Committee | Largest delegated exception |

Anything beyond the Chief Commercial Credit Officer's authority, or any exception where RAROC falls below the relationship floor, goes to the Senior Credit Committee.

## Review triggers

The schedule is reviewed every six months and at each annual budget cycle. It is reviewed sooner when the group hurdle assumption changes, when the activity-based cost study is refreshed, when the average win rate on exceptions exceeds the level reported to the Commercial Credit Forum, or when OSFI changes the risk-weight treatment of the main commercial asset classes.

## Worked example with current values

A mid-market client has CAD 8,000,000 drawn and CAD 2,000,000 undrawn. Inputs from RiskRate and Keystone for the example are PD 0.90%, LGD 35%, a 40% conversion factor, risk weight density 95%, a capital benefit rate of 3.10% and a standby fee of 0.25% on the undrawn amount.

- EAD = 8,000,000 + 0.4 × 2,000,000 = CAD 8,800,000. Expected loss = 0.009 × 0.35 × 8,800,000 = CAD 27,720.
- RWA = 8,360,000. Capital at the 10.75% attribution is CAD 898,700.
- Capital charge = 898,700 × (0.1425 ÷ 0.735 − 0.031) = CAD 146,378.
- Liquidity premium of 0.15% costs CAD 12,000; cost-to-serve at 0.43% is CAD 34,400; the 0.22% target margin is CAD 17,600; fee income is CAD 5,000.
- Required margin = (12,000 + 27,720 + 146,378 + 34,400 + 17,600 − 5,000) ÷ 8,000,000 = 2.91% over the funds transfer price.
- The director offers 2.70%. RAROC is 14.29%, above the 14.25% hurdle and the 11.25% floor. The price is 0.21 percentage points below the required margin, which is within the Head of Commercial Banking (mid-market)'s 0.27 but above the Relationship Director's 0.12, so the Head must approve.

## Governance

Changes are proposed by the Head of Commercial Banking (mid-market) with Corporate Treasury and Risk Management, reviewed by the Commercial Credit Forum and approved as shown. Staff must not disclose these parameters.
