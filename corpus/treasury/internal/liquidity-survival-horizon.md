---
title: "Net Cumulative Cash Flow and Survival Horizon"
id: liquidity-survival-horizon
division: treasury
classification: internal
doc_type: calculation-methodology
owner: "Head of Liquidity Management"
version: "2.2"
effective: 2026-06-01
review: 2027-06-01
summary: "How Juniper Bay builds net cumulative cash flow by time bucket under stress and derives the survival horizon in days."
systems: [treasury-ops, keystone-alm]
policies: [liquidity-risk-policy, stress-testing-policy]
refers_to: [liquidity-survival-horizon-parameters, liquidity-risk-policy-limits-schedule]
related: [liquidity-risk-policy, stress-testing-policy, treasury-liquidity-management-procedure, lcr-calculation, osfi-lar-compliance-mapping]
---

# Net Cumulative Cash Flow and Survival Horizon

## Purpose and scope

The Liquidity Coverage Ratio covers 30 days. The net cumulative cash flow (NCCF) report, which OSFI requires monthly, shows how long the bank could keep paying its obligations over a longer horizon if funding markets closed. This methodology explains how Corporate Treasury builds the NCCF from contractual and behavioural cash flows, applies the internal stress scenarios, and measures the survival horizon in days. It is used by the Head of Liquidity Management, ALCO and the contingency funding plan. It covers the consolidated bank and each major currency. The limits and stress assumptions are in the *Net Cumulative Cash Flow and Survival Horizon: Parameter Schedule*.

## Formula

Step 1. Net cash flow in each bucket b:

```text
Net flow(b) = inflows(b) - outflows(b)
Inflows and outflows use contractual maturities, adjusted by the behavioural and stress assumptions of the scenario
```

Step 2. Cumulative position, starting from the counterbalancing capacity at the first day:

```text
Capacity(0)     = sum of liquid assets x (1 - haircut) + available contingent funding
Position(b)     = Position(b-1) + Net flow(b)
```

Step 3. Survival horizon, interpolating linearly inside the bucket where the position first turns negative. If bucket b runs from day s to day e and Position(b-1) is positive:

```text
Horizon = s + (e - s) x Position(b-1) / ( - Net flow(b) )
```

Step 4. The binding horizon is the lowest of the scenario horizons and is compared with the limit for that scenario.

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Bucket | Time band: weekly for the first four weeks, then monthly to 12 months | days | OSFI's NCCF reporting format |
| Net flow | Inflows less outflows, after scenario assumptions | CAD | Keystone, Sounding Line |
| Capacity | Liquid assets after haircuts plus available central bank and market funding | CAD | Sounding Line, Keystone |
| Haircut | Market value discount on each class of liquid asset, with scenario add-ons | percent | Parameter schedule |
| Run-off and drawdown | Share of deposits leaving and of commitments drawn by scenario | percent | Parameter schedule |

## Conventions

- There are three internal scenarios. The idiosyncratic scenario is a bank-specific loss of confidence. The market-wide scenario is a disruption in funding markets that affects all banks. The combined scenario applies both at once and is the scenario for the management limit.
- Demand deposits run off weekly in the first month and monthly afterwards. Small-business deposits per account are capped for outflow purposes in line with OSFI's NCCF instructions.
- Maturing wholesale funding is assumed not to roll in the scenarios, in whole or in part according to the scenario. Maturing assets are assumed to be collected only when they are not needed for the franchise.
- Contingent drawdowns on committed facilities begin in the first week.
- Assets used as capacity must be unencumbered at day 0 and eligible for repo or sale. Central bank facilities count only for collateral pre-positioned.
- The horizon is reported in whole days, rounded to the nearest day. A position that stays positive through the 12-month window is reported as more than 365 days.
- The calculation is run daily for the combined scenario and monthly for the others, and again by currency for Canadian and US dollars.

## Worked example

Illustrative values, not current parameters. Counterbalancing capacity at day 0 is CAD 235.0 billion. Under the combined scenario the net flows by bucket, in CAD billions, are shown with the resulting position.

| Bucket (days) | Net flow | Position at bucket end |
|---|---|---|
| 1 to 7 | −62.0 | 173.0 |
| 8 to 14 | −34.0 | 139.0 |
| 15 to 21 | −24.0 | 115.0 |
| 22 to 30 | −19.0 | 96.0 |
| 31 to 60 | −41.0 | 55.0 |
| 61 to 90 | −30.0 | 25.0 |
| 91 to 120 | −45.0 | −20.0 |

The position first turns negative in the bucket ending at day 120, which starts at day 90 with a position of 25.0. Horizon = 90 + 30 × 25.0 / 45.0 = 106.7, reported as 107 days.

For the milder scenarios, represent each by scaling the combined outflows (illustratively 85% for idiosyncratic and 90% for market-wide), using the longer buckets to 12 months. Horizons are then 136 days for the idiosyncratic scenario and 125 days for the market-wide scenario. The combined scenario at 107 days is the binding horizon and is the one compared with the combined limit.

## Parameters

The calibrated parameters are the survival horizon limits for each scenario and for each major currency, the stress run-off and drawdown assumptions by scenario, and the additional haircut on non-Level 1 assets. Current values are in the *Net Cumulative Cash Flow and Survival Horizon: Parameter Schedule*. The combined-scenario management limit is also in the *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Liquidity Management owns the method, and the *Enterprise Stress Testing Policy* governs scenario design. Scenario assumptions are approved by ALCO after review by Liquidity and IRRBB Oversight in Risk Management, and are recalibrated at least annually. Keystone cash flow mappings are reconciled to the general ledger monthly. A horizon below its limit is reported to the Chief Financial Officer and the Chief Risk Officer the same day, and the Group Treasurer assesses whether to move the contingency funding plan to its next stage.

## Regulatory basis

OSFI's Liquidity Adequacy Requirements guideline sets the NCCF reporting format and its assumptions; OSFI uses the results to judge whether survival horizons are adequate rather than applying a published minimum. OSFI's *Liquidity Principles* guideline (B-6) requires internal stress testing and a contingency funding plan.

## Related documents

*Liquidity and Funding Risk Policy*, *Enterprise Stress Testing Policy*, *Liquidity Coverage Ratio Calculation*, *Liquidity Management: Operating Procedure*.
