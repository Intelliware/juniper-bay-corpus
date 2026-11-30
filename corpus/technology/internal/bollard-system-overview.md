---
title: "Bollard System Overview"
id: "bollard-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "2.3"
effective: 2026-07-27
review: 2027-07-28
summary: "What Bollard does (commercial lending), how it is built and run, and which systems it connects to."
systems: ["bollard", "private-cloud", "fathom", "anchor", "current", "crestline"]
products: ["commercial-term-loan", "operating-line", "cre-lending"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["bollard-recovery-plan"]
related: ["bollard-runbook", "fathom-system-overview", "anchor-system-overview", "current-system-overview", "crestline-system-overview"]
---

# Bollard System Overview

## Purpose

Bollard services commercial and syndicated loans after approval: drawdowns, interest and fee billing, agency functions and covenant monitoring. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Business and Commercial Banking | Business owner; accepts risk for the platform |
| Head of Commercial Credit Operations | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Loan servicing staff in Commercial Credit Operations.
- Agency desk teams for syndicated loans.
- Relationship managers, who see exposure and drawdown data.
- Finance staff for accounting reconciliations.

## Architecture and hosting

Bollard is a vendor package on **Drydock**. It receives approved facilities from Fathom, processes drawdowns, rate resets, interest and fee billing, and manages agency notices for syndicated loans. Payment instructions go to Current for settlement. Covenant tests are scheduled and tracked.

Bollard is hosted on **Drydock**, the private cloud in the two primary data centres, operated by Infrastructure and Cloud (see the *Drydock System Overview*). It sits in the **Commercial lending** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Fathom | In | Approved facilities and covenants |
| Anchor | Out | Daily accounting postings |
| Current | Both | Funding and repayment instructions |
| Crestline | Both | Rates and hedges for loans with linked derivatives |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Bollard holds borrower facility terms, balances, drawdown history and agency records. It is classified **Confidential – Client**.

## Support and change

Application Engineering (Commercial Lending Platforms) with vendor support. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Bollard Operations Runbook*.

## Resilience

Bollard's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Bollard Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
