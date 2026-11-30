---
title: "Model Registry (Plumb Line) System Overview"
id: model-inventory-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "1.6"
effective: 2026-05-04
review: 2027-05-04
summary: "What the Model Registry (Plumb Line) does, how it is built and what it connects to."
systems: [model-inventory, estuary, oprisk-grc, private-cloud]
policies: [model-risk-policy, ai-use-policy, data-governance-policy, change-mgmt-standard]
related: [estuary-system-overview, oprisk-grc-system-overview, model-risk-policy, ai-use-policy, meridian-risk-system-overview]
---

# Model Registry (Plumb Line) System Overview

## Purpose

The Model Registry, known internally as Plumb Line, is the inventory of the bank's models and the workflow for validating them. It records each model's purpose, owner, tier, inputs, assumptions, limitations, version history, validation status and monitoring results, and covers traditional statistical and financial models, vendor models and machine learning and generative AI models. It implements the inventory and validation requirements of the *Model Risk Management Policy* and the *Responsible AI Policy* and supports the expectations of OSFI Guideline E-23. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Risk Officer | Business owner |
| Head of Model Risk Management | Process owner; independent validation |
| Chief Data and Analytics Officer | Owner of AI model governance with the Data and AI Governance Council |
| Head of Data and Analytics (including AI) | Technology owner |

## Users

Model developers and owners across the bank, Model Risk Management validators, Internal Audit and the second-line risk teams. Business model owners attest annually that their inventory entries are complete.

## Architecture and hosting

The Model Registry is built in-house and runs on the **Drydock** private cloud. It has an inventory database, a validation workflow with tasks, findings and approvals, a document store for validation reports and a reporting layer. Entries are linked to the technical model artefacts held in **Estuary**, so that the model version in production can be compared with the validated version.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Estuary | Both | Model metadata and version identifiers in; validation status and approval out, gating deployment |
| Bulwark | Out | Model risk issues and overdue validations as operational risk items |

## Data

The registry holds model documentation, performance results and validation findings. These may include proprietary methodology and, for some AI models, descriptions of training data, but it holds no client records. Data is classified under the *Data Classification and Handling Standard*. Validation tiers and review frequencies are set in the *Model Risk Management Policy* and its schedule, not in this overview.

## Support and change

Changes follow the *Technology Change Management Standard* and, for workflow changes, the Model Risk Committee. Support requests go through Deckhand.

## Resilience

The registry is built on Drydock and backed up with the platform's standard services. As a tier 3 system it has no separate disaster recovery plan; if it is unavailable, model deployments that need an approval check wait until it returns.
