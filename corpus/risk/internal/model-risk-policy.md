---
title: "Model Risk Management Policy"
id: model-risk-policy
division: risk
classification: internal
doc_type: policy
owner: "Chief Risk Officer"
version: "4.0"
effective: 2026-02-01
review: 2027-02-01
summary: "Principles and controls for the development, validation, approval, use and monitoring of models."
systems: [model-inventory, estuary, meridian-risk, ifrs9-engine, riskrate]
policies: [ai-use-policy, risk-appetite-framework]
refers_to: [model-risk-policy-limits-schedule]
related: [model-committee-terms-of-reference, risk-model-risk-management-overview, osfi-e23-compliance-mapping, ai-use-policy, model-risk-e-23-uplift-charter]
---

# Model Risk Management Policy

## Purpose

The Model Risk Management Policy governs how Juniper Bay manages the risk of decisions based on incorrect or misused models. It reflects OSFI Guideline E-23 and covers statistical, financial and machine-learning models, including those used for credit decisions, capital, provisioning, pricing, stress testing, interest rate risk, fraud and AI applications. It is approved by the Chief Risk Officer.

## Principles

1. **Every model is registered.** No model is used before it is entered in the Model Registry (Plumb Line) with an owner, purpose and tier.
2. **Tiering by materiality.** Models are tiered by financial impact and client impact. Tiers set validation frequency, monitoring and approval authority.
3. **Independent validation.** Validators are independent of developers and users, and challenge data, conceptual soundness, implementation and performance.
4. **Fit for purpose.** Models are used only within their approved purpose; limitations and compensating controls are documented.
5. **Ongoing monitoring.** Performance, stability and data drift are monitored against thresholds, with action when thresholds are crossed.
6. **Change control.** Material changes require re-validation before use.
7. **Responsible AI.** AI and machine-learning models follow this policy and the *Responsible AI Policy*.

## Roles

| Role | Responsibility |
|---|---|
| Model owner | Accountable for the model's performance and use |
| Model developer | Builds, documents and tests the model |
| Model Risk Management | Validates, challenges and maintains the registry |
| Model Risk Committee | Approves higher-tier models, reviews findings and exceptions |
| Chief Risk Officer | Approves the policy and significant overlays |
| Internal Audit | Reviews the effectiveness of validation |

## Thresholds and authorities

Model tier definitions, validation frequencies, performance thresholds, remediation timelines and approval authorities are in the confidential *Model Risk Management Policy: Limits and Delegated Authorities Schedule*.

## Vendor and third-party models

Vendor models are subject to the same expectations where possible, supplemented with the contractual and monitoring controls in the *Third-Party Risk Management Policy*. Where source access is not available, additional outcome-based testing is required.

## Overlays

Where a model is known to be inadequate, a management overlay may be applied under documented governance and with an end date.

## Reporting

Model Risk Management reports monthly to the Model Risk Committee, and quarterly to the Enterprise Risk Committee and the Risk Committee of the Board.
