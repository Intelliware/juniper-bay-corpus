---
title: "Keystone System Overview"
id: keystone-alm-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Application Engineering"
version: "2.0"
effective: 2026-05-04
review: 2027-05-04
summary: "What Keystone, the asset-liability management platform, does, how it is built and what it connects to."
systems: [keystone-alm, tributary, ledgerline, anchor, collateral-mgmt, treasury-ops, private-cloud]
policies: [liquidity-risk-policy, irrbb-policy, ftp-policy, bcm-standard]
refers_to: [keystone-alm-recovery-plan]
related: [keystone-alm-runbook, treasury-ops-system-overview, capital-calc-system-overview, tributary-system-overview, ledgerline-system-overview]
---

# Keystone System Overview

## Purpose

Keystone is Corporate Treasury's asset-liability management platform. It measures the bank's interest rate risk in the banking book, calculates economic value of equity (EVE) and net interest income (NII) sensitivities, produces the Liquidity Coverage Ratio, Net Stable Funding Ratio and net cumulative cash flow, projects cash flows for the balance sheet and builds the funds transfer pricing (FTP) curves that business lines are charged. It implements the measurement requirements of the *Interest Rate Risk in the Banking Book Policy*, the *Liquidity and Funding Risk Policy* and the *Funds Transfer Pricing Policy*.

It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Treasurer | Business owner |
| Head of Asset-Liability Management | IRRBB methodology and behavioural assumptions |
| Head of Liquidity Management | Liquidity metrics and contingency |
| Head of Funds Transfer Pricing | FTP curves and charges |
| Head of Application Engineering | Technology owner |

## Architecture and hosting

Keystone is a licensed vendor package on **Drydock**. A data staging area loads extracts from the source systems through **Tributary**; a cash flow engine projects contractual and behavioural flows by product; a calculation layer produces IRRBB, liquidity and FTP outputs; and a reporting layer publishes to Treasury users and downstream systems. Behavioural assumptions (non-maturity deposit run-off, prepayment) are governed by the *Asset-Liability Committee (ALCO)* and are not stated in this document.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Tributary | Both | Balance and product extracts in; results out |
| Ledgerline | Out | Liquidity and IRRBB metrics for regulatory returns |
| Anchor | In | Ledger balances for reconciliation |
| Margin Call | In | Collateral encumbrance |
| Sounding Line | Both | Intraday positions in; liquidity forecasts out |

## Users

Asset-Liability Management, Liquidity Management, Funds Transfer Pricing, Financial Planning and Analysis, and Liquidity and IRRBB Oversight in Risk Management.

## Data

The system holds the bank's balance sheet detail and liquidity position. Results are confidential and the regulatory limits are held in Treasury's confidential policy documents, not here. Access is restricted under the *Access Control Standard*.

## Support and change

Changes follow the *Technology Change Management Standard*. Changes to behavioural models also go through the Model Risk Committee. Routine operation is in the *Keystone Operations Runbook*.

## Resilience

Recovery objectives and results are in the confidential *Keystone Disaster Recovery and Resilience Plan*.
