---
title: "Bayline System Overview"
id: "bayline-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.1"
effective: 2026-06-04
review: 2027-06-05
summary: "What Bayline does (mortgage), how it is built and run, and which systems it connects to."
systems: ["bayline", "private-cloud", "esb", "pilot", "lighthouse", "sextant", "anchor", "keelson"]
products: ["fixed-mortgage", "variable-mortgage", "home-equity-line"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["bayline-recovery-plan"]
related: ["bayline-runbook", "pilot-system-overview", "lighthouse-system-overview", "sextant-system-overview", "anchor-system-overview"]
---

# Bayline System Overview

## Purpose

Bayline takes a mortgage or home equity line application from the first broker or branch contact to funding: application capture, underwriting workflow, appraisal ordering, commitment letters and the funding instruction. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Mortgage Operations | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Mortgage specialists and mobile mortgage advisors in the branch network.
- Mortgage underwriters and funding teams in the Mortgage Operations centres.
- Brokers, who submit applications through the broker channel.
- Appraisers, through the appraisal ordering integration.

## Architecture and hosting

Bayline is a licensed vendor package running on **Drydock**, the private cloud in the two primary data centres. It has web and application tiers, a workflow engine, a document store and a relational database. Applications arrive from the branch, broker and digital channels; Bayline calls Pilot for the credit decision, orders appraisals from external providers and records collateral in Sextant.

Bayline is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Mortgage** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Pilot | Out | Credit decision requests and decision responses |
| Lighthouse | Both | Client context in; application status and pipeline back to the client view |
| Sextant | Both | Property valuation requests and PPSA and charge registration details |
| Anchor | Out | Funded loan postings and fee accounting |
| Keelson | Out | Home equity line components that are serviced alongside consumer credit |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Bayline holds applicant identity and income details, employment, property and appraisal information and commitment documents. It is classified **Confidential – Client** under the *Data Classification and Handling Standard*; documents are retained under the *Records Management and Retention Policy*.

## Support and change

Application Engineering (Mortgage Platforms) supports the package and its configuration. The vendor provides fixes under a support agreement. First contact is the service desk in Deckhand. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Bayline Operations Runbook*.

## Resilience

Bayline's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Bayline Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
