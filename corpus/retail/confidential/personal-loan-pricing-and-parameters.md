---
title: "Personal loan: Pricing and Risk Parameters"
id: personal-loan-pricing-and-parameters
division: retail
classification: confidential:retail
doc_type: pricing-parameters
owner: "Head of Lending Products, Personal Banking"
version: "5.1"
effective: 2026-02-01
review: 2027-02-01
summary: "Confidential decision cut-offs, pricing tiers and term limits for the unsecured personal loan."
systems: [pilot, bureau-gateway, keelson, lighthouse]
products: [personal-loan]
policies: [retail-credit-policy, model-risk-policy, ftp-policy]
related: [personal-loan-operating-guide, retail-credit-policy-limits-schedule, personal-loc-pricing-and-parameters, credit-card-pricing-and-parameters, retail-personal-lending-overview]
---

# Personal loan: Pricing and Risk Parameters

The personal loan is an unsecured loan decided by the retail credit decision engine, Pilot. This document restates the decision cut-offs from the *Retail Credit Decisioning Policy* that apply to the personal loan and sets the product's pricing tiers and term limits. Where this document and the *Retail Credit Decisioning Policy* differ, that policy governs and this document must be corrected. All figures are fictional and illustrative. Staff guidance is in the *Personal loan: Staff Operating Guide*.

## Bureau score outcomes

| Bureau score | Outcome |
|---|---|
| Below 560 | Auto-decline |
| 560 to 639 | Refer to Retail Credit Underwriting |
| 640 to 719 | Approve if debt-service ratios and policy checks pass |
| 720 and above | Approve at the best pricing tier if checks pass |

The personal loan auto-decline cut-off is 560. Branch staff cannot override a decline at this level. A file with no bureau score (a thin file) is always referred, never auto-declined.

## Debt service and exposure

The maximum total debt service (TDS) ratio for approval is 42 percent. Files between 42 and 46 percent are referred, and above 46 percent are declined. Maximum unsecured exposure per client for a personal loan is 50,000 Canadian dollars. Total unsecured exposure across the bank may not exceed CAD 75,000 without the approval of the Chief Retail Credit Officer. An underwriting manager may override the score by one band, up to 20 points, for a client with a 3-year deposit relationship and no overdraft events in 12 months. If overrides exceed 5 percent of decisions in a month, the Credit Risk Committee reviews the cut-offs.

## Pricing tiers

Loan pricing is a margin over the Treasury funding rate for the term, set by tier.

| Tier | Bureau score | Margin over funding |
|---|---|---|
| A | 720 and above | 2.40 percentage points |
| B | 640 to 719 | 3.95 percentage points |
| Referred and approved | 560 to 639 | Set by the underwriter inside the tier B margin plus the band premium in Pilot |

Rate discounts follow the ladder in the *Retail Pricing Exception Authorities*: a Branch Manager may discount up to 0.25 percentage points off the advertised rate, and more goes to the District Manager. A discount applies to the original term only and cannot go below the Treasury funding floor.

## Term and amount

The maximum term of a personal loan is 84 months. Longer terms are not offered, because the loss given default rises with term in the portfolio data. The minimum amount is set in the product configuration in Keelson and is not a policy figure.

## Model governance

The decision rules and scorecards are validated under the *Model Risk Management Policy*. Cut-off changes need Credit Risk Committee approval and testing in Pilot before they go live.

## Who may change what

| Parameter | Decision owner |
|---|---|
| Score cut-offs, TDS limits, exposure limits | Chief Retail Credit Officer through the Credit Risk Committee |
| Pricing tier margins | Retail Pricing Committee with Treasury |
| Maximum term | Head of Lending Products with Retail Credit Risk |
