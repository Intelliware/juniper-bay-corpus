---
title: "Pension Benefit Calculation"
id: pension-benefit-calculation
division: hr
classification: internal
doc_type: calculation-methodology
owner: "Head of Total Rewards (Compensation and Benefits)"
version: "2.4"
effective: 2026-05-01
review: 2027-05-01
summary: "How Juniper Bay calculates the defined benefit pension integrated with the CPP, the early retirement reduction, the pension adjustment and the employer match in the defined contribution plan."
systems: [crewlist]
policies: [compensation-policy]
refers_to: [pension-benefit-calculation-parameters]
related: [compensation-policy, hr-total-rewards-compensation-and-benefits-overview, hr-total-rewards-compensation-and-benefits-procedure, hr-hr-operations-procedure, crewlist-system-overview]
---

# Pension Benefit Calculation

## Purpose and scope

This methodology explains how the pension benefit of a Juniper Bay employee is worked out. It covers the legacy defined benefit plan, which is closed to new members and integrated with the Canada Pension Plan, and the defined contribution plan that applies to employees who joined later. The plan administrator and Total Rewards (Compensation and Benefits) use it to produce retirement estimates, termination statements and the annual pension adjustment reported to the Canada Revenue Agency. Crewlist holds service and earnings history.

## Formula

Step 1. Best average earnings, the final average earnings (FAE), over the averaging period:

```text
FAE = Average pensionable earnings over the best consecutive averaging period
Average YMPE = Average of the Year's Maximum Pensionable Earnings over the same years
```

Step 2. Annual defined benefit pension at the normal retirement age:

```text
Annual pension = [ Accrual rate below × min(FAE, Average YMPE)
                 + Accrual rate above × max(0, FAE − Average YMPE) ] × Credited service
```

The result is limited to the maximum pension permitted by the Income Tax Act for each year of service, which is the defined benefit limit published each year (one-ninth of the money purchase limit).

Step 3. Early retirement:

```text
Reduced pension = Annual pension × (1 − Reduction per year × Years before unreduced age)
```

Step 4. Pension adjustment (PA) for a defined benefit year:

```text
PA = 9 × Benefit accrued in the year − 600
```

Step 5. Defined contribution plan, employer contribution:

```text
Employer contribution = Match rate × min(Employee contribution, Match ceiling × Pensionable earnings)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Pensionable earnings | Base salary and other earnings counted by the plan | CAD | Crewlist |
| Credited service | Years and complete months of plan membership, including approved buy-backs | years | Crewlist |
| Accrual rate below and above | Percentage of earnings credited for each year of service, below and above the average YMPE | percent | Parameter schedule |
| Averaging period | Number of consecutive years used for the best average | years | Parameter schedule |
| Reduction per year and unreduced age | Early retirement factor and the age from which no reduction applies | percent, age | Parameter schedule |
| Match rate and match ceiling | Employer match in the defined contribution plan | percent | Parameter schedule |
| YMPE | Year's Maximum Pensionable Earnings under the CPP, published annually | CAD | Public |

## Conventions

- Credited service is counted in months and expressed in years to two decimals.
- Early retirement is calculated in whole months before the unreduced age; the reduction is applied pro rata by month.
- FAE and average YMPE use the same calendar years. Earnings in a year of absence are replaced by the earnings the employee would have had.
- Benefits are paid monthly for life, in Canadian dollars. Monthly pension is the annual pension divided by twelve, rounded to the cent.
- For 2026, the maximum defined benefit pension is CAD 3,932.22 for each year of service, one-ninth of the CAD 35,390 money purchase limit. Where the formula exceeds it, the limit applies.
- Indexing after retirement is set by the plan text and is not part of this calculation.
- A member who leaves before retirement receives a commuted value or deferred pension; the commuted value is calculated by the plan actuary using standards set by the Canadian Institute of Actuaries.

## Worked example

Illustrative values, not current parameters. A member has 28 years of credited service, a FAE of CAD 120,000 and an average YMPE of CAD 70,000. The illustrative accrual rates are 1.30 percent below and 2.00 percent above the average YMPE.

1. Annual pension per year of service = 0.013 × 70,000 + 0.020 × 50,000 = 910 + 1,000 = CAD 1,910.
2. Annual pension = 1,910 × 28 = CAD 53,480. This is below the limit of CAD 3,932.22 × 28.
3. The member retires two years before the unreduced age with an illustrative reduction of 6 percent per year: 53,480 × (1 − 0.12) = CAD 47,062.40, or CAD 3,921.87 a month.
4. For the pension adjustment, using the benefit accrued for one year of service (CAD 1,910): PA = 9 × 1,910 − 600 = CAD 16,590.
5. In the defined contribution plan, an employee earning CAD 90,000 contributes 5 percent (CAD 4,500). With an illustrative match of 100 percent up to 4 percent of earnings, the employer contributes CAD 3,600.

## Parameters

The calibrated parameters are the accrual rates, the averaging period, the early retirement reduction and unreduced age, and the match rate and ceiling. Current values are in the *Pension Benefit Calculation: Parameter Schedule*.

## Controls and governance

- The Head of Total Rewards owns the method; plan amendments are approved by the Human Resources Committee of the Board and filed with OSFI.
- The plan actuary certifies benefit formulas in each funding valuation. Estimates are produced by one analyst and checked by another.
- Pension adjustments are reconciled to Crewlist records before the annual filing.
- Internal Audit reviews plan administration at least every three years.

## Regulatory basis

The Pension Benefits Standards Act, 1985 governs federally registered plans, and OSFI supervises them. The Income Tax Act and its regulations set the maximum pension and the pension adjustment rules. Funding valuations are filed at the frequency required by the Act, and plan accounting follows IAS 19.

## Related documents

*Compensation Policy*; *Annual Merit and Incentive Cycle Procedure*; *Employee Life Event Processing Procedure*; *Crewlist System Overview*.
