---
title: "Sounding Line System Overview"
id: treasury-ops-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.8"
effective: 2026-05-04
review: 2027-05-04
summary: "What Sounding Line, the treasury management system, does, how it is built and what it connects to."
systems: [treasury-ops, lynx-gateway, keystone-alm, crestline, anchor, swift-gateway, private-cloud]
policies: [liquidity-risk-policy, bcm-standard, change-mgmt-standard, signing-authorities]
refers_to: [treasury-ops-recovery-plan]
related: [treasury-ops-runbook, lynx-gateway-system-overview, keystone-alm-system-overview, swift-gateway-system-overview, anchor-system-overview]
---

# Sounding Line System Overview

## Purpose

Sounding Line is the treasury management system used by Corporate Treasury and Treasury Operations to run the bank's intraday cash position. It tracks the bank's settlement position at Lynx during the day, monitors nostro and vostro balances across currencies, captures and settles funding trades (interbank deposits, repo funding, term funding), and forecasts the end-of-day position so Treasury can top up or invest. It is a **resilience tier 1** system because a loss of intraday visibility can lead to settlement failures and to a breach of liquidity limits.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Treasurer | Business owner |
| Head of Treasury Operations | Process owner and primary user |
| Head of Liquidity Management | Uses intraday forecasts and limits |
| Head of Application Engineering | Technology owner |

## Architecture and hosting

Sounding Line is a licensed vendor package on the **Drydock** private cloud. Its modules are a cash position engine, a nostro management module that reconciles statements to the books, a deal capture and settlement module for funding trades, and a forecasting module that combines scheduled flows with actual payments. Real-time inputs arrive through **Lynx Gateway** and **SWIFT Gateway**. Payment release uses a maker-checker workflow with limits set under the *Signing and Approval Authorities Policy*; the limit values are held in Treasury's confidential documents.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Lynx Gateway | In | Settlement position, payment status and queue information |
| SWIFT Gateway | Both | Nostro statements in; funding and transfer messages out |
| Keystone | Out | Intraday liquidity positions and funding cash flows |
| Crestline | In | Funding and hedge trades booked by the desks |
| Anchor | Out | Accounting entries for funding and interest |

## Users

Treasury Operations dealers and settlement staff, Liquidity Management, Wholesale Funding and Debt Investor Relations, and Finance for nostro reconciliation. The Payments division is a consumer of the Lynx position view.

## Data

The system holds the bank's cash positions and funding relationships, and is classified at the highest confidentiality tier for the group's liquidity information. Access is under the *Access Control Standard* and reviewed monthly.

## Support and change

Changes follow the *Technology Change Management Standard*. Treasury avoids changes in the last week of each month and ahead of the Lynx release calendar. Routine operation is in the *Sounding Line Operations Runbook*.

## Resilience

Recovery objectives and the latest exercise results are in the confidential *Sounding Line Disaster Recovery and Resilience Plan*.
