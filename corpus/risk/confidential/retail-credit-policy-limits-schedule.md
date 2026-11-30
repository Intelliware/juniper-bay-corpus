---
title: "Retail Credit Policy: Limits and Delegated Authorities Schedule"
id: retail-credit-policy-limits-schedule
division: risk
classification: confidential:risk
doc_type: limits-schedule
owner: "Chief Risk Officer"
version: "3.5"
effective: 2026-02-01
review: 2027-02-01
summary: "Retail portfolio loss triggers, concentration limits and strategy-change authorities."
systems: [pilot, riskrate, meridian-risk, salvage, ifrs9-engine]
products: [personal-loan, personal-loc, credit-card, auto-loan, hardship-programme]
policies: [retail-credit-policy, credit-risk-policy]
related: [retail-credit-policy, credit-risk-policy-limits-schedule, retail-retail-credit-risk-strategy-procedure, risk-retail-credit-risk-procedure, retail-collections-and-recoveries-procedure]
---

# Retail Credit Policy: Limits and Delegated Authorities Schedule

## Purpose

This schedule sets the portfolio-level triggers and strategy-change authorities that sit above the *Retail Credit Policy*. It deliberately does not repeat decision-engine score cut-offs or per-customer exposure caps; those are owned by Personal Banking and described in the *Retail Credit Decisioning Policy*. This schedule governs what Risk Management does when portfolio performance moves.

## Portfolio loss triggers

Rates are annualized and measured monthly on the Personal Banking portfolios.

| Portfolio | Net write-off rate: amber | Net write-off rate: red |
|---|---|---|
| Credit cards | 3.85% | 4.35% |
| Personal lines of credit | 0.95% | 1.15% |
| Personal loans | 1.55% | 1.80% |
| Auto loans | 0.80% | 0.95% |

| Measure | Amber | Red |
|---|---|---|
| Credit card early delinquency (30 or more days) | 2.6% of balances | 2.9% of balances |
| First-payment default on loans originated in the last 6 months | 0.9% of accounts | 1.3% of accounts |

A red trigger requires the Head of Retail Credit Risk to present a strategy response to the Credit Risk Committee of Personal Banking within 20 business days and to inform the Enterprise Risk Committee.

## Concentration and programme limits

- Unsecured retail credit may not exceed 9.6% of gross loans enterprise-wide, as set in the credit schedule; Retail Credit Risk Strategy monitors it as 14.8% of retail loan balances.
- Accounts in the Financial Hardship Programme may not exceed 1.8% of unsecured retail accounts without a Chief Risk Officer review.
- New-to-credit applicants may not exceed 11% of monthly credit card approvals.
- Originations through third-party point-of-sale partners are limited to 6.2% of unsecured retail originations.

## Strategy-change authorities

| Change | Delegate |
|---|---|
| Strategy change with expected annual loss impact up to CAD 18 million and approval-rate shift up to 1.5 percentage points | Head of Retail Credit Risk Strategy |
| Strategy change up to CAD 45 million and 3.0 percentage points | Chief Retail Credit Officer, with Risk concurrence |
| Larger changes | Enterprise Risk Committee |
| Emergency tightening in response to a red trigger | Chief Risk Officer, notified to the Risk Committee of the Board |

## Model and data controls

Scorecards in Pilot are monitored monthly. A population stability index above the amber level in the *Model Risk Management Policy: Limits and Delegated Authorities Schedule* requires a validation review before the next scheduled strategy change. Collections strategy changes in Salvage follow the same approval table.
