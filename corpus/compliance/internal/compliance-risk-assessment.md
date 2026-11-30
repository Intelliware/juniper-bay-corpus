---
title: "Regulatory Compliance Risk Assessment Scoring"
id: compliance-risk-assessment
division: compliance
classification: internal
doc_type: calculation-methodology
owner: "Chief Compliance Officer"
version: "2.3"
effective: 2026-05-04
review: 2027-05-04
summary: "How Regulatory Compliance Management scores inherent regulatory risk by requirement, rates control design and operating effectiveness, derives residual risk, aggregates it to the business unit and sets testing frequency."
systems: [oprisk-grc]
policies: [regulatory-compliance-mgmt]
refers_to: [compliance-risk-assessment-parameters]
related: [regulatory-compliance-mgmt, sop-regulatory-change-management, compliance-regulatory-compliance-management-procedure, rcsa-risk-scoring, pcmltfa-compliance-mapping]
---

# Regulatory Compliance Risk Assessment Scoring

## Purpose and scope

This methodology explains how Regulatory Compliance Management assesses the risk that Juniper Bay fails to comply with a regulatory requirement, and how the result sets the compliance testing plan. It covers each requirement in the regulatory inventory under the *Regulatory Compliance Management Framework*, for each business unit that owns it. Bulwark holds the inventory, the scores and the test results. Business unit heads accept the residual risk, the Chief Compliance Officer reports the portfolio to the Risk Committee of the Board, and Internal Audit uses the scores in its planning.

## Formula

```text
Step 1  Inherent score:    Inherent = Impact × Likelihood                           (each 1 to 5; result 1 to 25)
Step 2  Control rating:    Control rating = the weaker of the design rating and the operating rating
                           (Effective, Largely effective, Partially effective, Ineffective)
Step 3  Residual score:    Residual = Inherent × Residual multiplier(control rating)
Step 4  Residual rating:   Low, Medium, High or Very high from the score bands
Step 5  Unit aggregation:  Unit score = Σ ( Residual_i × Inherent_i ) / Σ Inherent_i       (inherent-weighted mean over the unit's requirements)
                           Unit rating = band of the unit score, raised to at least High if any requirement is Very high
Step 6  Testing:           Test frequency = value from the matrix of residual rating and inherent level
```

Impact reflects the consequence of non-compliance: regulatory action or penalties, client harm, remediation cost, and reputation. Likelihood reflects the chance of a breach in the next twelve months given history, complexity, volume and change.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Impact, Likelihood | Assessed scores on the 5-point scales | 1 to 5 | Business unit and Compliance, in Bulwark |
| Design rating | Whether the control, as designed, would prevent or detect a breach | Rating | Compliance testing |
| Operating rating | Whether the control worked in the test period | Rating | Compliance testing |
| Residual multiplier | Reduction applied for the control rating | Decimal | Methodology schedule |
| Frequency | Months between tests | Months | Methodology schedule |

## Conventions

- Each requirement is scored for each business unit that owns it. A requirement owned by several units has several scores and is also viewed at the group level.
- Impact and likelihood are whole numbers. Residual scores and unit scores are rounded to one decimal, and the band is set from the rounded score.
- A control that has not been tested in the last cycle is rated no better than Partially effective.
- New or amended requirements are scored within the time set in the *Regulatory Change Assessment* procedure and are tested at least once in the first year.
- When a regulator, an internal review or an incident finds a breach, the likelihood is re-scored immediately and the requirement is retested after remediation.
- Compliance challenges the unit's scores; where they disagree, both views are recorded and the Chief Compliance Officer decides.
- Bulwark records the evidence for each score so that an examiner can follow it.

## Worked example

Illustrative values, not current parameters.

A business unit owns five requirements. Inherent scores are 20, 15, 12, 16 and 12. Illustrative residual multipliers are 0.8, 0.3, 0.3, 0.5 and 0.5, which give residual scores of 16.0, 4.5, 3.6, 8.0 and 6.0.

1. The first requirement has impact 5, likelihood 4 and a Partially effective control (0.8): Residual = 20 × 0.8 = 16.0. With illustrative bands Low below 4, Medium 4 to below 9, High 9 to below 15 and Very high 15 or more, it is Very high.
2. Unit score = (20 × 16.0 + 15 × 4.5 + 12 × 3.6 + 16 × 8.0 + 12 × 6.0) / 75 = 630.7 / 75 = 8.4, which is Medium on the weighted score.
3. Because one requirement is Very high, the unit rating is raised to High.
4. With an illustrative matrix, a Very high requirement is tested every quarter.

## Parameters

The calibrated parameters are the residual multipliers, the score bands, the testing frequency matrix and the rule that lifts a unit rating. Current values are in the *Regulatory Compliance Risk Assessment Scoring: Parameter Schedule*.

## Controls and governance

The Chief Compliance Officer owns the method. The Regulatory Compliance Management team applies it, and independent testing and Internal Audit give assurance. Bulwark enforces the required fields and prevents a score from being finalized without evidence. Changes to bands, multipliers or the matrix are approved by the Chief Compliance Officer and reported to the Risk Committee of the Board. The portfolio of residual ratings and overdue tests is reported quarterly. The two-year effectiveness review of the compliance programme examines the method.

## Regulatory basis

OSFI's regulatory compliance management guideline (E-13) expects an assessment of regulatory compliance risk, control assessment, testing and reporting to senior management and the board. FINTRAC guidance on the risk assessment also applies to the anti-money laundering requirements in the inventory. This document is not regulatory guidance.

## Related documents

*Regulatory Compliance Management Framework*, *Regulatory Change Assessment*, *Risk and Control Self-Assessment Scoring*, *Meeting Proceeds of Crime (Money Laundering) and Terrorist Financing Act: Compliance Mapping*.
