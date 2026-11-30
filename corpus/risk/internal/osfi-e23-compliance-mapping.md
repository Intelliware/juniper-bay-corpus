---
title: "Meeting OSFI Guideline E-23 Model Risk Management: Compliance Mapping"
id: osfi-e23-compliance-mapping
division: risk
classification: internal
doc_type: regulatory-mapping
owner: "Chief Risk Officer"
version: "2.0"
effective: 2026-02-23
review: 2027-02-23
summary: "How Juniper Bay meets OSFI Guideline E-23 on model risk management: requirements in plain terms, owners, policies, processes, systems and evidence."
systems: [model-inventory, riskrate, meridian-risk, ifrs9-engine]
policies: [model-risk-policy, ai-use-policy, data-governance-policy]
refers_to: [model-risk-policy-limits-schedule]
related: [risk-model-risk-management-overview, risk-model-risk-management-procedure, model-risk-e-23-uplift-charter, model-committee-terms-of-reference]
---

# Meeting OSFI Guideline E-23 Model Risk Management: Compliance Mapping

## Purpose

This mapping shows how Juniper Bay addresses OSFI Guideline E-23 Model Risk Management. It paraphrases the expectations in general terms and is neither a quotation of the Guideline nor legal or regulatory advice. Model Risk Management maintains it for the Chief Risk Officer, and progress against gaps is managed through the Model Risk (E-23) Uplift programme.

## How the requirements map

| Expectation (in plain terms) | Owner | Where it is addressed | Evidence |
|---|---|---|---|
| Model risk is governed by an enterprise framework with clear accountability | Chief Risk Officer; Risk Committee of the Board | Model Risk Management Policy; Enterprise Risk Management Framework | Annual policy approval; attestation |
| A definition of a model that is broad enough to cover emerging methods, including AI and machine learning | Head of Model Risk Management | Revised model definition in the policy | Definition in the policy; inventory tagging |
| A complete and current inventory of models | Model owners; Model Inventory and Governance team | Model Registry (Plumb Line) | Monthly completeness check |
| Models are risk-tiered, with oversight proportionate to the tier | Head of Model Risk Management | Tiering in the policy and the validation procedure | Tier fields in the registry |
| Models are developed with sound data, methods and documentation | Model owners and developers | Model development standards; Data Governance Policy | Documentation packs |
| Independent validation before use and periodically, with findings tracked | Model Validation Lead | Model Validation and Approval Procedure | Validation reports; findings tracker |
| Ongoing monitoring with defined triggers | Model owners | Monitoring standards | Monitoring reports reviewed at the Model Risk Committee |
| Approval, limitations and use of models are controlled | Model Risk Committee | Committee terms of reference | Decision log |
| Vendor and third-party models are controlled | Model Risk Management; Third-Party Risk Management | Vendor model validation approach; third-party assessments | Validation records; assessments in Convoy |
| AI and machine learning bring added controls on explainability, bias and data | Responsible AI Lead; Chief Data and Analytics Officer | Responsible AI Policy; single AI intake | AI intake records |

## Roles

The Chief Risk Officer is accountable. The Head of Model Risk Management owns the policy and validation function. Model owners in the businesses are accountable for their models. The Chief Data and Analytics Officer co-owns AI oversight through the Data and AI Governance Council. Internal Audit reviews the framework.

## Known gaps and actions

- Documentation for a number of older models is incomplete and is being remediated under the uplift programme.
- Validation capacity is limited and is addressed by hiring, contractors and a prioritization approach.
- The AI intake process is being built into the Model Registry, so that all AI tools are captured before use with client data.

Validation timeliness targets and delegated approval levels are in the *Model Risk Management Policy: Limits and Delegated Authorities Schedule*.
