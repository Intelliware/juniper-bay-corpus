---
title: "Estuary System Overview"
id: estuary-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "4.1"
effective: 2026-04-19
review: 2027-04-19
summary: "What Estuary does, how it supports machine learning and generative AI at the bank and which systems it connects to."
systems: [estuary, tributary, beacon, pilot, wavelength]
policies: [bcm-standard, change-mgmt-standard, data-classification, ai-use-policy, model-risk-policy, data-governance-policy]
refers_to: [estuary-recovery-plan]
related: [estuary-runbook, estuary-recovery-plan, tributary-system-overview, beacon-system-overview, pilot-system-overview]
---

# Estuary System Overview

## Purpose

Estuary is the machine-learning and generative AI platform. It provides the feature store, experiment tracking, the model registry, model serving and the LLM gateway through which approved generative AI use cases call language models. Models that score fraud, credit and customer signals in real time are served from it. If it is unavailable, models can't be updated or retrained and some real-time services fall back to cached models. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Data and Analytics Officer | Business owner; accepts risk for the platform |
| Head of Model Risk Management | Approves models for production under the *Model Risk Management Policy* |
| Head of Data and Analytics (including AI) | Technology owner and platform operations |
| Head of Data and Analytics (including AI) | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Data scientists** who train and register models.
- **Application teams** who call model endpoints.
- **Model Risk Management** who validate models and review usage.
- **Business teams** who use the approved LLM gateway under the *Responsible AI Policy*.

## Architecture and hosting

Estuary is built and maintained in-house, hosted in the Skyward public-cloud landing zone, in two Canadian regions. Estuary is built in-house on the Skyward public cloud. A feature store serves features online and offline; a training environment runs jobs on managed compute; a registry stores model versions with their validation status; a serving tier hosts approved models behind low-latency endpoints; and an LLM gateway brokers calls to language models with prompt and response logging, content filters and data loss controls.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tributary | Both | Training datasets and features in; predictions and monitoring data out |
| Beacon | Out | Fraud model scores and features |
| Pilot | Out | Credit decisioning model scores |
| Wavelength | Out | Personalization model scores |

## Data

Estuary holds training data copies, features, model artifacts, evaluation results and the logs of LLM gateway calls. Training data is subject to the *Data Governance Policy* and the *Enterprise Privacy Policy*; prompts and responses are logged and screened under the *Responsible AI Policy*. Data is classified **Confidential – Client** where it contains personal information.

## Support and change

Data and Analytics runs the platform. Model Risk Management validates every production model, and the Data and AI Governance Council oversees generative AI use cases. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Estuary Operations Runbook*.

## Resilience

Real-time scoring services keep a cached copy of their approved model, so a short Estuary outage affects retraining and change rather than live decisions. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Estuary Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
