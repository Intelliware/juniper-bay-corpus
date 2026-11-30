---
title: "Model Performance Monitoring"
id: model-performance-monitoring
division: risk
classification: internal
doc_type: calculation-methodology
owner: "Head of Model Risk Management"
version: "3.0"
effective: 2026-05-04
review: 2027-05-04
summary: "How Model Risk Management measures stability, discrimination and calibration for scorecards and other models, monitors drift in machine-learning and generative AI models, and tiers models by materiality."
systems: [model-inventory, estuary]
policies: [model-risk-policy, ai-use-policy]
refers_to: [model-performance-monitoring-parameters]
related: [sop-model-validation, sop-ai-model-review, model-risk-policy-limits-schedule, osfi-e23-compliance-mapping, risk-model-risk-management-procedure]
---

# Model Performance Monitoring

## Purpose and scope

This methodology explains the statistics that Model Risk Management and model owners use to monitor models after approval: whether the population has shifted, whether the model still ranks risk, whether its predictions are calibrated, and whether machine-learning and generative AI models have drifted. It applies to every model in the Model Registry (Plumb Line), including those run in Estuary. The monitoring frequency and the performance thresholds come from the tier of the model. Results go to the model owner, to Model Risk Management and, for red results on higher tiers, to the Model Risk Committee.

## Formula

```text
Population stability index:   PSI = Σ over bins b of ( A_b − E_b ) × ln( A_b / E_b )             (A = actual share, E = development share)
Characteristic stability:     CSI_x = the same formula applied to the distribution of input variable x
Gini coefficient:             Gini = 2 × AUC − 1,    AUC = area under the ROC curve (cumulative bads against cumulative goods, riskiest first)
Kolmogorov-Smirnov:           KS = max over cut-offs of | cumulative share of bads − cumulative share of goods |
Calibration ratio:            Observed defaults / Predicted defaults  (predicted = Σ PD_i)
Binomial test:                p-value = P( X ≥ observed ),  X ~ Binomial( n, average PD )            (one-sided, for under-prediction)
Hosmer-Lemeshow:              HL = Σ over groups g of ( O_g − n_g × p_g )^2 / ( n_g × p_g × (1 − p_g) ),   df = groups − 2
ML performance drift:         ΔAUC = AUC at validation − AUC on the monitoring window
Embedding drift (text):       cosine distance between the mean embedding of the monitoring window and of the validation sample
Generative output quality:    Defect rate = outputs judged unsupported or unsafe by reviewers / outputs sampled
```

## Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| A_b, E_b | Share of the population in bin b now and at development | Decimal | Model Registry, Estuary |
| AUC | Area under the ROC curve | 0 to 1 | Model Registry |
| n, PD_i | Number of accounts and predicted PD of each | Count, decimal | Model owner |
| O_g, n_g, p_g | Observed defaults, accounts and average PD in group g | Count, count, decimal | Model owner |
| Reviewer sample | Monthly sample of generative outputs reviewed by the model owner and a second reviewer | Count | Estuary |

## Conventions

- Bins use the development quintiles or deciles. A bin with no observation is given a small floor share (0.0001) so the logarithm is defined.
- Gini and KS are measured on accounts with a full outcome window; accounts still inside the window are excluded and reported separately.
- Calibration tests use annual default rates and the model's through-the-cycle or point-in-time basis as defined in its documentation. A back-test on fewer than a minimum number of defaults is reported but not rated.
- Monitoring reports are produced after each month end for Tier 1, quarter end for Tier 2 and semi-annually for Tier 3. A missing report counts as red until delivered.
- Generative AI outputs are sampled at random and stratified by use case. Reviewers record unsupported claims, unsafe content and data leakage separately.
- Model tiers follow the *Model Risk Management Policy* and are set by materiality: financial impact, client-facing decisions, regulatory use. A model with a generative component that talks to clients is never below Tier 2.

## Worked example

Illustrative values, not current parameters.

PSI. The development shares in five score bins are 10%, 20%, 30%, 25%, 15% and the current shares are 6%, 15%, 27%, 29%, 23%. The bin terms are 0.0204, 0.0144, 0.0032, 0.0059 and 0.0342, so PSI = 0.078.

Discrimination. Five score bands (riskiest first) hold goods 800, 1,500, 2,600, 2,700, 2,400 and bads 160, 120, 90, 45, 15, so 10,000 goods and 430 bads. Area under the ROC curve = 0.7704, so Gini = 0.541. The largest gap between cumulative bads and cumulative goods is 0.421, so KS = 42.1 points.

Calibration. A portfolio of 12,500 accounts has an average PD of 0.80%, so 100 defaults are predicted, and 118 are observed. The calibration ratio is 1.18. The one-sided binomial p-value, P(X ≥ 118), is 0.042.

Hosmer-Lemeshow. Five groups of 2,500 accounts have predicted rates 0.2%, 0.4%, 0.8%, 1.4%, 3.0% (5, 10, 20, 35 and 75 expected defaults) and observed defaults 6, 11, 22, 33, 81. HL = 1.11 on 3 degrees of freedom, p = 0.77.

## Parameters

The calibrated parameters are the thresholds for these statistics and the tier criteria. Current values are in the *Model Performance Monitoring: Parameter Schedule*. The tier definitions, validation frequency and the PSI, Gini, back-test and correlation thresholds that apply to every model are in the *Model Risk Management Policy: Limits and Delegated Authorities Schedule*; the parameter schedule adds the thresholds that this methodology uses beyond those.

## Controls and governance

The Head of Model Risk Management owns the method. Model owners produce the monitoring pack in Estuary and Model Risk Management reviews it independently. A red result on a Tier 1 or Tier 2 model is reported to the Model Risk Committee at its next meeting under *Model Validation and Approval*. Machine-learning and generative AI models are reviewed under *AI and Generative AI Use Case Review* and the *Responsible AI Policy*. Internal Audit samples monitoring packs each year.

## Regulatory basis

OSFI's model risk management guideline (E-23) expects ongoing monitoring, defined thresholds and escalation, risk-based tiering and its application to artificial intelligence and machine-learning models. The IRB minimum requirements in OSFI's capital guideline require back-testing of PD, LGD and EAD estimates. This document is not regulatory guidance.

## Related documents

*Model Validation and Approval*, *AI and Generative AI Use Case Review*, *Model Risk Management Policy*, *Responsible AI Policy*.
