---
title: "Tidewater System Overview"
id: tidewater-system-overview
division: technology
classification: internal
doc_type: system-overview
owner: "Head of Application Engineering"
version: "4.1"
effective: 2026-03-02
review: 2027-03-02
summary: "What Tidewater, the core deposit and account platform, does, how it is built and run, and what it connects to."
systems: [tidewater, mainframe, anchor, lighthouse, current, pilot, ledgerline]
products: [everyday-chequing, premium-chequing, high-interest-savings, gic, registered-plans]
policies: [bcm-standard, change-mgmt-standard, data-classification]
refers_to: [tidewater-recovery-plan]
related: [tidewater-runbook, mainframe-system-overview, anchor-system-overview, mainframe-modernization-charter]
---

# Tidewater System Overview

## Purpose

Tidewater is Juniper Bay Bank's core deposit and account platform. It is the system of record for every personal and business deposit account: chequing, savings, US dollar accounts, guaranteed investment certificates (GICs) and the deposit side of registered plans (RRSP, TFSA, RESP, RRIF and FHSA). It holds balances, calculates and posts interest, applies account fees and produces the transaction history that every channel displays.

If Tidewater is unavailable, clients can't see accurate balances, branch tellers can't post cash transactions and the payments hub can't confirm funds. It is a **resilience tier 1** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Personal Banking | Business owner; accepts risk for the platform |
| Head of Everyday Banking and Deposits | Product rules: fees, interest tiers, account types |
| Head of Application Engineering | Technology owner; development and third-line support |
| Head of Infrastructure and Cloud | Runs the Bedrock mainframe environment Tidewater runs on |
| Head of IT Service Management | Incident, problem and change processes |

## Users

- **Branch staff** through Teller One, for cash, account opening and service requests.
- **Contact-centre agents** through Chorus and the Lighthouse client view.
- **Clients** indirectly, through the Gull mobile app, Shorefront online banking and Shoreline ATMs.
- **Operations centres** for account maintenance, dormant accounts and estate processing.

## Architecture and hosting

Tidewater is a licensed vendor package, heavily configured, running on the **Bedrock** mainframe in the two primary data centres. Online transactions are processed in real time; interest accrual, fee assessment, statement generation and general-ledger extracts run in the nightly batch.

Channels don't call Tidewater directly. Requests flow through the **Causeway** API gateway and the **Slipway** enterprise service bus, which translate modern API calls into mainframe transactions and publish balance-change events for downstream systems.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Anchor (general ledger) | Out | Nightly GL postings by product and branch |
| Lighthouse (CRM) | Out | Account summaries for the client 360 view |
| Current (payments hub) | Both | Funds checks, debits and credits for wires, EFT, Lynx and the Real-Time Rail |
| Pilot (credit decisioning) | Out | Deposit history used in credit decisions |
| Ledgerline (reporting) | Out | Deposit balances for regulatory returns and CDIC data requirements |
| Teller One, Shoreline ATM | Both | Branch and ATM transactions |

## Data

Tidewater holds personal information and account data classified **Confidential – Client** under the *Data Classification and Handling Standard*. Access is granted through Helm role-based access only, and privileged mainframe access is checked out per session.

## Support and change

Production changes go through the Change Advisory Board under the *Technology Change Management Standard*. The standing change window is Sunday early morning, Eastern time. Day-to-day operation, batch schedule and incident handling are in the *Tidewater Operations Runbook*.

## Resilience

Tidewater replicates between the two primary data centres. Its recovery objectives, failover design and the results of the last recovery test are set out in the confidential *Tidewater Disaster Recovery and Resilience Plan*. The *Mainframe Modernization* programme is assessing how deposit processing moves off the mainframe over the next five years; Tidewater stays the system of record until then.
