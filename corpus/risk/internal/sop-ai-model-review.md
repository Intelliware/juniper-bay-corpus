---
title: "AI and Generative AI Use Case Review"
id: sop-ai-model-review
division: risk
classification: internal
doc_type: sop
owner: "Head of Model Risk Management"
version: "1.4"
effective: 2026-09-08
review: 2027-09-08
summary: "How AI and generative AI use cases are taken in, risk tiered, tested for accuracy, bias, robustness and hallucination, approved with human oversight and monitored."
systems: [estuary, model-inventory]
policies: [ai-use-policy, model-risk-policy, data-governance-policy]
committees: [data-council, model-committee]
refers_to: [model-performance-monitoring, model-performance-monitoring-parameters]
related: [ai-use-policy, sop-model-validation, model-risk-policy, osfi-e23-compliance-mapping, risk-model-risk-management-procedure]
---

# AI and Generative AI Use Case Review

## Purpose

To make sure that every use of machine learning and generative AI at the bank is understood, tiered by risk, tested before launch, overseen by people who can intervene, and monitored while it runs, as required by the *Responsible AI Policy*.

## Scope

New use cases and material changes on the Estuary platform and in any vendor tool that embeds AI. It covers staff-facing copilots, client-facing assistants, decision models and document or code generation. Experiments with no production data and no client exposure follow the sandbox rules and need only registration.

## Roles

| Role | Responsibility |
|---|---|
| Use case sponsor | Business owner who is accountable for outcomes |
| AI product owner | Prepares the intake and the evidence |
| AI risk reviewer (Model Risk Management) | Tiers the use case and sets the test plan |
| Privacy and Legal reviewers | Check data use, consent and contractual terms |
| Data and AI Governance Council | Approves the highest-risk use cases |
| Head of Model Risk Management | Approves tier and release conditions |

## Trigger and frequency

At intake for every new use case, on a material change of model, prompt design, data or users, and on a monitoring alert.

## Procedure

1. The sponsor submits the intake form: purpose, users, data used, the decisions the output influences, and the fallback if the system fails. The product owner records the use case in the Model Registry.
2. The AI risk reviewer assigns a risk tier using the questions on client impact, decision autonomy, data sensitivity, explainability need and reversibility. Tier assignment is recorded with its rationale.
3. Privacy checks that personal information is used for a permitted purpose and that a privacy impact assessment is complete where required. Legal checks the vendor's terms, including model training on bank data.
4. The reviewer agrees the test plan with the product owner according to the tier.
5. The product owner runs accuracy tests against a labelled sample that represents real use.
6. For models affecting clients, the reviewer tests for bias across the groups relevant to the use, and records any difference in outcomes with the explanation.
7. For generative systems, the reviewer tests for hallucination on a prepared question set, checks that answers are grounded in the approved sources and run adversarial prompts for injection, leakage of confidential data and unsafe content.
8. The reviewer tests robustness: input variations, unusual data and failure of upstream services.
9. The sponsor documents the human oversight design: who reviews outputs, when a person must decide instead, how a client can reach a human, and how users report problems.
10. The reviewer prepares the review note. The Head of Model Risk Management approves, approves with conditions or declines. Tier 1 use cases go to the Data and AI Governance Council.
11. The product owner configures logging of prompts, outputs and overrides in Estuary and enrolls the use case in monitoring.
12. The reviewer sets the review date and monitoring measures from *Model Performance Monitoring*. A breach triggers re-testing and, if needed, suspension.

## Controls

- No use case goes live without a registry entry and an approved tier.
- Prompt and model version changes are controlled through change management.
- Client-facing assistants display that the person is dealing with AI.
- Logs retained to allow reconstruction of a decision.

## Exceptions and escalation

A use case found running without review is suspended by the sponsor's executive within one business day, unless the Chief Risk Officer permits continuation with controls. Serious harms or leaks are treated as incidents under the *Technology and Cyber Incident Management Standard*.

## Records

Intake, test results, approvals and monitoring reports are kept under the *Records Management and Retention Policy*.

## Service levels and measures

Intake reviewed within the agreed turnaround; number of live use cases without current review; overrides by humans as a share of outputs.

## Related documents

*Responsible AI Policy*; *Model Validation and Approval*; *Model Performance Monitoring: Parameter Schedule*.

## Revision history

| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.3 | 2026-03-09 | Added prompt injection tests | Head of Model Risk Management |
| 1.4 | 2026-09-08 | Human oversight design step | Chief Risk Officer |
