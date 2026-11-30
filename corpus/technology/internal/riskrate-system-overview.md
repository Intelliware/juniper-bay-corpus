---
title: "RiskRate System Overview"
id: "riskrate-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.1"
effective: 2026-05-15
review: 2027-05-16
summary: "What RiskRate does (credit risk), how it is built and run, and which systems it connects to."
systems: ["riskrate", "private-cloud", "model-inventory", "fathom", "crestline", "meridian-risk"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["riskrate-recovery-plan"]
related: ["riskrate-runbook", "fathom-system-overview", "crestline-system-overview", "meridian-risk-system-overview"]
---

# RiskRate System Overview

## Purpose

RiskRate calculates borrower and facility risk ratings for commercial and corporate exposures. It runs the approved rating models and stores the ratings, supporting capital and provisioning calculations. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Risk Officer | Business owner; accepts risk for the platform |
| Head of Credit Risk Analytics | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Credit risk analysts and model owners.
- Commercial adjudicators using ratings in Fathom.
- Finance and Treasury staff using ratings in capital and provisioning.
- Model Risk Management reviewers.

## Architecture and hosting

RiskRate is built in-house on **Drydock**. It runs the approved borrower and facility risk rating models, accepts financial statement and qualitative inputs from Fathom, stores each rating with its model version and feeds downstream capital and provisioning systems. Model releases follow the *Model Risk Management Policy*.

RiskRate is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Credit risk** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Fathom | Both | Rating requests in; ratings out |
| Crestline | Out | Counterparty ratings |
| Meridian | Out | Ratings for exposure and capital calculations |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

RiskRate holds borrower financials and rating history. It is classified **Confidential – Client**; model parameters are confidential and are governed by Risk Management.

## Support and change

Application Engineering (Risk Platforms) supports operation; the Credit Risk modelling team owns the models. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *RiskRate Operations Runbook*.

## Resilience

RiskRate's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *RiskRate Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
