---
title: "Value at Risk, Stressed VaR and Expected Shortfall"
id: market-risk-var-and-es
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Market Risk"
version: "5.2"
effective: 2026-05-04
review: 2027-05-04
summary: "How Meridian calculates one-day 99% historical-simulation VaR, stressed VaR and 97.5% expected shortfall with liquidity horizons, and how backtesting exceptions are counted."
systems: [meridian-risk, crestline]
policies: [market-risk-policy, trading-limits-policy]
refers_to: [market-risk-var-and-es-parameters]
related: [sop-daily-var-and-backtesting, market-risk-policy-limits-schedule, risk-market-risk-procedure, counterparty-credit-exposure, meridian-risk-system-overview]
---

# Value at Risk, Stressed VaR and Expected Shortfall

## Purpose and scope

This methodology explains how Market Risk measures trading book risk for limits, internal reporting and the regulatory market risk framework. It covers all Capital Markets desks and Corporate Treasury positions held in the trading book. Meridian produces the numbers each business day from positions in Crestline and market data from Ticker. Desk heads, the Capital Markets Risk Committee and the Enterprise Risk Committee use them to monitor limits; the *Regulatory Capital Ratio Calculation* uses the expected shortfall and standardized capital outputs.

## Formula

```text
P&L_i     = Value(portfolio today, risk factors moved by the changes seen on historical day i) − Value(portfolio today)
VaR_99    = − (5th-worst P&L out of the 500 scenarios)                  one-day, equally weighted, full revaluation
SVaR      = same calculation, using the 250 business days of the stressed period instead of the last 500 days
ES_97.5   = average of the worst 2.5% of scenario P&Ls (12.5 of 500; the 13th scenario counts half)
ES_T      = √( ES_T(P)^2 + Σ over j = 2..5 of [ ES_T(P, j) × √( (LH_j − LH_(j−1)) / T ) ]^2 ),   T = 10 days
```

ES_T(P) is the ES with all risk factors shocked over T days. ES_T(P, j) is the ES with only the factors whose liquidity horizon LH is at least LH_j shocked. The five regulatory liquidity horizons are 10, 20, 40, 60 and 120 days. VaR over longer horizons is scaled by the square root of time only for internal reporting.

The backtest compares VaR with actual and hypothetical P&L over a rolling 250 business days:

```text
Exception on day d  if  P&L_d < −VaR_(d−1)
Exceptions = count over the last 250 business days, reported against actual and hypothetical P&L separately
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| P&L_i | Hypothetical profit or loss for historical scenario i | CAD | Meridian |
| Risk factor changes | Absolute or relative moves in rates, spreads, FX, equity, commodity and volatility factors | Various | Ticker |
| LH_j | Liquidity horizon for category j | Days | Meridian reference data |
| T | Base horizon of 10 days | Days | Method |
| Stressed period | The 250-day window of greatest portfolio loss | Dates | Market Risk |

## Conventions

- Valuation is end of day in New York for all desks, with positions frozen at that time. Late trades are captured the next business day.
- Risk factors that do not have enough data are proxied; non-modellable factors are charged separately under the regulatory framework.
- P&L is in CAD. Foreign currency P&L is converted at the end-of-day Bank of Canada rate.
- A stale price older than the limit in the *Market Risk Policy: Limits and Delegated Authorities Schedule* is treated conservatively.
- On a holiday in one market, that market's factors carry the previous day's value and the scenario change is zero.
- VaR is read directly from the ordered scenarios with no interpolation between them.

## Worked example

Illustrative values, not current parameters.

The worst eight of 500 scenario P&Ls (CAD millions) are −12.4, −11.8, −10.9, −10.2, −9.6, −9.1, −8.8 and −8.5.

1. VaR_99 is the 5th worst, so VaR = CAD 9.6 million.
2. Suppose the next five worst are −8.2, −7.9, −7.7, −7.4 and −7.2. ES_97.5 averages the 12 worst plus half the 13th: (112.5 + 0.5 × 7.2) / 12.5 = CAD 9.288 million.
3. The liquidity-horizon cascade uses ES_10(P) = 24.0 and, for factors with horizons of at least 20, 40, 60 and 120 days, ES values of 14.0, 8.0, 5.0 and 2.5. ES_T = √(24.0² + (14.0 × √1)² + (8.0 × √2)² + (5.0 × √2)² + (2.5 × √6)²) = CAD 31.42 million.
4. Over 250 days a firm records 4 exceptions. The regulatory zone is green (0 to 4). Internal escalation follows the thresholds in the *Market Risk Policy: Limits and Delegated Authorities Schedule*, which are stricter.

## Parameters

The calibrated parameters are the stressed-period window, the expected shortfall limits, the management multiplier applied while backtesting is in the amber zone, the reference add-on that the Enterprise Risk Committee considers for the red zone, the profit and loss attribution early warnings and the proxy usage trigger. Current values are in the *Value at Risk, Stressed VaR and Expected Shortfall: Parameter Schedule*. VaR, stressed VaR and desk limits, and the backtesting exception counts that trigger escalation, are in the *Market Risk Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Market Risk owns the method. The Model Risk Committee approves changes to the historical window, revaluation approach or liquidity horizon assignments. Model Risk Management validates Meridian annually. Market Risk reconciles Meridian positions to Crestline each morning and investigates breaks above the agreed tolerance before limits are published. Daily production follows *Daily VaR Production and Backtesting*.

## Regulatory basis

OSFI's CAR chapter on market risk adopts the revised Basel market risk framework: expected shortfall at 97.5%, liquidity horizons, desk-level backtesting and profit and loss attribution. The internal VaR and stressed VaR remain the basis for limits. This document is not regulatory guidance.

## Related documents

*Daily VaR Production and Backtesting*, *Market Risk Policy*, *Market Risk Policy: Limits and Delegated Authorities Schedule*, *Meridian System Overview*, *Counterparty Credit Exposure and SA-CCR*.
