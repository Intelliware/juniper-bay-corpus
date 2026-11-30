---
title: "Risk and Control Self-Assessment Scoring"
id: rcsa-risk-scoring
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Operational Risk"
version: "3.0"
effective: 2026-03-02
review: 2027-03-02
summary: "How the annual risk and control self-assessment scores inherent and residual operational risk on 5-point scales, rates controls, builds the heat map and sets key risk indicator status."
systems: [oprisk-grc]
policies: [operational-risk-framework]
refers_to: [rcsa-risk-scoring-parameters]
related: [sop-rcsa-cycle, operational-risk-framework-limits-schedule, operational-risk-capital, risk-operational-risk-procedure, orc-terms-of-reference]
---

# Risk and Control Self-Assessment Scoring

## Purpose and scope

This methodology explains how business units and Operational Risk score the risks and controls in the annual risk and control self-assessment (RCSA), and how indicator thresholds set a green, amber or red status. It applies to every business unit and enabling function in Bulwark. The Operational Risk Committee uses the scores to prioritize actions, the Head of Operational Risk uses them to choose the scenario list, and business unit heads use them to accept or treat risk. The process steps are in *Annual Risk and Control Self-Assessment*.

## Formula

```text
Inherent score  = Likelihood × Impact                          (each 1 to 5; result 1 to 25)
Control rating  = the weaker of the design rating and the operating rating
                  (Effective, Partially effective, Ineffective)
Residual score  = Inherent score × Control factor              (factor from the control rating)
Residual rating = band of the residual score:  Low, Medium, High, Critical
Unit profile    = Σ ( residual_i × inherent_i ) / Σ inherent_i  (inherent-weighted average over the unit's risks)
KRI status      = Green if value < amber threshold;  Amber if amber threshold ≤ value < red threshold;  Red if value ≥ red threshold
```

For indicators where lower is worse (for example the coverage of a control) the comparisons are reversed. An indicator that stays amber for a set number of consecutive months is treated as red.

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| Likelihood | Chance the event occurs within a year, on the 5-point scale | Score 1 to 5 | Business unit, in Bulwark |
| Impact | The worst of the financial, regulatory, customer, reputational and resilience dimensions, on the 5-point scale | Score 1 to 5 | Business unit, in Bulwark |
| Control factor | Multiplier that reduces inherent score for the control rating | Decimal | Methodology schedule |
| Threshold | Amber and red limits for a key risk indicator | Indicator units | Operational Risk |

## Conventions

- Inherent risk assumes no controls; residual risk assumes the controls as tested. Controls that have not been tested in the last cycle are rated no better than Partially effective.
- Impact is the worst single dimension, never an average. Financial impact is the net loss at the scale boundaries in the schedule; the other dimensions use written descriptors.
- Scores are whole numbers for likelihood and impact. Residual scores are carried to one decimal.
- Risks that can drive an event above the thresholds in the *Operational Risk Management Framework: Limits and Delegated Authorities Schedule* are always scored with an impact of 3 or higher.
- The first-line unit proposes scores, the second line challenges them, and a disagreement is recorded with both views.
- KRIs are measured monthly, month end, and a missing value is treated as red until supplied.

## Worked example

Illustrative values, not current parameters.

A unit assesses the risk of a delayed payment batch. Likelihood is 4 and impact is 3, so inherent score = 12. Design is rated Effective and operating effectiveness is rated Partially effective after testing found two missed reconciliations, so the control rating is Partially effective. With an illustrative factor of 0.7 the residual score is 12 × 0.7 = 8.4. With illustrative bands Low below 5, Medium from 5 to below 10, High from 10 to below 17 and Critical 17 or more, the residual rating is Medium.

The unit holds three risks: residuals 8.4, 12.0 and 5.2 with inherent scores 12, 16 and 10. Unit profile = (8.4 × 12 + 12.0 × 16 + 5.2 × 10) / (12 + 16 + 10) = 344.8 / 38 = 9.07.

A phishing click-rate indicator has illustrative thresholds of 3.0% amber and 5.0% red. A month-end value of 3.8% is Amber; a value of 5.0% is Red.

## Parameters

The calibrated parameters are the impact scale dollar bands, the likelihood probability bands, the control factors, the residual rating bands, the persistence rule for amber indicators and the thresholds for indicators on the top risks. Current values are in the *Risk and Control Self-Assessment Scoring: Parameter Schedule*. Indicators for key controls, overdue issues, overdue assessments and staff turnover are held in the *Operational Risk Management Framework: Limits and Delegated Authorities Schedule*.

## Controls and governance

The Head of Operational Risk owns the scale. The second line challenges every Critical and High residual rating and a sample of the rest. Bulwark records scores, evidence and challenges, and Internal Audit tests the process. Changes to the scales go to the Operational Risk Committee for approval. A unit that scores risks lower than the second line suggests, on average and over two cycles, is reviewed.

## Regulatory basis

OSFI's operational risk management and resilience guideline (E-21) expects a documented risk and control self-assessment, indicators with thresholds and escalation, and scenario analysis. This document is not regulatory guidance.

## Related documents

*Annual Risk and Control Self-Assessment*, *Operational Risk Management Framework*, *Operational Risk Capital: Standardized Approach*, *Operational Risk Committee: Terms of Reference*.
