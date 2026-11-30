---
title: "Vaultline System Overview"
id: "vaultline-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Operations Centres"
version: "2.1"
effective: 2026-04-21
review: 2027-04-22
summary: "What Vaultline does (branch), how it is built and run, and which systems it connects to."
systems: ["vaultline", "private-cloud", "teller-one", "atm-fleet", "anchor"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["vaultline-recovery-plan"]
related: ["vaultline-runbook", "teller-one-system-overview", "atm-fleet-system-overview", "anchor-system-overview"]
---

# Vaultline System Overview

## Purpose

Vaultline manages cash for branches and ATMs: cash orders, vault balances, cash-centre logistics and reconciliation of what was ordered, delivered and counted. It is a **resilience tier 2** system: important, with a longer tolerance for outage than tier 1.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Cash Operations | Product and process rules for the business line |
| Head of Operations Centres | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Cash centre operations staff.
- Branch managers and branch operations, who place cash orders.
- ATM replenishment planners.
- Finance staff who reconcile cash balances.

## Architecture and hosting

Vaultline is built in-house on **Drydock**. It receives branch cash positions from Teller One and ATM cash levels from Shoreline ATM, calculates replenishment needs, sends orders to the cash centres and reconciles ordered, delivered and counted amounts. It is run by the Operations Centres, which own the cash processes.

Vaultline is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Branch** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Teller One | In | Branch cash positions at day end; orders back to branches |
| Shoreline ATM | Both | ATM cash levels in; replenishment schedules out |
| Anchor | Out | Cash movement postings |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Vaultline holds cash balances, order and delivery records and carrier schedules. It holds no client personal information and is classified **Internal**, though vault and schedule details are treated as sensitive under the *Physical Security Standard*.

## Support and change

Application Engineering (Operations Platforms) supports the code; Cash Operations owns the process. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Vaultline Operations Runbook*.

## Resilience

Vaultline's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Vaultline Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
