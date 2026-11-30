---
title: "Responsible AI Policy"
id: ai-use-policy
division: risk
classification: internal
doc_type: policy
owner: "Chief Risk Officer"
version: "2.1"
effective: 2026-04-01
review: 2027-04-01
summary: "Principles, roles and controls for responsible use of artificial intelligence at Juniper Bay."
systems: [estuary, model-inventory, tributary, meridian-risk]
policies: [model-risk-policy, data-governance-policy, privacy-policy, information-barriers]
related: [model-risk-policy, privacy-policy, data-governance-policy, model-committee-terms-of-reference, technology-data-and-analytics-including-ai-overview]
---

# Responsible AI Policy

## Purpose

The Responsible AI Policy sets expectations for how Juniper Bay designs, buys, tests, deploys and monitors artificial intelligence, including generative AI. It supports OSFI Guideline E-23 on model risk, the Personal Information Protection and Electronic Documents Act (PIPEDA) and the bank's commitments to fair treatment. It is approved by the Chief Risk Officer.

## Scope

All AI and machine-learning systems used in the bank's business, whether built in house on Estuary, bought from a supplier or embedded in a third-party tool. It also covers employee use of public generative AI tools.

## Principles

1. **Accountable.** Every AI use case has a named business owner who is accountable for outcomes.
2. **Fair.** Outcomes are tested for bias against prohibited grounds and for effects on vulnerable clients.
3. **Transparent and explainable.** Clients and staff are told when AI is used in a decision that affects them; decisions about credit and similar outcomes can be explained.
4. **Private and secure.** Personal and confidential data is used only as the *Enterprise Privacy Policy* and *Data Classification and Handling Standard* allow. Confidential data is not entered into unapproved public tools.
5. **Human oversight.** A person can review and override material AI-assisted decisions. Higher-risk use cases have defined human-in-the-loop controls.
6. **Reliable.** AI models are validated, tested for robustness and monitored, including for hallucination and drift.
7. **Documented.** Each use case is registered with its purpose, data, model, risks and controls.

## Governance

| Body or role | Responsibility |
|---|---|
| Data and AI Governance Council | Reviews use cases, sets technical standards |
| Model Risk Committee | Approves higher-tier AI models under the *Model Risk Management Policy* |
| Chief Data and Analytics Officer | Owns the AI platform and standards |
| Chief Privacy Officer | Reviews privacy impact for AI use cases |
| Chief Risk Officer | Owns the policy and risk classification |
| Technology and Cyber Risk Committee | Reviews security risks of AI |

## Use case risk classification

Use cases are classified as high, medium or low risk based on client impact, autonomy, data sensitivity and regulatory exposure. High-risk use cases need full model validation, a privacy impact assessment, a fairness assessment and approval from the Model Risk Committee before launch. Low-risk internal productivity uses follow simplified controls.

## Generative AI

Generative AI tools approved for staff are listed on The Dock. Staff must check outputs, must not rely on them for decisions without review, and must record when material content was produced with AI assistance. Prompts must not contain client-identifying data unless the approved tool is certified for it.

## Third-party AI

Suppliers' AI features are assessed under the *Third-Party Risk Management Policy*, including how supplier models use bank data.
