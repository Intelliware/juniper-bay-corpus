---
title: "Undertow System Overview"
id: undertow-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-04-12
review: 2027-04-12
summary: "What Undertow does, how it monitors transactions for money laundering and which systems it connects to."
systems: [undertow, tidewater, current, ballast, breakwater, kyc-hub]
products: [business-chequing, international-wire, everyday-chequing]
policies: [bcm-standard, change-mgmt-standard, data-classification, aml-atf-policy, kyc-standard, privacy-policy]
refers_to: [undertow-recovery-plan]
related: [undertow-runbook, undertow-recovery-plan, tidewater-system-overview, current-system-overview, ballast-system-overview]
---

# Undertow System Overview

## Purpose

Undertow is the AML transaction monitoring and case management system. It applies scenarios to transactions across accounts and payments, creates alerts, supports investigation and case management and produces regulatory reports to FINTRAC: suspicious transaction reports, large cash transaction reports and electronic funds transfer reports. If it is unavailable, monitoring is delayed, and the bank must be able to show it caught up and met its reporting deadlines. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Anti-Money Laundering Officer | Business owner; accepts risk for the platform |
| Head of the Financial Intelligence Unit | Case management and reporting to FINTRAC |
| Head of Compliance Systems | Scenario and threshold changes |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Financial Intelligence Unit investigators** who work alerts and cases.
- **AML Leads** in each division.
- **Compliance Testing** who sample alerts and cases.
- **The AML/ATF Oversight Committee**, who receive monitoring and reporting metrics.

## Architecture and hosting

Undertow is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Undertow is a vendor package on the Drydock private cloud. A nightly engine reads transactions from Tidewater and Current, runs scenarios by customer segment and writes alerts; a case management tier supports investigation workflow; and a reporting tier builds and files FINTRAC reports through the regulator's secure channel. Client risk ratings are read from Mariner KYC and screening matches come from Breakwater.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tidewater | In | Daily account transactions and balances |
| Current | In | Payment transactions: wires, EFT, Lynx and real-time |
| Ballast | In | Trade and treasury transactions for monitoring |
| Breakwater | In | Sanctions matches for case enrichment |
| Mariner KYC | Both | Client risk ratings and beneficial ownership in; alert outcomes and case flags back |

## Data

Undertow holds transaction histories, alerts, investigation notes and filed reports. Cases and reports are among the most sensitive records the bank keeps and are classified **Confidential – Client**; access is strictly limited under the *Access Control Standard* to protect against tipping off. Records follow the *Records Management and Retention Policy*.

## Support and change

Application Engineering provides support with the vendor. Compliance Systems owns scenario changes and the AML/ATF Oversight Committee receives the monitoring effectiveness reports. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Undertow Operations Runbook*.

## Resilience

Undertow can recover more slowly than payments systems, but regulatory reporting deadlines mean that recovery must be quick enough to meet them. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Undertow Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
