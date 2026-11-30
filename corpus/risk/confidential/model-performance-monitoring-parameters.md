---
title: "Model Performance Monitoring: Parameter Schedule"
id: model-performance-monitoring-parameters
division: risk
classification: "confidential:risk"
doc_type: parameter-schedule
owner: "Head of Model Risk Management"
version: "3.0"
effective: 2026-05-04
review: 2027-05-04
summary: "Current KS, characteristic stability, calibration test, machine-learning drift and generative output thresholds, with minimum samples."
systems: [model-inventory, estuary]
refers_to: [model-performance-monitoring]
related: [model-performance-monitoring, model-risk-policy-limits-schedule, model-committee-minutes-2026-05, sop-ai-model-review]
---

# Model Performance Monitoring: Parameter Schedule

## Purpose

This schedule holds the calibrated thresholds for the *Model Performance Monitoring* methodology that are not already in the *Model Risk Management Policy: Limits and Delegated Authorities Schedule*. That schedule holds the tier definitions, validation frequency, the population stability index thresholds, the Gini thresholds for PD models, the back-test ratio bands and the correlation change thresholds; they are not repeated here, and they apply together with the values below. The values are confidential because they show how closely the bank watches its models.

## Parameters

| Statistic | Amber | Red | Previous amber and red |
|---|---|---|---|
| KS statistic for a PD model | Below 0.36 | Below 0.28 | Below 0.34 and 0.26 |
| Characteristic stability index, any key input | 0.18 | 0.30 | 0.20 and 0.35 |
| Binomial test p-value for under-predicted defaults | At or below 0.05 | At or below 0.01 | At or below 0.025 and 0.005 |
| Hosmer-Lemeshow p-value | Below 0.10 | Below 0.025 | Below 0.05 and 0.01 |
| Machine-learning AUC drop from validation | 0.03 | 0.05 | 0.04 and 0.06 |
| Embedding drift, cosine distance | 0.07 | 0.12 | Not measured |
| Generative output defect rate | 2.5% | 4.0% | 3.0% and 5.0% |

## Minimum samples

| Test | Minimum |
|---|---|
| Calibration tests on a PD model | At least 30 observed defaults, otherwise reported but not rated |
| Generative output review | 400 sampled outputs a month for each use case in production |
| ML monitoring window | At least 5,000 scored cases |

## Rationale

The Model Risk Committee approved the changes in May 2026. Calibration tests became more sensitive after the FY2025 review found two models that had under-predicted defaults for three quarters without an amber signal. Generative output thresholds were tightened after the first full year of production use of Estuary and reflect that client-facing outputs are never lower than Tier 2. The embedding drift measure is new and applies to retrieval and summarization use cases.

## Review triggers

The schedule is reviewed once a year with the validation plan. It is reopened when more than 15% of Tier 1 and Tier 2 models are amber in a quarter, when a model fails in production without a prior amber or red, or when the E-23 transition changes the monitoring expectations for AI models.

## Worked example

Current values together with the Model Risk Management Policy thresholds (PSI amber 0.12, Gini amber 0.62 and red 0.55). A Tier 1 PD model reports PSI 0.078, Gini 0.541, KS 42.1 points (0.421), a calibration ratio of 1.18 with a binomial p-value of 0.042, and Hosmer-Lemeshow p = 0.77.

1. PSI is below 0.12: green. KS is above 0.36: green.
2. The calibration ratio of 1.18 is within the policy band of 0.8 to 1.25. The p-value of 0.042 is at or below 0.05 but above 0.01: amber.
3. Hosmer-Lemeshow p = 0.77 is above 0.10: green.
4. Gini 0.541 is below the red level of 0.55 in the policy schedule: red. A red result on a Tier 1 model goes to the Model Risk Committee at its next meeting.

A machine-learning model with validation AUC 0.81 scores 0.77 on the latest window: a drop of 0.04, which is amber. A generative summarization use case has 11 unsupported outputs in a sample of 400, a defect rate of 2.75%: amber.
