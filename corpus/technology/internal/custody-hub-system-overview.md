---
title: "Custody Hub System Overview"
id: "custody-hub-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Operations Centres"
version: "1.0"
effective: 2026-04-25
review: 2027-04-26
summary: "What Custody Hub does (securities operations), how it is built and run, and which systems it connects to."
systems: ["custody-hub", "private-cloud", "ballast", "galleon", "clearpoint"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["custody-hub-recovery-plan"]
related: ["custody-hub-runbook", "ballast-system-overview", "galleon-system-overview", "clearpoint-system-overview"]
---

# Custody Hub System Overview

## Purpose

Custody Hub is the shared securities custody platform for wealth and capital markets. It manages custody accounts, corporate actions and the settlement interfaces to the CDS and DTC depositories, and it keeps the positions that Ballast, Galleon and Clearpoint reconcile against. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner; accepts risk for the platform |
| Head of Securities Operations | Product and process rules for the business line |
| Head of Operations Centres | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Securities operations staff.
- Wealth operations and capital markets operations.
- Compliance staff.
- Finance staff for reconciliations.

## Architecture and hosting

Custody Hub is built in-house on **Drydock**. It manages custody accounts, corporate actions and interfaces with CDS and DTC for settlement. It receives instructions from Ballast and Galleon and exchanges data with Clearpoint.

Custody Hub is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Securities operations** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Ballast | Both | Settlement instructions and confirmations |
| Galleon | In | Settlement instructions |
| Clearpoint | Both | Trade and position data for capital markets |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Custody Hub holds positions and corporate action data. It is classified **Confidential – Client**.

## Support and change

Operations Centres (Securities Operations) with Application Engineering. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Custody Hub Operations Runbook*.

## Resilience

Custody Hub's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Custody Hub Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
