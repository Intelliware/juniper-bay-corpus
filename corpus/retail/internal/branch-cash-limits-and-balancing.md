---
title: "Branch Cash Limits and Teller Balancing"
id: branch-cash-limits-and-balancing
division: retail
classification: internal
doc_type: calculation-methodology
owner: "Head of Branch Network"
version: "1.7"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay sets vault and teller cash limits, calculates ATM and recycler replenishment orders, balances tellers and vaults daily and decides when a variance must be investigated."
systems: [teller-one, vaultline]
policies: [physical-security]
refers_to: [branch-cash-limits-and-balancing-parameters]
related: [sop-teller-balancing, sop-atm-cash-replenishment, retail-branch-network-overview, retail-branch-network-procedure, branch-of-the-future-charter]
---

# Branch Cash Limits and Teller Balancing

## Purpose and scope

This methodology explains how Juniper Bay limits the cash held in each branch, how it calculates how much cash to order for ATMs and cash recyclers, and how it balances teller drawers and vaults each day. It applies to every branch in the Branch Network, including Branch of the Future formats, and to the Teller One and Vaultline systems. Branch Managers, tellers, the cash logistics team, Corporate Insurance and Retail Security rely on it. The procedures that carry it out are *Teller and Vault Daily Balancing* and *ATM Cash Forecasting and Replenishment*.

## Formula

```text
Step 1  Planned cash on premises     Planned = Vault limit + (Number of teller drawers × Drawer limit) + Recycler and ATM cash
Step 2  Insurance headroom test      Planned ≤ Utilization cap × Insured limit
Step 3  Vault excess                 Excess = max(Vault cash at close − Vault limit, 0);  Ship = min(roundup(Excess), Vault cash − Next-day need)
Step 4  ATM demand forecast          Demand_d = Base(weekday) × Event index_d
Step 5  Replenishment order          Order = roundup( sum of Demand_d over the days to cover × Safety factor + Minimum reserve − Cash on hand )
Step 6  Teller variance              Variance = Counted cash − Expected cash from Teller One
Step 7  Variance test                |Variance| ≤ Tolerance: log;  |Variance| ≥ Immediate threshold: investigate at once;  otherwise: investigate by next business day
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Vault limit | Maximum cash in the vault at close, by branch tier | CAD | parameter |
| Drawer limit | Maximum cash in a teller drawer, by branch tier | CAD | parameter |
| Insured limit | Cash on premises covered by the bank's insurance | CAD | parameter |
| Utilization cap | Highest share of the insured limit used in planning | percent | parameter |
| Base(weekday) | Average daily withdrawals for the weekday over recent weeks | CAD | Vaultline |
| Event index | Uplift for paydays, holidays and local events | ratio | cash logistics |
| Safety factor, Minimum reserve | Buffers on the forecast | ratio, CAD | parameter |
| Expected cash | Opening cash plus the day's net transactions | CAD | Teller One |

## Conventions

- **Timing.** Teller drawers are counted at the end of each shift and at any change of teller. Vaults are counted every business day. ATM and recycler cash is reconciled on every replenishment and at least weekly.
- **Dual control.** Every vault count and every transfer between vault and drawer is done by two people, and Teller One records both.
- **Rounding.** Orders and shipments are rounded up to whole bundle sets, the unit in which the armoured carrier handles cash. Variances are in cents and are not rounded.
- **Days to cover.** The days to cover run from the order date to the day after the next delivery, so a weekend order covers Friday through the following Monday delivery.
- **Event days.** Paydays, statutory holidays, local events and branch closures get an event index set by cash logistics from comparable past days.
- **Over and short.** A positive variance means more cash than the system expects. Both directions are investigated on the same rules.
- **Repeats.** Repeated variances by the same teller or on the same drawer are escalated, even when each is below the tolerance.
- **Currency and foreign cash.** Limits are in Canadian dollars. Foreign currency is held under its own limit in Vaultline.
- **Closed branches.** A branch without a vault delivery for a long weekend has its limit checked against the planned cash for the closure.

## Worked example

Illustrative values, not current parameters.

Replenishment. A branch ATM has 68,000 dollars on hand. The next delivery is on Monday, so the order covers Friday, Saturday and Sunday. Forecast withdrawals are Friday 62,000 with an event index of 1.12 for a payday, Saturday 48,000 and Sunday 31,000. The safety factor is 1.20, the minimum reserve is 12,000 and orders round up to 5,000.

1. Friday demand = 62,000 × 1.12 = 69,440. Total demand = 69,440 + 48,000 + 31,000 = 148,440.
2. With safety factor: 148,440 × 1.20 = 178,128. Add the reserve: 190,128.
3. Order before rounding = 190,128 − 68,000 = 122,128, rounded up to 125,000.

Vault. A branch with a vault limit of 300,000 dollars closes with 342,500. Excess = 42,500, rounded up to 45,000. The next-day need is 150,000, so the shipment is min(45,000; 342,500 − 150,000) = 45,000 and the vault is left with 297,500.

Insurance. A branch plans a vault limit of 400,000, 6 drawers at 20,000 and 100,000 in recyclers, so Planned = 620,000. With an insured limit of 800,000 and a utilization cap of 75% the test is 620,000 ≤ 600,000, which fails, so the vault limit must fall by at least 20,000.

Balancing. A teller's expected cash is 18,640.00 and the count is 18,652.50, a variance of +12.50. With a tolerance of 10 it is above tolerance and is investigated by the next business day. A variance of −6.00 is logged.

## Parameters

The calibrated parameters are named here and valued in the *Branch Cash Limits and Teller Balancing: Parameter Schedule*:

- vault and teller drawer limits by branch tier;
- the insured limit and the utilization cap;
- teller, vault and recycler variance tolerances and the immediate investigation threshold;
- the replenishment safety factor and minimum reserve.

## Controls and governance

The Head of Branch Network owns the method; Corporate Insurance confirms the insured limit and Retail Security reviews the limits annually under the *Physical Security Standard*. Vaultline and Teller One are reconciled each night, and a break is reported to the Branch Manager and cash logistics before the branch opens. Any variance above the immediate threshold is reported to Retail Security the same day. Regional Directors receive a monthly report of variance counts by branch and teller. Limit changes are approved by the Head of Branch Network, and a limit may not be exceeded without a recorded exception approved by a Regional Director.

## Regulatory basis

There is no statutory formula for cash limits. The bank's insurance conditions and the *Physical Security Standard* drive the limits. Cash handling is subject to the *Proceeds of Crime (Money Laundering) and Terrorist Financing Act* in its reporting of large cash transactions, and variances that suggest theft are reported under the bank's incident and conduct policies. The *Bank Act* requires accurate records of client deposits and withdrawals, which daily balancing supports.

## Related documents

*Teller and Vault Daily Balancing*, *ATM Cash Forecasting and Replenishment*, *Branch Network: Unit Overview*, *Branch Network: Safe Deposit Box Access and Lock Replacement Procedure*.
