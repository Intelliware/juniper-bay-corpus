---
title: "Provision System Overview"
id: ifrs9-engine-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "3.0"
effective: 2026-04-18
review: 2027-04-18
summary: "What Provision does, how it calculates IFRS 9 expected credit losses and which systems it connects to."
systems: [ifrs9-engine, tributary, ledgerline, riskrate]
policies: [bcm-standard, change-mgmt-standard, data-classification, model-risk-policy, accounting-policy-manual, data-governance-policy]
refers_to: [ifrs9-engine-recovery-plan]
related: [ifrs9-engine-runbook, ifrs9-engine-recovery-plan, tributary-system-overview, ledgerline-system-overview, riskrate-system-overview]
---

# Provision System Overview

## Purpose

Provision is the IFRS 9 expected credit loss engine. It assigns each exposure to a stage, runs the forward-looking economic scenarios, calculates expected credit loss and produces the allowance and the supporting disclosures. Its results go into the bank's financial statements each quarter, so its monthly run calendar is fixed. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Financial Officer | Business owner; accepts risk for the platform |
| Chief Risk Officer | Owner of the credit models and staging criteria |
| Head of Model Risk Management | Validates the models and scenarios under the *Model Risk Management Policy* |
| Head of Data and Analytics (including AI) | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs Drydock, the platform it is hosted on |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Finance and Credit Risk analysts** who run and review the allowance.
- **Model owners** who maintain the parameter models.
- **The Disclosure Committee**, who review allowance results.
- **Internal Audit and the external auditors**.

## Architecture and hosting

Provision is built and maintained in-house, hosted on the Drydock private cloud in the two primary data centres. Provision is built in-house on the Drydock private cloud. A data preparation layer takes exposure and account data from Tributary and ratings from RiskRate; a staging engine applies the criteria for significant increase in credit risk; a calculation engine applies probability of default, loss given default and exposure at default models to each scenario; and an aggregation layer produces the allowance by portfolio, stage and entity and sends results to Ledgerline.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tributary | In | Exposure, account and economic scenario data from certified datasets |
| Ledgerline | Out | Allowance and provision results for financial close |
| RiskRate | In | Obligor ratings and probability of default inputs |

## Data

Provision holds exposure-level credit data, model parameters, scenario weights and allowance results. The data is classified **Confidential – Internal**, with the model parameters and the scenario weights restricted to Credit Risk and Finance. Records follow the *Records Management and Retention Policy*.

## Support and change

Data and Analytics runs and supports the platform. The Chief Risk Officer's team owns the models and Finance owns the result. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Provision Operations Runbook*.

## Resilience

Provision is a calendar-driven tier 2 platform. Recovery matters most in the days before the monthly run and quarter-end. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Provision Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
