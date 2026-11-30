---
title: "Model Validation and Approval Procedure"
id: risk-model-risk-management-procedure
division: risk
classification: internal
doc_type: procedure
owner: "Head of Model Risk Management"
version: "2.5"
effective: 2026-05-18
review: 2027-05-18
summary: "The end-to-end procedure for registering, tiering, validating and approving a model, including AI and vendor models."
systems: [model-inventory, riskrate, ifrs9-engine]
policies: [model-risk-policy, ai-use-policy, data-governance-policy]
refers_to: [model-risk-policy-limits-schedule]
related: [risk-model-risk-management-overview, model-committee-terms-of-reference, osfi-e23-compliance-mapping, model-risk-e-23-uplift-charter]
---

# Model Validation and Approval Procedure

## Purpose and scope

This procedure governs how a new or changed model is registered, tiered, independently validated and approved for use, and how it is kept under review. It applies to in-house models, vendor-supplied models and components, and AI and machine learning tools. Tiering criteria, validation frequencies and delegated approval thresholds are in the *Model Risk Management Policy: Limits and Delegated Authorities Schedule*.

## Roles

| Role | Responsibility |
|---|---|
| Model owner | Accountable for the model's fitness for purpose and its monitoring |
| Model developer | Builds and documents the model |
| Model Validation Lead | Allocates validators, quality assures reports |
| Independent validator | Performs the validation |
| Model Risk Committee | Approves use, conditions and tier |
| Responsible AI Lead | Assesses AI-specific risks |

## Steps

1. **Register.** The owner registers the model in the Model Registry (Plumb Line) with purpose, data, methodology, users, systems and any vendor involved. AI models are flagged at this step.
2. **Tier.** Model Risk Management proposes a tier from materiality and complexity; the owner may challenge it. The Model Risk Committee confirms Tier 1 assignments.
3. **Plan.** The Model Validation Lead agrees a validation scope and timeline with the owner, setting dependencies such as data access and documentation.
4. **Submit.** The developer submits a complete documentation pack. Incomplete packs are returned within three business days.
5. **Validate.** The validator performs conceptual review, data quality checks, replication or benchmark testing, outcomes analysis, sensitivity and stress testing, and implementation testing. For AI models, fairness, explainability and robustness tests are added; for vendor models, the validator uses vendor documentation plus independent back-testing.
6. **Report.** The validator issues a report with findings rated by severity, limitations and a recommendation: approve, approve with conditions or reject.
7. **Respond.** The owner provides responses and remediation plans; Model Risk Management agrees due dates.
8. **Approve.** The Model Risk Committee decides. Lower-tier models may be approved at the delegated level set in the schedule.
9. **Implement.** The owner confirms the implemented model matches the validated one; Technology confirms deployment under change management.
10. **Monitor.** The owner submits monitoring reports at the agreed frequency. Breaches of monitoring triggers cause a review, which may restrict use.
11. **Revalidate or retire.** Validation is repeated at the policy frequency or on material change; retired models are marked in the registry.

## Controls

- No Tier 1 model enters production use without Committee approval.
- A monthly inventory completeness check against systems and vendor lists.
- Overdue validations and open findings reported monthly.
- Validators must be independent of the model's development.

## Records

Reports, decisions and conditions are retained in the Model Registry under the Records Management and Retention Policy.
