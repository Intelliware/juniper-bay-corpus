---
title: "Margin Call System Overview"
id: collateral-mgmt-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Operations Centres"
version: "1.9"
effective: 2026-05-25
review: 2027-05-25
summary: "What Margin Call, the collateral management and margining system, does, how it is built and what it connects to."
systems: [collateral-mgmt, crestline, clearpoint, keystone-alm, swift-gateway, private-cloud]
policies: [bcm-standard, change-mgmt-standard, market-risk-policy]
refers_to: [collateral-mgmt-recovery-plan]
related: [collateral-mgmt-runbook, crestline-system-overview, clearpoint-system-overview, keystone-alm-system-overview, meridian-risk-system-overview]
---

# Margin Call System Overview

## Purpose

Margin Call manages collateral for Juniper Bay's over-the-counter derivatives, repo and securities lending. It reads exposures from Crestline, applies the terms of each credit support annex and master agreement, calculates what margin is owed or due, issues and receives margin calls, manages disputes and instructs the movement of cash and securities collateral. It also supports initial margin for cleared and uncleared derivatives. It is a **resilience tier 2** system.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner |
| Head of Capital Markets Middle Office | Collateral policy and dispute management |
| Head of Operations Centres | Runs the collateral operations team and the platform |
| Head of Application Engineering | Technology support |
| Head of Counterparty Credit Risk (Risk Management) | Consumer of exposure and collateral data |

## Architecture and hosting

Margin Call is a licensed vendor package hosted on **Drydock**. It has an agreement repository holding credit support terms (thresholds, minimum transfer amounts, eligible collateral and haircuts), a margin calculation engine run several times a day, a dispute workflow and a messaging layer that talks to counterparties through **SWIFT Gateway** and by structured email. Agreement terms are keyed by the collateral team under dual control and are not reproduced in this document.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crestline | In | Trade exposures and mark-to-market values |
| Clearpoint | Out | Collateral movement instructions for settlement |
| Keystone | Out | Encumbered and received collateral, for liquidity metrics |
| SWIFT Gateway | Both | Margin call and response messages |
| Meridian | Out | Collateral held, for counterparty exposure |

## Users

Collateral analysts, Middle Office, Securities Financing and Prime Services staff, Treasury Operations (for encumbrance) and Counterparty Credit Risk.

## Data

The system holds counterparty agreements and exposures, which are **Confidential – Client** under the *Data Classification and Handling Standard*. Margin dispute history is retained under the *Records Management and Retention Policy*.

## Support and change

Changes follow the *Technology Change Management Standard*. Regulatory changes to margin rules are delivered as scheduled projects by Application Engineering with Middle Office as the acceptance owner. Daily operation is covered in the *Margin Call Operations Runbook*.

## Resilience

Recovery objectives, the recovery design and results of the last test are set out in the confidential *Margin Call Disaster Recovery and Resilience Plan*.
