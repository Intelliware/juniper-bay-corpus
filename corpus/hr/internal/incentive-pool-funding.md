---
title: "Incentive Pool Funding"
id: incentive-pool-funding
division: hr
classification: internal
doc_type: calculation-methodology
owner: "Head of Total Rewards (Compensation and Benefits)"
version: "2.1"
effective: 2026-09-01
review: 2027-09-01
summary: "How Juniper Bay sizes the annual short-term incentive pool from adjusted net income against plan, applies the Chief Risk Officer's risk modifier and allocates the pool to awards."
systems: [crewlist, payroll]
policies: [compensation-policy]
refers_to: [incentive-pool-funding-parameters]
related: [compensation-policy, compensation-policy-limits-schedule, deferred-compensation-vesting, hr-total-rewards-compensation-and-benefits-procedure, hr-committee-terms-of-reference]
---

# Incentive Pool Funding

## Purpose and scope

This methodology explains how Juniper Bay turns the year's financial result into the size of the enterprise short-term incentive pool, and how that pool is cut into divisional and individual awards. It covers all employees eligible for the annual incentive under the *Compensation Policy*. The Human Resources Committee of the Board relies on the result when it approves the pool; Total Rewards (Compensation and Benefits) runs the calculation in Crewlist, and Payline pays what is approved.

The method does not set pay for individuals. It sets the envelope that managers allocate within.

## Formula

Step 1. Business performance multiplier, read from the funding curve:

```text
Performance ratio = Adjusted net income (actual) ÷ Adjusted net income (plan)
Business performance multiplier (BPM) =
    0                                   if ratio < threshold point
    linear interpolation between curve points, ratio at or above threshold
    cap multiplier                      if ratio ≥ stretch point
```

Step 2. Enterprise pool:

```text
Pool = Σ over eligible employees (target incentive) × BPM × Risk modifier
```

Step 3. Divisional pool, allocated by the Chief Financial Officer and the Chief Human Resources Officer:

```text
Divisional pool = Pool × (division's Σ target incentives ÷ enterprise Σ target incentives) × divisional adjustment
```

The divisional adjustment is neutral by default and is used only to reflect a division's own result against its own plan, so that the adjustments across divisions net to zero.

Step 4. Individual award:

```text
Award = Target incentive × (Divisional pool ÷ Divisional Σ target incentives) × Individual rating multiplier
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Target incentive | Employee's target award as a share of base salary, at the 31 October salary | CAD | Crewlist |
| Adjusted net income | Net income after the adjustments set by the Chief Financial Officer for items outside management's control | CAD | Chief Financial Officer's year-end pack |
| Curve points | Ratio and multiplier pairs on the funding curve | ratio, multiplier | Parameter schedule |
| Risk modifier | Factor set by the Chief Risk Officer for risk appetite breaches, audit and regulatory findings and conduct events | multiplier | Chief Risk Officer's report |
| Individual rating multiplier | Factor tied to the employee's year-end performance rating | multiplier | Crewlist |

## Conventions

- Adjusted net income is for the fiscal year, November 1 to October 31, in Canadian dollars.
- The BPM is rounded to four decimals before it is applied. Pool and awards are rounded to the nearest dollar.
- A performance ratio below the threshold point means a BPM of zero; the Human Resources Committee of the Board may still approve a discretionary pool and records the reason.
- Target incentives are pro-rated for part-year employees and for approved leaves. Employees who resign before the payment date are not counted.
- The Committee may reduce the calculated pool at its discretion. It may not raise it above the cap.
- Awards above the delegated limits are approved as set out in the *Compensation Policy: Limits and Delegated Authorities Schedule*.

## Worked example

Illustrative values, not current parameters. Assume an illustrative curve with a threshold at 90 percent of plan (BPM 0.50), target at 100 percent (BPM 1.00) and a stretch point at 110 percent (BPM 1.30). Aggregate target incentives are CAD 200,000,000.

1. Adjusted net income is 96 percent of plan. The ratio lies between the threshold and target points: BPM = 0.50 + (96 − 90) ÷ (100 − 90) × (1.00 − 0.50) = 0.8000.
2. The Chief Risk Officer sets an illustrative risk modifier of 0.95.
3. Pool = 200,000,000 × 0.8000 × 0.95 = CAD 152,000,000.
4. A division holding 10 percent of aggregate targets with a neutral adjustment receives CAD 15,200,000, which is 0.76 of its targets.
5. An employee with a target of CAD 42,500 and an individual rating multiplier of 1.10 receives 42,500 × 0.76 × 1.10 = CAD 35,530.

## Parameters

The calibrated parameters are the curve points (threshold, target and stretch), the pool floor and cap, the range within which the risk modifier may move, and the range of the individual rating multiplier. Current values are in the *Incentive Pool Funding: Parameter Schedule*. The method never states them, and a reader who needs a number reads it there.

## Controls and governance

- The Head of Total Rewards owns this method. Changes to the formula or curve shape go to the Human Resources Committee of the Board.
- Total Rewards reproduces the pool independently from Crewlist data; a second analyst signs off the workbook before it goes to the Chief Financial Officer.
- The Chief Risk Officer's modifier and its rationale are minuted in the Committee's papers.
- Internal Audit reviews the calculation annually. Payline never calculates award size; it loads approved awards.

## Regulatory basis

The OSFI Corporate Governance Guideline puts oversight of compensation with the Board. Juniper Bay also follows the Financial Stability Board's Principles for Sound Compensation Practices, which tie incentive funding to risk-adjusted results and discourage rewards that outrun risk appetite.

## Related documents

*Compensation Policy*; *Compensation Policy: Limits and Delegated Authorities Schedule*; *Deferred Compensation, Vesting and Clawback*; *Annual Merit and Incentive Cycle Procedure*.
