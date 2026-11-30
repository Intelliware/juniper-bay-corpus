---
title: "Tax Desk System Overview"
id: tax-engine-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.3"
effective: 2026-04-20
review: 2027-04-20
summary: "What Tax Desk, the tax provisioning and information-return system, does, how it is hosted and what it connects to."
systems: [tax-engine, anchor, ballast, tidewater]
policies: [tax-risk-policy, accounting-policy-manual, data-classification, third-party-risk-policy]
related: [anchor-system-overview, ballast-system-overview, tidewater-system-overview, tax-risk-policy, ledgerline-system-overview]
---

# Tax Desk System Overview

## Purpose

Tax Desk is the system that the Tax unit in Finance uses for three jobs: calculating the group's current and deferred income tax provisions, determining sales tax on the bank's fees and purchases, and producing information returns and slips for clients and tax authorities: T5, NR4 and the FATCA and CRS reports. It also supports the Tax unit's calendar of filings and payments. It supports the *Tax Risk Management Policy* and the group's financial reporting under the *Accounting Policy Manual*. It is a **resilience tier 3** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Chief Financial Officer | Business owner |
| Head of Tax | Process owner; filing calendar and positions |
| Head of Financial Reporting | Consumer of the provision calculation |
| Head of Application Engineering | Technology owner and vendor manager |

## Users

Tax analysts and managers, Financial Reporting, the wealth and retail tax slip operations teams, and Internal Audit (read-only). Access is controlled through Helm with segregation of preparer and reviewer roles.

## Architecture and hosting

Tax Desk is a vendor package, hosted by the vendor in Canada. Provisioning, indirect tax and information return modules share a tax rules library that the vendor updates for legislative changes and Juniper Bay's Tax unit validates before use. Application Engineering manages interfaces and security; the vendor runs the hosting environment and applies updates in agreed windows.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Anchor | Both | Trial balance and transaction data in; tax journal entries out |
| Ballast | In | Brokerage account income, dispositions and slip data for wealth clients |
| Tidewater | In | Deposit interest and registered account data for slips |

Slip files are sent to the tax authority through the vendor's filing service, and client copies are produced through the statement and mail channels.

## Data

Tax Desk holds client tax identifiers and income details, which are **Confidential – Client** and are protected under the *Enterprise Privacy Policy*. Tax identifiers are masked in extracts. Records are retained for the minimum period required by tax law and by the *Records Management and Retention Policy*.

## Support and change

Annual and mid-year legislative updates are the main release drivers. Changes to filing logic are tested against prior-year data by Tax before the Change Advisory Board approves them. The vendor is managed under the *Third-Party Risk Management Policy*.

## Resilience

Because the critical periods are filing deadlines rather than daily operations, the Tax unit controls its calendar and Technology Resilience confirms the vendor's recovery commitments before each filing season. It has no separate Juniper Bay disaster recovery plan.
