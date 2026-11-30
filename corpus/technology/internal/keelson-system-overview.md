---
title: "Keelson System Overview"
id: "keelson-system-overview"
division: "technology"
classification: "internal"
doc_type: "system-overview"
owner: "Head of Application Engineering"
version: "1.3"
effective: 2026-08-16
review: 2027-08-17
summary: "What Keelson does (core banking), how it is built and run, and which systems it connects to."
systems: ["keelson", "mainframe", "esb", "api-gateway", "tidewater", "pilot", "salvage", "anchor"]
products: ["personal-loan", "personal-loc", "overdraft-protection", "student-loc", "auto-loan"]
policies: ["bcm-standard", "change-mgmt-standard", "data-classification"]
refers_to: ["keelson-recovery-plan"]
related: ["keelson-runbook", "tidewater-system-overview", "pilot-system-overview", "salvage-system-overview", "anchor-system-overview"]
---

# Keelson System Overview

## Purpose

Keelson services the bank's consumer lending: personal loans, lines of credit and overdraft balances. It bills, receives payments, accrues interest and produces borrower statements. It was built in-house and has been extended for each new lending product since the 1990s. It is a **resilience tier 1** system, among the most critical in the bank.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Lending and Credit Products | Product and process rules for the business line |
| Head of Application Engineering | Technology owner; development, configuration and third-line support |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- Lending operations staff servicing personal loans, lines of credit and overdraft accounts.
- Contact-centre agents through Chorus and Lighthouse, who see balances, payment history and due dates.
- Collections staff in Salvage, who receive delinquency feeds from Keelson.
- Clients indirectly, through Gull, Shorefront, statements and Shoreline ATMs.

## Architecture and hosting

Keelson is a Juniper Bay application written in-house and run on the **Bedrock** mainframe in the two primary data centres, beside Tidewater and Mooring Servicing. Online servicing transactions run in real time during the day. Payment application, interest accrual, delinquency bucketing, statement production and the general-ledger extract run in the nightly batch. Channels reach Keelson through Slipway and Causeway rather than directly.

Keelson runs in the two primary data centres on the **Bedrock** mainframe environment, which is operated by Infrastructure and Cloud (see the *Bedrock System Overview*). It sits in the **Core banking** capability area of the enterprise application inventory.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tidewater | Both | Payment debits arrive from deposit accounts; disbursements and overdraft transfers post back to Tidewater |
| Pilot | Both | Credit limits and decisions in; account performance out for limit reviews |
| Salvage | Out | Daily delinquency feed and account status changes |
| Anchor | Out | Nightly general-ledger postings by product and branch |

Where a flow passes through the integration layer, it uses Slipway or Causeway; no channel connects directly to the platform's database.

## Data

Keelson holds borrower identity details, loan and line terms, balances, payment history, delinquency status and statement data. It is classified **Confidential – Client** under the *Data Classification and Handling Standard*. Access is by Helm role only and production data is never copied to test environments without masking.

## Support and change

Application Engineering (Retail Lending Platforms) provides second-line and third-line support and owns the code. The service desk in Deckhand takes first contact. Mainframe operations belongs to Infrastructure and Cloud. Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. Day-to-day operation, schedules and incident handling are in the *Keelson Operations Runbook*.

## Resilience

Keelson's recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Keelson Disaster Recovery and Resilience Plan*. Plans are held and exercised under the *Business Continuity and Disaster Recovery Standard*, and the platform is in scope of the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.
