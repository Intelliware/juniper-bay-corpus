---
title: "Brief System Overview"
id: legal-matters-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "1.8"
effective: 2026-03-23
review: 2027-03-23
summary: "What Brief, the legal matter management system, does, how it is hosted and what it connects to."
systems: [legal-matters, records, procure]
policies: [records-retention, data-classification, third-party-risk-policy, cloud-standard]
related: [records-system-overview, procure-system-overview, records-retention, board-portal-system-overview, audit-mgmt-system-overview]
---

# Brief System Overview

## Purpose

Brief is the legal department's matter management system. It records every legal matter the bank is involved in, including litigation, regulatory inquiries, transactions, advisory work and employment matters; tracks the lawyers and outside counsel assigned; records budgets, accruals and outside counsel invoices; and holds the contract repository with key terms, renewal dates and obligations. It is a **resilience tier 4** system.

## Business ownership

| Role | Responsibility |
|---|---|
| General Counsel | Business owner |
| Head of Legal Operations | Process owner; matter taxonomy and spend management |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

Lawyers and paralegals in Legal, contract owners in the business who view their contracts, Procurement for contract status and Finance for legal accruals. Access is restricted by matter: lawyers see matters they are assigned to, and privileged matters have a restricted team. A small number of administrators can see matter metadata but not privileged content.

## Architecture and hosting

Brief is a software-as-a-service application hosted by the vendor in Canada, using Helm for single sign-on. The matter module holds parties, status, key dates and fee arrangements; the document module links to documents stored in Archive Bay rather than holding them; the spend module reconciles outside counsel invoices against budgets; and the contract module extracts and tracks key terms. Application Engineering manages configuration and integrations.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Archive Bay | Both | Matter documents and legal hold notices |
| Provisioner | Both | Outside counsel engagement data and payments approval |

## Data

Brief holds privileged and confidential information. Matter descriptions are written to avoid unnecessary detail, and privileged material stays in Archive Bay with its restricted access. Data is classified under the *Data Classification and Handling Standard*. Contracts are retained in line with the *Records Management and Retention Policy*.

## Support and change

Releases follow the vendor's schedule. Changes to the taxonomy or the matter workflow are approved by the Head of Legal Operations. The vendor is managed under the *Third-Party Risk Management Policy*, and is recorded in Convoy.

## Resilience

Brief relies on the vendor's recovery arrangements, reviewed annually. As a tier 4 system it has no separate disaster recovery plan; during an outage, lawyers work from Archive Bay and email, and matter data is updated afterwards.
