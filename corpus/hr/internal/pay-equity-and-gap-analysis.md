---
title: "Pay Equity and Pay Gap Analysis"
id: pay-equity-and-gap-analysis
division: hr
classification: internal
doc_type: calculation-methodology
owner: "Head of Inclusion and Accessibility"
version: "1.6"
effective: 2026-03-01
review: 2027-03-01
summary: "How Juniper Bay scores job classes, identifies predominantly female and male classes, compares compensation under the federal Pay Equity Act and runs a regression-based pay gap analysis for representation reporting."
systems: [crewlist]
policies: [compensation-policy, accessibility-policy]
refers_to: [pay-equity-and-gap-analysis-parameters]
related: [compensation-policy, accessibility-policy, sop-pay-equity-maintenance, hr-inclusion-and-accessibility-procedure, hr-inclusion-and-accessibility-overview]
---

# Pay Equity and Pay Gap Analysis

## Purpose and scope

This methodology explains two related calculations. The first is the pay equity comparison required by the federal Pay Equity Act, which tests whether jobs mainly held by women are paid fairly against jobs mainly held by men that have equal value. The second is the pay gap analysis used for employment equity and representation reporting, which looks at employees rather than job classes. Inclusion and Accessibility owns both with Total Rewards (Compensation and Benefits), using job and pay data from Crewlist. The pay equity committee and the Chief Human Resources Officer rely on the results.

## Formula

Step 1. Job class value, scored on the four factors of the Act: skill, effort, responsibility and working conditions.

```text
Job value points = Σ over factors (Factor weight × Factor rating)
```

Step 2. Gender predominance of a job class:

```text
Female share = Female incumbents ÷ All incumbents
Predominantly female if share ≥ 60 percent, or by historical incumbency or stereotype
Predominantly male   if male share ≥ 60 percent, by the same tests
```

Step 3. Equal line comparison. Fit a straight line to the male job classes:

```text
Male line: Compensation = a + b × Job value points
b = Σ (x − mean x)(y − mean y) ÷ Σ (x − mean x)²
a = mean y − b × mean x
Amount owed to a female class = max(0, a + b × points − Compensation of the class)
```

Step 4. Pay gap analysis for individuals:

```text
ln(Pay) = c0 + c1 × Gender + c2 × Job level + c3 × Tenure + c4 × Location + other legitimate factors
Adjusted gap = 1 − exp(c1)
Unadjusted gap = 1 − Median pay (women) ÷ Median pay (men)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Factor rating | Rating of the job class on one factor, after consistent evaluation | points on a 0 to 1,000 scale | Job evaluation file in Crewlist |
| Factor weight | Share of the total job value given to each factor | percent | Parameter schedule |
| Compensation | Annual base pay plus the other forms of compensation included by the Act, averaged over the class | CAD | Crewlist |
| a, b | Intercept and slope of the male line | CAD, CAD per point | Calculated |
| c1 | Coefficient on gender, women compared with men | log points | Regression |

## Conventions

- Compensation includes salary, incentive pay, benefits valued by the plan's rules and other amounts the Act includes. It is expressed per year, in Canadian dollars, for full-time equivalents.
- Job classes with fewer than three incumbents are grouped with the nearest job class that has the same value points range, as agreed by the pay equity committee.
- Differences below the rounding tolerance in the parameter schedule are treated as nil; others are paid in full, back to the date set by the Act, and phased in as it allows.
- The regression uses employees on payroll at 31 October. Employees on leave are included at their normal pay. Results are reported as adjusted gaps with a confidence interval, and cells with too few employees are suppressed to protect privacy.
- Pay equity is a legal comparison of job classes. The regression gap analysis is an analytical aid and does not replace the Act's method.
- A new job class is evaluated within 60 days of its creation and added to the comparison at the next maintenance review.

## Worked example

Illustrative values, not current parameters. Four male job classes score 400, 480, 560 and 640 points and are paid CAD 63,400, 68,900, 75,600 and 81,500.

1. Mean points = 520 and mean pay = CAD 72,350. The slope is b = CAD 76.25 per point and the intercept is a = CAD 32,700.
2. A female job class scoring 520 points is paid CAD 66,000. The male line gives 32,700 + 76.25 × 520 = CAD 72,350.
3. The amount owed is 72,350 − 66,000 = CAD 6,350 a year for each full-time equivalent in the class.
4. For gap analysis, an illustrative regression yields c1 = −0.024. The adjusted gap is 1 − exp(−0.024) = 2.37 percent. With median pay of CAD 82,000 for women and CAD 90,000 for men, the unadjusted gap is 1 − 82,000 ÷ 90,000 = 8.89 percent.

## Parameters

The calibrated parameters are the weight of each of the four factors, the rounding tolerance for the comparison, the adjusted gap that prompts a review and the aggregate amount that goes to the Human Resources Committee of the Board. Current values are in the *Pay Equity and Pay Gap Analysis: Parameter Schedule*. The 60 percent test for gender predominance is set by the Act and is not a parameter.

## Controls and governance

- The pay equity committee approves the job evaluation tool, the weights and the plan. A maintenance review and an updated plan are required every five years, and an annual statement goes to the Pay Equity Commissioner by June 30.
- Ratings are applied by trained evaluators and moderated by a second panel; every class has a written rationale.
- The regression model is validated each year by Model Risk Management and the data is reconciled to Crewlist.
- Internal Audit reviews the process before each five-year plan.

## Regulatory basis

The federal Pay Equity Act applies to federally regulated employers with ten or more employees. It requires the identification of job classes, valuation of the work, comparison of compensation and adjustment of any shortfall. The Employment Equity Act requires pay gap reporting for federally regulated private-sector employers.

## Related documents

*Compensation Policy*; *Accessibility Policy*; *Pay Equity Maintenance* procedure; *Workplace Accommodation Request Procedure*.
