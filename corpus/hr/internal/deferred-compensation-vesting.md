---
title: "Deferred Compensation, Vesting and Clawback"
id: deferred-compensation-vesting
division: hr
classification: internal
doc_type: calculation-methodology
owner: "Head of Total Rewards (Compensation and Benefits)"
version: "1.8"
effective: 2026-09-01
review: 2027-09-01
summary: "How Juniper Bay splits variable pay into paid and deferred parts, converts deferred amounts into share units, vests them with a performance adjustment and recovers them through malus or clawback."
systems: [crewlist, payroll]
policies: [compensation-policy]
refers_to: [deferred-compensation-vesting-parameters]
related: [compensation-policy, compensation-policy-limits-schedule, incentive-pool-funding, hr-committee-terms-of-reference, hr-total-rewards-compensation-and-benefits-procedure]
---

# Deferred Compensation, Vesting and Clawback

## Purpose and scope

This methodology explains how part of an employee's variable award is deferred, how the deferred part is granted as share units and cash, how the units vest, and how malus and clawback reduce or recover awards. It applies to Material Risk Takers and to other employees whose award exceeds the deferral threshold in the *Compensation Policy*. Total Rewards (Compensation and Benefits) runs the grant and vesting calculations in Crewlist; Payline pays the cash and settles vested units through payroll.

## Formula

Step 1. Deferral:

```text
Deferred amount = Deferral percentage × Deferrable base
Paid now        = Award − Deferred amount
```

For Material Risk Takers the deferrable base is the whole award. For other employees it is the part of the award above the deferral threshold.

Step 2. Split of the deferred amount:

```text
Share-unit amount = Share-unit proportion × Deferred amount
Deferred cash     = Deferred amount − Share-unit amount
Units granted     = Share-unit amount ÷ Grant price
```

The grant price is the average closing price of the bank's common shares over the averaging window ending on the last trading day before the grant date.

Step 3. Vesting on each vesting date:

```text
Units vesting   = Units granted ÷ number of tranches
Units delivered = Units vesting × Performance factor
Value delivered = Units delivered × Settlement price
Cash vesting    = Deferred cash ÷ number of tranches
```

The performance factor is bounded by a minimum and maximum and reflects the bank's relative shareholder return and the individual's conduct and risk record over the vesting period.

Step 4. Malus and clawback:

```text
Malus reduction = Reduction percentage × Unvested balance (units and cash)
Clawback amount = Vested and paid amount recoverable within the look-back window
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Award | Variable award approved for the employee | CAD | Crewlist |
| Deferral percentage | Share of the deferrable base that is deferred, by role and award size | percent | Parameter schedule |
| Share-unit proportion | Share of the deferred amount delivered as units | percent | Parameter schedule |
| Grant price | Average closing share price over the averaging window | CAD | Treasury price file |
| Performance factor | Multiplier applied to units at vesting | ratio | Human Resources Committee of the Board |
| Settlement price | Average closing price over the averaging window before the vesting date | CAD | Treasury price file |
| Number of tranches | Equal annual vesting instalments over the deferral period | count | Compensation Policy |

## Conventions

- Deferral follows the principles of the Financial Stability Board: deferral of at least three years, vesting no faster than pro rata and a substantial part of the deferred amount in shares or share-linked units.
- Units are calculated to two decimals and are not rounded to whole units. Cash is rounded to the nearest cent.
- Tranches vest on the anniversary of the grant date. If it is not a business day, vesting takes place on the next one.
- Unvested units carry notional dividend equivalents, which vest with the units and are paid in cash.
- Amounts are calculated in Canadian dollars. Awards of employees who leave in good standing continue to vest on the original schedule; resignation with a pending investigation suspends vesting until it is closed.
- Malus can reduce an unvested balance to zero. Clawback applies to vested and paid amounts and is carried out after legal advice and consultation with Employee Relations.

## Worked example

Illustrative values, not current parameters. An employee has a CAD 330,000 award, a deferral percentage of 50 percent on the whole award, a share-unit proportion of 60 percent, three annual tranches and a grant price of CAD 82.50.

1. Deferred amount = 330,000 × 0.50 = CAD 165,000; paid now = CAD 165,000.
2. Share-unit amount = 165,000 × 0.60 = CAD 99,000; deferred cash = CAD 66,000.
3. Units granted = 99,000 ÷ 82.50 = 1,200.00; each tranche vests 400.00 units and CAD 22,000 in cash.
4. At the first vesting the performance factor is 1.10 and the settlement price is CAD 88.00. Units delivered = 400.00 × 1.10 = 440.00; value = 440.00 × 88.00 = CAD 38,720.00, plus CAD 22,000 in cash.
5. Before the second tranche, a malus decision reduces unvested balances by 50 percent. The remaining 800.00 units become 400.00 and the remaining deferred cash of CAD 44,000 becomes CAD 22,000.

## Parameters

The calibrated parameters are the deferral percentages by role, the award size above which employees outside the material risk group are subject to deferral, the share-unit proportion, the performance factor range, the averaging window for prices and the malus and clawback window. Current values are in the *Deferred Compensation, Vesting and Clawback: Parameter Schedule*.

## Controls and governance

- The Human Resources Committee of the Board approves the parameters and receives a report of every malus or clawback decision at its next meeting.
- The list of Material Risk Takers is set each year by Total Rewards with Risk and Compliance input, and Internal Audit reviews it.
- Grants and vesting runs are calculated by one analyst and checked by another; the vesting file is reconciled to Payline before release.
- Malus and clawback decisions need documented evidence from Employee Relations, Legal or Risk, and the Chief Human Resources Officer's approval.

## Regulatory basis

The Financial Stability Board's Principles for Sound Compensation Practices and their Implementation Standards frame the deferral, share-based delivery, malus and clawback arrangements. OSFI expects Canadian banks designated as systemically important to follow them under its Corporate Governance Guideline.

## Related documents

*Compensation Policy*; *Compensation Policy: Limits and Delegated Authorities Schedule*; *Incentive Pool Funding*.
