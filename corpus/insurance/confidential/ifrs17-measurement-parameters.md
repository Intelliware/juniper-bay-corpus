---
title: "IFRS 17 Insurance Contract Measurement: Parameter Schedule"
id: ifrs17-measurement-parameters
division: insurance
classification: confidential:insurance
doc_type: parameter-schedule
owner: "Head of Actuarial and Appointed Actuary"
version: "3.1"
effective: 2026-02-16
review: 2026-08-17
summary: "Current risk adjustment confidence levels, illiquidity premiums, coverage unit definitions and onerous test threshold used in IFRS 17 measurement."
systems: [actuarial-engine, anchor]
policies: [accounting-policy-manual]
refers_to: [ifrs17-measurement]
related: [insurance-risk-committee-minutes-2026-01, ifrs-17-sustainment-and-automation-status-report, term-life-pricing-and-parameters]
supersedes: [ifrs17-measurement-parameters-v1]
---

# IFRS 17 Insurance Contract Measurement: Parameter Schedule

## Purpose and status

This schedule holds the current calibrated parameters for *IFRS 17 Insurance Contract Measurement*. It is confidential to Insurance because the confidence level and the illiquidity premiums affect reported profit and are disclosed only at the level the standard requires. Soundings carries a copy of each value and the Head of Actuarial confirms the match after each change. The Insurance Risk and Conduct Committee approves changes before the next quarter close.

## Parameters

| Parameter | Current value | Effective | Previous value | Approving body | Rationale |
|---|---|---|---|---|---|
| Risk adjustment confidence level, general model groups | 81st percentile | 2026-02-16 | 78th percentile | Insurance Risk and Conduct Committee | Reflects the longer-duration, lapse-sensitive risks and peer disclosure |
| Risk adjustment confidence level, liability for incurred claims (PAA) | 76th percentile | 2026-02-16 | 75th percentile | Insurance Risk and Conduct Committee | Reflects the uncertainty in travel medical claims development |
| Illiquidity premium, Mortgage Protection Insurance and Term Life Insurance | 38 basis points | 2026-02-16 | 35 basis points | Insurance Risk and Conduct Committee | Liabilities are illiquid and long-dated |
| Illiquidity premium, Loan and Line Protection | 21 basis points | 2026-02-16 | 25 basis points | Insurance Risk and Conduct Committee | Shorter duration and some surrender flexibility |
| PAA onerous test trigger | combined ratio above 98.25% | 2026-02-16 | 100% | Head of Actuarial and Appointed Actuary | Early warning before the group becomes onerous |
| Coverage units, Term Life Insurance | CAD 1,000 of face amount in force per month | 2026-02-16 | policies in force | Appointed Actuary | Reflects the amount of cover provided |
| Coverage units, Mortgage Protection Insurance | CAD 1,000 of insured balance per month | 2026-02-16 | insured balance at year end | Appointed Actuary | Reflects the declining balance |
| Coverage units, Health and Dental Insurance | members covered per month | 2026-02-16 | plan-months | Appointed Actuary | Reflects the volume of cover in each month |

The general model applies to Term Life Insurance, Mortgage Protection Insurance and Loan and Line Protection with multi-year cover. The PAA applies to Travel Medical Insurance, Health and Dental Insurance and Card Balance Protection.

## Review triggers

Reviewed every six months. An earlier review follows a movement of more than 30 basis points in the risk-free curve in a quarter, a claims ratio outside the pricing band for a PAA group for two quarters, a change in the group's capital targets, a recommendation from the external auditor, or a change in the standard or its application guidance.

## Worked example with current values

A five-year term life group receives CAD 80,000 of premiums at the start of each year. Expected claims are 30,000, 32,000, 35,000, 38,000 and 42,000 and expenses are 5,000 a year, all at the end of each year. The risk-free rate is 3.50% and the illiquidity premium is 38 basis points, so the discount rate is 3.88%.

- Present value of premiums = CAD 371,215. Present value of claims = 157,110 and expenses = 22,334.
- The standard deviation of the present value of outflows is CAD 22,000. At the 81st percentile the z-score is 0.8779, so RA = CAD 19,314.
- FCF = 157,110 + 22,334 + 19,314 − 371,215 = −172,456. CSM at initial recognition = CAD 172,456.
- Year 1: interest at 3.88% is CAD 6,691, giving 179,148 before release. Coverage units (CAD 1,000 of face amount in force per month, in thousands) are 400, 360, 320, 280 and 240, a total of 1,600, so year 1 provides 400 ÷ 1,600 = 25%. The release is CAD 44,787 and the closing CSM is CAD 134,361.
- For a PAA liability for incurred claims with a present value of CAD 18,000 and a standard deviation of CAD 3,200, the RA at the 76th percentile (z-score 0.7063) is CAD 2,260, giving a liability of CAD 20,260.
- A travel group with a premium of CAD 480, expected claims of CAD 460 and expenses of CAD 95 has a combined ratio of 115.6%, above 98.25%, so an onerous test is performed.

## Governance

Changes are proposed by the Appointed Actuary, reviewed by the Insurance Risk and Conduct Committee and approved as shown. The Chief Financial Officer and the Audit Committee are informed of any change to the confidence level. Staff must not share the confidence level or premium inputs outside those who need them for the close.
