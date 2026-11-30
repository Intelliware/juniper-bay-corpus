---
title: "Soundings System Overview"
id: actuarial-engine-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "1.0"
effective: 2026-08-22
review: 2027-08-22
summary: "What Soundings does, how it supports actuarial valuation and IFRS 17 measurement and which systems it connects to."
systems: [actuarial-engine, lifeline, anchor, ledgerline]
products: [term-life, health-dental, creditor-mortgage]
policies: [bcm-standard, change-mgmt-standard, data-classification, model-risk-policy, insurance-distribution, records-retention]
related: [lifeline-system-overview, anchor-system-overview, ledgerline-system-overview]
---

# Soundings System Overview

## Purpose

Soundings is the actuarial valuation and IFRS 17 measurement platform for Juniper Bay Insurance. It runs the projection and valuation models for policy liabilities, calculates the contractual service margin and risk adjustment and supports the Appointed Actuary's reports. Its results feed the insurer's financial statements and regulatory capital calculations. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Insurance | Business owner; accepts risk for the platform |
| Appointed Actuary | Owns the valuation models and signs the actuarial opinion |
| Chief Financial Officer | Receives the valuation results for financial statements |
| Head of Data and Analytics (including AI) | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs Drydock, the platform it is hosted on |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Actuaries and actuarial analysts** who maintain and run the models.
- **Insurance Finance** who book the results.
- **The Appointed Actuary**, who reviews and signs off the results.
- **Internal Audit and the external auditors**.

## Architecture and hosting

Soundings is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Soundings is a licensed vendor package on the Drydock private cloud. A modelling environment holds the projection models and assumptions; a calculation grid runs the monthly and quarterly valuations in parallel; and a results layer holds cash flows, the contractual service margin roll-forward and reporting views. Policy and claims data come from Lifeline, and results are posted to Anchor and Ledgerline.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lifeline | In | Policy, in-force and claims data for valuation |
| Anchor | Out | Insurance liability and income postings |
| Ledgerline | Out | IFRS 17 results for consolidation and regulatory reporting |

## Data

Soundings holds policy-level data, actuarial assumptions, model code, valuation results and the audit trail of runs. The data is classified **Confidential – Internal**; the assumptions and results are restricted to Actuarial and Insurance Finance. Records follow the *Records Management and Retention Policy*.

## Support and change

Data and Analytics supports the platform with the vendor; the Actuarial team owns the models and the run calendar. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the service desk knowledge base.

## Resilience

The platform is backed up daily and the model and assumption libraries are held under version control in Shipwright. Recovery arrangements are recorded in Lifeboat under the *Business Continuity and Disaster Recovery Standard* and reviewed each year by the technology owner.
