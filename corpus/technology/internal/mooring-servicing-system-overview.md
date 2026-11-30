---
title: "Mooring Servicing System Overview"
id: "mooring-servicing-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.4"
effective: 2026-04-19
review: 2027-04-20
summary: "What Mooring Servicing does (mortgage), how it is built and run, and which systems it connects to."
systems: ["mooring-servicing", "mainframe", "esb", "bayline", "tidewater", "anchor", "salvage"]
products: ["fixed-mortgage", "variable-mortgage", "home-equity-line"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["mooring-servicing-recovery-plan"]
related: ["mooring-servicing-runbook", "bayline-system-overview", "tidewater-system-overview", "anchor-system-overview", "salvage-system-overview"]
---

# Mooring Servicing System Overview

## Purpose

Mooring Servicing services the bank's mortgage book after funding: scheduled and prepaid payments, renewals, property-tax collection and remittance, and default management hand-offs. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Mortgage Operations | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Mortgage servicing teams in the Operations Centres.
- Contact-centre agents through Chorus who answer mortgage payment questions.
- Default management staff, who use Salvage for collections workflow.
- Clients through statements and the Gull and Shorefront mortgage views.

## Architecture and hosting

Mooring Servicing is a licensed vendor package on the **Bedrock** mainframe. During the day it handles payment inquiries, prepayment and renewal transactions. In the nightly batch it applies payments, accrues interest, produces renewal offers and extracts property-tax remittances.

Mooring Servicing runs in the two primary data centres on the **Bedrock** mainframe environment, which is operated by Infrastructure and Cloud (see the *Bedrock System Overview*). It sits in the **Mortgage** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Bayline | In | Funded mortgages and HELOC components arrive from origination |
| Tidewater | In | Payment debits from the client's deposit account |
| Anchor | Out | Nightly general-ledger postings |
| Salvage | Out | Delinquency and default status feed |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

It holds mortgage terms, balances, payment history, property tax accounts and arrears details. It is classified **Confidential – Client**. Retention follows the *Records Management and Retention Policy*.

## Support and change

Application Engineering (Mortgage Platforms) with vendor support. Mainframe operations are provided by Infrastructure and Cloud. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Mooring Servicing Operations Runbook*.

## Resilience

Mooring Servicing's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Mooring Servicing Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
