---
title: "Fathom System Overview"
id: "fathom-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-09-12
review: 2027-09-13
summary: "What Fathom does (commercial lending), how it is built and run, and which systems it connects to."
systems: ["fathom", "private-cloud", "sextant", "bollard", "riskrate", "lighthouse", "anchor"]
products: ["commercial-term-loan", "operating-line", "cre-lending", "agri-lending"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["fathom-recovery-plan"]
related: ["fathom-runbook", "sextant-system-overview", "bollard-system-overview", "riskrate-system-overview", "lighthouse-system-overview"]
---

# Fathom System Overview

## Purpose

Fathom is the commercial loan origination and adjudication platform: credit applications, risk rating requests, approval workflow, covenant set-up and handoff to Bollard. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Business and Commercial Banking | Business owner; accepts risk for the platform |
| Head of Commercial Credit Operations | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Commercial relationship managers and credit analysts.
- Credit adjudicators and approvers.
- Commercial credit operations staff.
- Risk staff who review ratings.

## Architecture and hosting

Fathom is a vendor package on **Drydock**. It manages the credit application workflow: financial spreading, rating requests, adjudication, approvals by delegated authority and covenant set-up. Approved facilities are passed to Bollard for booking and servicing.

Fathom is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Commercial lending** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Sextant | Both | Security and collateral details |
| Bollard | Out | Approved facilities for booking |
| RiskRate | Both | Rating requests and results |
| Lighthouse | Both | Client context and pipeline |
| Anchor | Out | Commitment and fee accounting |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Fathom holds borrower financials, ratings, credit memos and approvals. It is classified **Confidential – Client**. Approval authorities are set in the *Wholesale Credit Policy* schedules and not in this document.

## Support and change

Application Engineering (Commercial Lending Platforms) with vendor support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Fathom Operations Runbook*.

## Resilience

Fathom's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Fathom Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
