---
title: "RRIF Minimum Withdrawals and Withholding Tax"
id: rrif-minimum-and-withholding
division: wealth
classification: internal
doc_type: calculation-methodology
owner: "Head of Wealth Operations"
version: "1.7"
effective: 2026-01-12
review: 2027-01-12
summary: "How Wealth Operations calculates the annual minimum Registered Retirement Income Fund withdrawal and the withholding tax on amounts above the minimum, using public rates and factors."
systems: [ballast, tax-engine]
refers_to: [sop-rrif-conversion, registered-plan-contribution-room]
related: [wealth-wealth-operations-procedure, sop-registered-contributions-and-overcontributions, wealth-wealth-operations-overview, financial-planning-operating-guide]
---

# RRIF Minimum Withdrawals and Withholding Tax

## Purpose and scope

This methodology shows how Wealth Operations works out the minimum amount a client must take from a Registered Retirement Income Fund (RRIF) each year and the tax the bank withholds when a client takes more. It applies to every RRIF in Ballast. All factors and rates are public values set by the Income Tax Regulations and the Income Tax Act; Juniper Bay holds no confidential parameters for this method, so there is no schedule. Tax Desk calculates and reports withholding.

## Formula

**Step 1. Minimum withdrawal.**

```text
Minimum = Fair market value of the plan on January 1 × Factor for the annuitant's age
```

Before age 71 at January 1, the factor is `1 ÷ (90 − age)`. From age 71, the prescribed factor applies:

| Age at January 1 | Factor | Age | Factor | Age | Factor |
|---|---|---|---|---|---|
| 71 | 5.28% | 79 | 6.58% | 87 | 9.55% |
| 72 | 5.40% | 80 | 6.82% | 88 | 10.21% |
| 73 | 5.53% | 81 | 7.08% | 89 | 10.99% |
| 74 | 5.67% | 82 | 7.38% | 90 | 11.92% |
| 75 | 5.82% | 83 | 7.71% | 91 | 13.06% |
| 76 | 5.98% | 84 | 8.08% | 92 | 14.49% |
| 77 | 6.17% | 85 | 8.51% | 93 | 16.34% |
| 78 | 6.36% | 86 | 8.99% | 94 | 18.79% |
| | | | | 95 and over | 20.00% |

**Step 2. Younger spouse election.** The annuitant may use the younger spouse's age instead. The election is made before the first payment and cannot be changed later.

**Step 3. Withholding on the excess.**

```text
Excess = Total paid in the year to date − Minimum
Withholding = Lump sum above the minimum × Rate for the band
```

| Amount of the lump sum | Rate outside Quebec | Rate in Quebec |
|---|---|---|
| Up to CAD 5,000 | 10% | 5% federal plus 14% Quebec |
| CAD 5,000.01 to CAD 15,000 | 20% | 10% federal plus 14% Quebec |
| Over CAD 15,000 | 30% | 15% federal plus 14% Quebec |

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Fair market value | Plan value on January 1 | CAD | Ballast |
| Age | Annuitant's age on January 1 (or the younger spouse's age if elected) | years | Ballast, client record |
| Total paid | Withdrawals during the year | CAD | Ballast |
| Rate | Withholding rate for the band and province | % | Tax Desk |

## Conventions

- No minimum applies in the year the RRIF is opened. The first minimum is for the following year.
- The minimum can be paid at any time in the year, in one payment or many. Minimum payments have no withholding; only the amount above the minimum is a lump sum.
- Withdrawals made close together are combined when choosing the rate.
- Non-residents pay a flat 25% under Part XIII, which a tax treaty may reduce.
- Withholding is rounded to the cent. Slips are issued as T4RIF (and RL-2 in Quebec).
- If the client's plan holds illiquid assets, the minimum may be paid in kind; the value is the fair market value on the date of transfer.

## Worked examples

1. **Age 72, no election.** Plan value on January 1 is CAD 418,000. Factor 5.40%. Minimum = 418,000 × 0.054 = CAD 22,572.
2. **Under 71 with a younger spouse.** The annuitant is 68, the spouse is 66 and the same plan value applies. Using the spouse's age, the factor is 1 ÷ (90 − 66) = 4.1667% and the minimum is CAD 17,417 (17,416.67). Without the election it would be 1 ÷ 22 = 4.5455%, or CAD 19,000.
3. **Excess withdrawal outside Quebec.** The age 72 client above takes CAD 60,000 in total. The excess is 60,000 − 22,572 = 37,428, in a single lump sum over CAD 15,000, so withholding at 30% is CAD 11,228.40.
4. **Quebec.** A Quebec resident withdraws CAD 12,000 above the minimum. Federal 10% is 1,200 and Quebec 14% is 1,680, a total of CAD 2,880 (24%).
5. **Small lump sum.** An Ontario client withdraws CAD 4,000 above the minimum: 10% is CAD 400.

## Parameters

There are no Juniper Bay parameters. Wealth Operations updates the factor table and rate bands if the Income Tax Regulations or the Income Tax Act change, and Tax Desk applies the new rates on the effective date.

## Controls and governance

The Head of Wealth Operations owns the method. Ballast produces the January 1 minimum run; a second team member reviews exceptions such as spousal elections and in-kind payments. Withholding is reconciled to remittances each month by Finance. Conversions and set-up follow *RRIF Conversion* (SOP); the client may take the minimum as scheduled payments set up in Ballast.

## Regulatory basis

The Income Tax Act (section 146.3) and Income Tax Regulations (section 7308 for the factors, and section 103 for lump-sum withholding), the Quebec Taxation Act, and CRA guidance on RRIF minimum amounts and withholding apply.

## Related documents

*Registered Plan Contribution Room and Grants*, *RRIF Conversion* (SOP), *Wealth Operations: Account Transfer-In Processing Procedure*, *Registered Contributions and Over-Contributions* (SOP).
