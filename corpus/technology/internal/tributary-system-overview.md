---
title: "Tributary System Overview"
id: tributary-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Data and Analytics (including AI)"
version: "1.0"
effective: 2026-03-19
review: 2027-03-19
summary: "What Tributary does, how it provides the enterprise data platform and which systems it connects to."
systems: [tributary, esb, ledgerline, meridian-risk, wavelength, estuary]
policies: [bcm-standard, change-mgmt-standard, data-classification, data-governance-policy, privacy-policy, cloud-standard]
refers_to: [tributary-recovery-plan]
related: [tributary-runbook, tributary-recovery-plan, esb-system-overview, ledgerline-system-overview, meridian-risk-system-overview]
---

# Tributary System Overview

## Purpose

Tributary is the enterprise data platform. It brings data from core systems into a governed lakehouse, maintains the data catalogue and lineage and serves certified datasets to reporting, risk, finance and analytics. Risk data aggregation for the bank depends on it. If it is unavailable, regulatory and management reporting is delayed, but day-to-day banking is not affected. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Data and Analytics Officer | Business owner; accepts risk for the platform |
| Head of Data and Analytics (including AI) | Technology owner and platform operations |
| Data and AI Governance Council | Approves data domains, owners and quality standards |
| Head of Data and Analytics (including AI) | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Data engineers** who build pipelines.
- **Analysts and data scientists** who use governed datasets.
- **Finance and Risk reporting teams** who rely on certified datasets.
- **Data stewards**, who manage quality rules and the catalogue.

## Architecture and hosting

Tributary is built and maintained in-house, hosted in the Skyward public-cloud landing zone, in two Canadian regions. Tributary is built in-house on the Skyward public cloud in two Canadian regions. An ingestion layer lands data from Slipway streams and batch extracts into a raw zone; transformation pipelines produce curated and certified zones; a catalogue and lineage service records datasets, owners and classifications; and a serving layer provides query access with row and column level controls tied to Helm roles.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Slipway | In | Event streams and change feeds from core systems |
| Ledgerline | Both | Finance datasets in; reporting extracts out |
| Meridian | Both | Risk exposures and positions in; certified risk datasets out |
| Wavelength | Out | Data for client communications and personalization under privacy controls |
| Estuary | Both | Training and feature datasets out; model outputs back |

## Data

Tributary holds copies of data from nearly every core system, including personal and financial information. Data is classified at ingestion under the *Data Classification and Handling Standard* and access follows the *Data Governance Policy* and the *Enterprise Privacy Policy*. Masking and tokenization apply to direct identifiers.

## Support and change

Data and Analytics runs the platform. Cloud infrastructure comes from Skyward and the Data and AI Governance Council sets the standards. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Tributary Operations Runbook*.

## Resilience

Tributary is tier 2 because reports and risk aggregation can wait a short time, but the overnight pipelines have hard deadlines for regulatory returns. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Tributary Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
