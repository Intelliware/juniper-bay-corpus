---
title: "Regulatory Reporting: Unit Overview"
id: finance-regulatory-reporting-overview
division: finance
classification: internal
doc_type: unit-overview
owner: "Head of Regulatory Reporting"
version: "2.2"
effective: 2026-02-23
review: 2027-02-23
summary: "What the Regulatory Reporting unit does: mandate, services, teams, processes, systems, service levels and contacts."
systems: [ledgerline, anchor, tributary, capital-calc, keystone-alm]
policies: [regulatory-compliance-mgmt, data-governance-policy]
related: [finance-regulatory-reporting-procedure, treasury-capital-management-procedure, osfi-car-compliance-mapping, finance-operating-model, ni-52-109-compliance-mapping]
---

# Regulatory Reporting: Unit Overview

## Mandate

Regulatory Reporting prepares, reviews and files the periodic returns that Juniper Bay Bank and its regulated entities owe to OSFI and to other authorities such as the Bank of Canada, CDIC and the Financial Consumer Agency of Canada. It owns the filing calendar, the interpretation of return instructions into data requirements and the controls that make a filed number match the books. It is a first-line unit; the second line is Compliance's regulatory compliance management and Risk Management's oversight of the relevant risk types.

## Services

| Service | Description |
|---|---|
| Regulatory filing calendar | A single calendar of returns, owners, due dates and sign-offs, reviewed monthly with Compliance |
| Capital and leverage returns | Prepared from Plimsoll outputs and reconciled to Anchor; see the *Capital Management: Operating Procedure* for the Treasury side |
| Liquidity and funding returns | Liquidity coverage, net stable funding and net cumulative cash flow data, using Keystone |
| Balance sheet and statistical returns | Monthly and quarterly balance sheet, deposit and loan data, including CDIC data requirements |
| Regulatory change management | Interpreting new or amended return templates and making system changes |
| Regulator liaison | The point of contact for questions on returns, resubmissions and data requests |

## Teams

- **Capital and Leverage Reporting**, working with Capital Calculation and Reporting in Treasury.
- **Liquidity and Funding Reporting**.
- **Balance Sheet and Statistical Reporting.**
- **Regulatory Data and Controls:** owns the data lineage from source systems to return fields, return-level reconciliations and the resubmission log.
- **Regulatory Change:** impact assessments and delivery with Application Engineering.

## Key processes

The core process is *OSFI Return Preparation, Review and Filing: Operating Procedure*. Supporting processes include change management for new templates, a monthly review of source-system changes that may affect returns, and the handling of resubmissions. The unit reports resubmissions to the Disclosure Committee quarterly.

## Systems

Ledgerline is the main system of record for reporting, bringing together Anchor balances, Keystone liquidity measures, Plimsoll capital figures and Meridian risk data. Tributary supplies governed datasets and lineage. Return submissions to the regulator use the regulator's secure portal, accessed with Helm-controlled credentials.

## Service levels

| Service | Target |
|---|---|
| Returns filed by the regulator's due date | Every return, every period |
| Reconciliation of each return to the ledger | Complete before first-level review |
| New template impact assessment | Within ten business days of publication |
| Resubmission decision | Within one business day of an error being found |

## Contacts

For return questions, contact the relevant reporting team lead. For a suspected error in a filed return, call the Head of Regulatory Reporting immediately; do not wait for the next business day. Regulator contact is made only by Regulatory Reporting, with Compliance informed.
