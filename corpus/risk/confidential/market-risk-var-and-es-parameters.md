---
title: "Value at Risk, Stressed VaR and Expected Shortfall: Parameter Schedule"
id: market-risk-var-and-es-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Market Risk"
version: "5.2"
effective: 2026-05-04
review: 2027-05-04
summary: "Current stressed-period window, expected shortfall limits, backtesting multipliers and early-warning triggers for the trading book market risk measures."
systems: [meridian-risk, crestline]
refers_to: [market-risk-var-and-es]
related: [market-risk-var-and-es, market-risk-policy-limits-schedule, risk-appetite-framework-limits-schedule, model-committee-minutes-2026-05]
---

# Value at Risk, Stressed VaR and Expected Shortfall: Parameter Schedule

## Purpose

This schedule holds the calibrated values behind the *Value at Risk, Stressed VaR and Expected Shortfall* methodology. It is confidential because it shows how Market Risk constrains the trading book. VaR, stressed VaR, desk sub-limits, stop-loss triggers and the backtesting exception counts for escalation are not repeated here: they are in the *Market Risk Policy: Limits and Delegated Authorities Schedule*, and the Board limits are in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule*. Meridian reads the values below.

## Parameters

| Parameter | Current value | Previous value | Effective | Approved by |
|---|---|---|---|---|
| Stressed period | The 250 business days starting 2 March 2020 | The 250 business days starting 2 September 2008 | 2026-05-04 | Model Risk Committee |
| Trading book expected shortfall (97.5%, liquidity-adjusted), management limit | CAD 71.5 million | CAD 66 million | 2026-05-04 | Enterprise Risk Committee |
| Expected shortfall amber level | CAD 60.8 million | CAD 56 million | 2026-05-04 | Enterprise Risk Committee |
| Management VaR multiplier while backtesting is amber | 1.15 | 1.10 | 2026-05-04 | Enterprise Risk Committee |
| Reference add-on for the Enterprise Risk Committee in the red zone | 1.40 | 1.30 | 2026-05-04 | Enterprise Risk Committee |
| P&L attribution early warning, Spearman correlation | Below 0.86 | Below 0.82 | 2026-05-04 | Model Risk Committee |
| P&L attribution early warning, Kolmogorov-Smirnov statistic | Above 0.075 | Above 0.09 | 2026-05-04 | Model Risk Committee |
| Proxy contribution early warning | 6.5% of VaR | 8% | 2026-05-04 | Model Risk Committee |
| Stressed period reselection trigger | Candidate window SVaR 5.5% above the current window | 5% | 2026-05-04 | Model Risk Committee |

## Rationale

- The stressed period moved to the 2020 window after the annual search showed it produced a larger stressed VaR than the 2008 window for the current portfolio mix, which holds more rates and credit risk than in 2008.
- The multiplier of 1.15 applies to reported VaR in limit utilization reports for as long as the rolling 250-day exception count is amber. It does not change regulatory capital.
- The reference add-on of 1.40 is a starting point. The Enterprise Risk Committee may choose a different value for a red zone with the Chief Risk Officer's recommendation.
- Attribution early warnings are set tighter than the regulatory thresholds so Market Risk can act before a desk loses internal-model eligibility.

## Review triggers

Market Risk reopens the schedule when the stressed VaR to VaR ratio moves outside its normal range for 20 consecutive business days, when a new desk or product with more than 5% of aggregate VaR is added, when backtesting turns red, or at the annual calibration each April.

## Worked example

Current values. On a day when the rolling 250-day exception count is 4 (amber in the market risk limits schedule), Meridian reports unadjusted aggregate VaR of CAD 41.0 million.

1. Limit utilization uses 41.0 × 1.15 = CAD 47.15 million.
2. The management limit in the market risk limits schedule is CAD 46 million, so the adjusted figure is 2.5% above it.
3. An excess of up to 5% for up to two business days is approved by the Head of Market Risk; the excess is logged in Meridian.

On the same day aggregate expected shortfall is CAD 58.7 million, below the CAD 60.8 million amber level and 82.1% of the CAD 71.5 million limit.
