---
title: "Ledgerline System Overview"
id: ledgerline-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-06-23
review: 2027-06-23
summary: "What Ledgerline does, how it supports financial close, consolidation and regulatory reporting and which systems it connects to."
systems: [ledgerline, anchor, tributary, meridian-risk, keystone-alm]
policies: [bcm-standard, change-mgmt-standard, data-classification, accounting-policy-manual, disclosure-policy]
refers_to: [ledgerline-recovery-plan]
related: [ledgerline-runbook, ledgerline-recovery-plan, anchor-system-overview, tributary-system-overview, meridian-risk-system-overview]
---

# Ledgerline System Overview

## Purpose

Ledgerline is the financial close, consolidation and regulatory reporting platform. It consolidates legal entities, runs close tasks and eliminations, and produces the bank's OSFI returns and capital and liquidity reporting. A delay in Ledgerline can put regulatory filing dates and the quarterly disclosure at risk, so its calendar is as important as its availability. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Financial Officer | Business owner; accepts risk for the platform |
| Head of Regulatory Reporting | Owns the regulatory returns and their filing calendar |
| Head of Financial Reporting | Owns the close and consolidation process |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs Drydock, the platform it is hosted on |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Financial Reporting and Regulatory Reporting staff**.
- **Corporate Treasury** who source capital and liquidity data.
- **The Disclosure Committee**, who review results before release.
- **Internal Audit and the external auditors**.

## Architecture and hosting

Ledgerline is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Ledgerline is a vendor package on the Drydock private cloud. A consolidation engine applies entity structures, currency translation and eliminations; a close management tier tracks tasks and sign-offs; a regulatory reporting tier maps ledger and risk data to return templates and validates them; and a data layer receives balances from Anchor, certified datasets from Tributary and exposure data from the risk and asset-liability systems.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Anchor | In | Ledger balances and journals by entity |
| Tributary | Both | Certified datasets in; reporting extracts out |
| Meridian | In | Risk exposures and risk-weighted asset inputs |
| Keystone | In | Liquidity and interest rate risk data |

## Data

Ledgerline holds consolidated financial results, regulatory return data and the supporting workings. Pre-release results are material non-public information and are classified **Confidential – Internal** with restricted access under the *Disclosure Policy*; returns follow the *Records Management and Retention Policy*.

## Support and change

Application Engineering supports the platform with the vendor. Finance owns the close calendar and the return templates. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Ledgerline Operations Runbook*.

## Resilience

Ledgerline is tier 2 because it is a calendar-driven platform: recovery matters most in the days before a filing deadline. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Ledgerline Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
