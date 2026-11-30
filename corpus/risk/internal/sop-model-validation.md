---
title: "Model Validation and Approval"
id: sop-model-validation
division: risk
classification: internal
doc_type: sop
owner: "Head of Model Risk Management"
version: "3.2"
effective: 2026-07-06
review: 2027-07-06
summary: "How Model Risk Management tiers models, validates them in proportion to their tier, issues findings and decides approval, conditions and revalidation."
systems: [model-inventory]
policies: [model-risk-policy]
committees: [model-committee]
refers_to: [model-performance-monitoring, model-performance-monitoring-parameters]
related: [model-risk-policy, model-risk-policy-limits-schedule, osfi-e23-compliance-mapping, risk-model-risk-management-procedure, model-committee-terms-of-reference]
---

# Model Validation and Approval

## Purpose

To give every model used in a business decision an independent challenge proportionate to its risk, before it is used and at regular intervals afterwards, in line with the *Model Risk Management Policy*.

## Scope

All models in the Model Registry (Plumb Line), whether built in house or bought: credit, market, liquidity, capital, financial crime, pricing and artificial intelligence models. Generative AI use cases follow *AI and Generative AI Use Case Review*, which uses this procedure's findings process.

## Roles

| Role | Responsibility |
|---|---|
| Model owner | Develops or sponsors the model and supplies the documentation |
| Model developer | Builds and tests the model |
| Validator (Model Risk Management) | Performs the independent validation |
| Head of Model Risk Management | Approves tier and validation scope; signs the validation report |
| Model Risk Committee | Approves high-tier models and conditions |
| Internal Audit | Reviews the validation process, not individual models |

## Trigger and frequency

A validation is triggered by a new model, a material change, a performance breach under *Model Performance Monitoring*, or the end of the revalidation cycle for the tier.

## Procedure

1. The model owner registers the model, or the change, in the Model Registry with its purpose, users, data sources and materiality estimate.
2. Model Risk Management assigns a tier from the materiality and complexity scoring in the *Model Risk Management Policy*. The Head of Model Risk Management confirms the tier.
3. The validator agrees the validation plan with the model owner. Scope grows with the tier: top-tier models receive conceptual soundness review, independent replication, back-testing, sensitivity and stress analysis and implementation review; lower tiers receive a reduced set.
4. The model owner delivers documentation, code or configuration, development data and the monitoring plan.
5. The validator reviews conceptual soundness: assumptions, theory and fit to the intended use.
6. The validator tests the data for quality, representativeness and lineage, and tests the implementation against the design.
7. The validator performs outcome analysis, replication and sensitivity tests, and records the results.
8. Each issue is rated by severity and logged in the Model Registry as a finding with an owner and due date.
9. The validator drafts the report. The model owner has five working days to respond on factual accuracy. Disagreements stay in the report.
10. The Head of Model Risk Management decides the outcome: approved, approved with conditions, or not approved. Top-tier decisions go to the Model Risk Committee.
11. For a conditional approval, the validator records any use restriction, for example a cap on volume, a manual overlay or a shorter revalidation date, and informs the model's users.
12. The validator sets the next revalidation date from the tier and the findings, and the registry status is updated before the model is released.

## Controls

- No production use of a model that is not in the registry with a valid approval.
- Validators have no role in developing the models they review.
- Open high-severity findings reviewed monthly by the Model Risk Committee.
- Registry data reconciled each quarter to the systems that run the models.

## Exceptions and escalation

An urgent business need may justify temporary use before validation is complete, only with written approval from the Chief Risk Officer, a defined expiry and compensating controls. Overdue findings escalate from the model owner's executive to the Model Risk Committee after thirty days.

## Records

Validation plans, reports, findings and approvals are kept in the registry under the *Records Management and Retention Policy*.

## Service levels and measures

Validations completed within plan; findings closed on time; models past their revalidation date; temporary approvals granted.

## Related documents

*Model Performance Monitoring*; *Model Risk Management Policy: Limits and Delegated Authorities Schedule*; *Meeting OSFI Guideline E-23 Model Risk Management: Compliance Mapping*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 3.1 | 2026-01-12 | Aligned with E-23 definitions | Chief Risk Officer |
| 3.2 | 2026-07-06 | Conditional approval wording and use restriction step | Head of Model Risk Management |
