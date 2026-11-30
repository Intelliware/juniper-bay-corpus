---
title: "Net Cumulative Cash Flow and Survival Horizon: Parameter Schedule"
id: liquidity-survival-horizon-parameters
division: treasury
classification: confidential:treasury
doc_type: parameter-schedule
owner: "Head of Liquidity Management"
version: "1.7"
effective: 2026-06-01
review: 2027-06-01
summary: "Current survival horizon limits by scenario and currency and the stress run-off, drawdown and haircut assumptions, with a worked example."
systems: [treasury-ops, keystone-alm]
policies: [liquidity-risk-policy, stress-testing-policy]
refers_to: [liquidity-survival-horizon, liquidity-risk-policy-limits-schedule]
related: [liquidity-risk-policy, risk-appetite-framework-limits-schedule, recovery-plan-limits-schedule, alco-minutes-2026-05, stress-testing-policy]
---

# Net Cumulative Cash Flow and Survival Horizon: Parameter Schedule

## Purpose

This schedule holds the calibrated values used with the *Net Cumulative Cash Flow and Survival Horizon* methodology. The combined-scenario limit is also recorded in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*, which is the source of record for it. The Board's survival horizon floor is lower and is in the *Risk Appetite Framework: Limits and Delegated Authorities Schedule*.

## Survival horizon limits

| Scenario | Management minimum | Effective | Previous value | Approved by |
|---|---|---|---|---|
| Combined | 96 days | 2026-02-01 | 93 days | Risk Committee of the Board |
| Idiosyncratic | 120 days | 2026-06-01 | 115 days | ALCO |
| Market-wide | 108 days | 2026-06-01 | 105 days | ALCO |
| Combined, Canadian dollars and US dollars each | 34 days | 2026-06-01 | 30 days | ALCO |

The milder scenarios have longer minimums because each is less severe than the combined scenario. The 2026-06-01 revision followed the annual scenario recalibration.

## Stress assumptions for the first 30 days

| Assumption | Idiosyncratic | Market-wide | Combined |
|---|---|---|---|
| Run-off of insured stable retail deposits | 3.5% | 2.0% | 4.5% |
| Run-off of uninsured and less stable retail deposits | 12.5% | 8.0% | 15.5% |
| Maturing unsecured wholesale funding not rolled | 100% | 70% | 100% |
| Drawdown of committed corporate credit facilities | 9.5% | 7.0% | 12.5% |
| Additional haircut on non-Level 1 liquid assets | 0.0 percentage points | 6.5 percentage points | 8.0 percentage points |

Rationale: assumptions are calibrated to the worst 30-day movement in the lookback and to the supervisory runoffs in OSFI's Liquidity Adequacy Requirements, with an overlay for rate-sensitive balances. The assumptions for days 31 to 365 decay linearly to the contractual profile by month 12. They were last recalibrated on 2026-06-01; previous values were 3.0%, 1.5% and 4.0% for insured stable deposits, and 11.0%, 7.0% and 14.0% for uninsured and less stable deposits.

## Review triggers

The assumptions are reviewed early if the retail deposit base falls more than 2.5% in a quarter, if the share of wholesale funding passes its management limit, if OSFI changes the NCCF instructions, or if a recovery indicator reaches amber in the *Recovery Plan: Limits and Delegated Authorities Schedule*. ALCO approves assumption changes and the Risk Committee of the Board approves the combined limit.

## Worked example with current values

The methodology's illustrative position gives horizons of 107 days for the combined scenario, 136 days for the idiosyncratic scenario and 125 days for the market-wide scenario. In the US-dollar run the combined horizon is 41 days.

- Combined: 107 days against a minimum of 96 days leaves 11 days of headroom.
- Idiosyncratic: 136 days against 120 days leaves 16 days.
- Market-wide: 125 days against 108 days leaves 17 days.
- US dollars, combined: 41 days against 34 days leaves 7 days. This is the tightest margin, so the Group Treasurer asks for the US-dollar buffer to be reviewed.

In the same combined run, CAD 180 billion of uninsured and less stable retail deposits runs off by 180 × 15.5% = CAD 27.9 billion in the first 30 days, compared with CAD 22.5 billion under the idiosyncratic scenario.
