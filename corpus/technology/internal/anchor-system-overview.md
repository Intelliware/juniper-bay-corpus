---
title: "Anchor System Overview"
id: anchor-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "3.2"
effective: 2026-03-21
review: 2027-03-21
summary: "What Anchor does, how it serves as the general ledger and sub-ledger hub and which systems post to it."
systems: [anchor, tidewater, keelson, cardinal, current, ballast, ledgerline, procure]
policies: [bcm-standard, change-mgmt-standard, data-classification, accounting-policy-manual, disclosure-policy, records-retention]
refers_to: [anchor-recovery-plan]
related: [anchor-runbook, anchor-recovery-plan, tidewater-system-overview, keelson-system-overview, cardinal-system-overview]
---

# Anchor System Overview

## Purpose

Anchor is the bank's general ledger and sub-ledger accounting hub. It receives postings from every core system, applies the chart of accounts and accounting rules, maintains the book of record for financial statements and feeds financial close and regulatory reporting. If it is unavailable, postings queue at the source systems and the daily and month-end close is delayed. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Financial Officer | Business owner; accepts risk for the platform |
| Head of Financial Reporting | Chart of accounts, accounting rules and close calendar |
| Head of Application Engineering | Technology owner and third-line support |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs Drydock, the platform it is hosted on |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **General Accounting and Financial Reporting** who run the close and review balances.
- **Finance Operations** who resolve posting errors and reconciliations.
- **Regulatory Reporting** who source data from the ledger.
- **Internal Audit and the external auditors**, who test controls.

## Architecture and hosting

Anchor is a licensed vendor package, hosted on the Drydock private cloud in the two primary data centres. Anchor is a vendor package on the Drydock private cloud. A posting interface receives files and events from source systems and validates them against the chart of accounts and accounting rules; a ledger engine applies postings, runs allocations and revaluation; a reconciliation layer matches sub-ledger totals to source system control totals; and a reporting layer feeds financial close in Ledgerline.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tidewater | In | Nightly deposit postings by product and branch |
| Keelson | In | Consumer lending postings |
| Cardinal | In | Credit card postings and settlement |
| Current | In | Payment settlement and rail postings |
| Ballast | In | Treasury and trade postings |
| Ledgerline | Out | Ledger balances and journals for financial close and regulatory reporting |
| Provisioner | In | Procurement and payables postings |

## Data

Anchor holds journal entries, balances by entity, account and cost centre and the audit trail of every posting. The data is classified **Confidential – Internal**. Financial records are retained under the *Records Management and Retention Policy* and are in scope of the disclosure controls under the *Disclosure Policy*.

## Support and change

Application Engineering supports the platform with the vendor as third line. Finance owns the accounting rules and the close process. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedule and incident handling are in the *Anchor Operations Runbook*.

## Resilience

Anchor is a tier 1 system because the bank can't close a day or confirm its books without it, though it can queue postings for a short time without affecting clients. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Anchor Disaster Recovery and Resilience Plan*, held under the *Business Continuity and Disaster Recovery Standard*.
