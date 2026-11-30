---
title: "Vacation and Leave Accrual"
id: vacation-and-leave-accrual
division: hr
classification: internal
doc_type: calculation-methodology
owner: "Head of HR Operations"
version: "3.0"
effective: 2026-07-01
review: 2027-07-01
summary: "How Juniper Bay calculates vacation entitlement by service, accrual per pay period, vacation pay against the Canada Labour Code minimum, carry-over and payout on termination."
systems: [crewlist, payroll]
refers_to: [vacation-and-leave-accrual-parameters]
related: [hr-hr-operations-procedure, hr-hr-operations-overview, sop-payroll-run, hybrid-work, payroll-system-overview]
---

# Vacation and Leave Accrual

## Purpose and scope

This methodology explains how HR Operations works out how much vacation each employee earns, how it accrues through the year, what is carried over and what is paid when employment ends. It applies to employees of Juniper Bay's federally regulated businesses in Canada. Crewlist holds the entitlement and balances; Payline pays vacation pay and termination payouts. Employees and managers see their balance in Crewlist.

## Formula

Step 1. Entitlement is the greater of the enhanced schedule and the statutory minimum for the employee's completed years of service on the first day of the vacation year:

```text
Entitlement (days) = max(Enhanced days(service), Statutory days(service))
```

Step 2. Accrual per pay period for salaried employees paid every two weeks:

```text
Accrual per period (days)  = Entitlement ÷ 26
Accrual per period (hours) = Accrual per period (days) × Standard daily hours
```

Step 3. Vacation pay floor under the Canada Labour Code:

```text
Statutory vacation pay = Statutory percentage(service) × Wages earned in the year of employment
```

Step 4. Daily rate and payout:

```text
Daily rate = Annual base salary ÷ 260
Payout     = (Unused balance carried in + Accrued this year − Taken this year) × Daily rate
```

The payout is compared with the statutory floor and the higher of the two is paid.

Step 5. Carry-over at year end:

```text
Carried over = min(Unused balance, Carry-over cap)
Paid out     = (Unused balance − Carried over) × Daily rate
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Completed years of service | Full years since the latest hire or recognized service date | years | Crewlist |
| Statutory days and percentage | Minimum entitlement and vacation pay under Part III of the Canada Labour Code | days, percent | Public: 2 weeks and 4 percent from one year, 3 weeks and 6 percent from five years, 4 weeks and 8 percent from ten years |
| Enhanced days | Juniper Bay's entitlement by service | days | Parameter schedule |
| Standard daily hours | Hours in a standard working day | hours | Crewlist work schedule, 7.5 for a full-time employee |
| Wages | Base pay and other wages earned in the year of employment | CAD | Payline |
| Carry-over cap | Largest balance that moves into the next vacation year | days | Parameter schedule |

## Conventions

- The vacation year is the calendar year; the statutory year of employment runs from the anniversary date and is tested separately for the floor.
- There are 26 pay periods in a year. In a 27-pay-period year the 27th period accrues nothing; the entitlement is not exceeded.
- Part-time employees accrue in proportion to their scheduled hours; the daily rate uses their annual base divided by 260 and scaled by their full-time equivalent.
- Accruals are shown to four decimals of a day and balances to two. Pay is rounded to the nearest cent.
- New hires accrue from their first day. Service increases take effect on the first day of the vacation year in which the anniversary falls.
- Unpaid leaves over 30 days suspend accrual. Statutory vacation pay continues to count wages earned only.
- Statutory vacation must be taken within ten months after the end of the year of employment unless deferral is agreed in writing; days above the carry-over cap are paid out in the first pay of December.
- Personal leave of five days (three paid) and the ten days of paid medical leave under the Code are tracked as separate balances and do not accrue.

## Worked example

Illustrative values, not current parameters. An employee has ten completed years of service and a base salary of CAD 96,000. The illustrative enhanced schedule gives 22 days at ten years.

1. Entitlement = max(22, 20) = 22 days, because four statutory weeks is 20 days.
2. Accrual per period = 22 ÷ 26 = 0.8462 days, which is 6.35 hours at 7.5 hours a day.
3. Daily rate = 96,000 ÷ 260 = CAD 369.23. The statutory floor at 8 percent of wages is 96,000 × 0.08 = CAD 7,680; the entitlement is worth 22 × 369.23 = CAD 8,123.08, so the enhanced value governs.
4. The employee leaves after 13 pay periods, having carried in 4 days and taken 5 days this year. Accrued this year = 13 × 22 ÷ 26 = 11.00 days. Unused balance = 4 + 11 − 5 = 10.00 days.
5. Payout = 10 × 369.23 = CAD 3,692.31. The current-year part is 6 days (CAD 2,215.38), above the statutory floor for that year of 8 percent × 48,000 − 5 × 369.23 = CAD 1,993.85.

## Parameters

The calibrated parameters are the enhanced entitlement by completed years of service and the carry-over cap. Current values are in the *Vacation and Leave Accrual: Parameter Schedule*. Statutory minimums are public and are not parameters.

## Controls and governance

- The Head of HR Operations owns the method; changes to the enhanced schedule are approved by the Chief Human Resources Officer.
- Payline and Crewlist balances are reconciled each pay period by HR Operations; differences above one hour are corrected before the next run.
- Each month, a report lists balances above the carry-over cap and employees with no vacation taken, which managers act on.
- Terminations are calculated by one analyst and checked by another before payment, following the payroll run controls.

## Regulatory basis

Part III of the Canada Labour Code sets minimum annual vacation and vacation pay and requires unpaid vacation pay to be settled on termination. The method follows these minimums and adds an enhanced schedule above them.

## Related documents

*Employee Life Event Processing Procedure*; *Hybrid Work Policy*; *Payroll Run* procedure; *Payline System Overview*.
