---
title: "ACSS Gateway System Overview"
id: acss-gateway-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-04-09
review: 2027-04-09
summary: "What ACSS Gateway does, how it exchanges EFT and cheque items with Payments Canada's batch clearing system and what depends on it."
systems: [acss-gateway, current, tidewater, image-clearing]
products: [eft, cash-management, bill-payments]
policies: [bcm-standard, change-mgmt-standard, data-classification, payments-risk-policy]
refers_to: [acss-gateway-recovery-plan]
related: [acss-gateway-runbook, acss-gateway-recovery-plan, current-system-overview, tidewater-system-overview, image-clearing-system-overview]
---

# ACSS Gateway System Overview

## Purpose

ACSS Gateway exchanges EFT and cheque item files with Payments Canada's Automated Clearing Settlement System. It builds and sends the bank's outgoing files for pre-authorized debits, direct deposits and cheque items, receives the incoming files, and reconciles the exchange against settlement. If it is unavailable, payroll deposits, pre-authorized debits and cheque clearing stop for the day. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| President, Juniper Bay Payments | Business owner; accepts risk for the platform |
| Head of EFT and Clearing | Product rules, return handling and file-exchange schedule |
| Head of Payments Operations | Exchange monitoring, exceptions and returns |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the hosting platform and its capacity |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **EFT and Clearing staff** who monitor file exchanges and returns.
- **Payments Operations** during the settlement window.
- **Cheque Image Exchange operators** who rely on item data for cheque clearing.

## Architecture and hosting

ACSS Gateway is built and maintained in-house, hosted on-premises in the two primary data centres. ACSS Gateway is built in-house and runs on two on-premises servers per data centre. A file transfer tier handles the secured connection to Payments Canada, a validation tier checks file structure and control totals, and a batch engine splits incoming files into items for Current and Tidewater. Outgoing files are assembled from Current's EFT queue and cheque items from the image clearing platform, and each is stamped with a control total that is compared with the settlement confirmation.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Current | Both | Outgoing EFT items; incoming EFT items, returns and settlement totals |
| Tidewater | Both | Debit and credit postings for incoming items; return data |
| Cheque Image Exchange | Both | Outgoing cheque item data and images; incoming item data for the Cheque Image Exchange |

## Data

The gateway holds batch files, item data, control totals and return reasons. Files contain account numbers and amounts and are classified **Confidential – Client**. Files are encrypted at rest and retained under the *Records Management and Retention Policy*.

## Support and change

Application Engineering provides support. Payments Canada's clearing desk is the external escalation point for file or settlement problems. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *ACSS Gateway Operations Runbook*.

## Resilience

ACSS work is concentrated in tight daily windows, so its resilience design is built around not missing the day's exchange deadlines. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *ACSS Gateway Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
