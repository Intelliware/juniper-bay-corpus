---
title: "Clearpoint System Overview"
id: clearpoint-system-overview
division: technology
classification: "internal"
doc_type: system-overview
owner: "Head of Operations Centres"
version: "2.6"
effective: 2026-04-13
review: 2027-04-13
summary: "What Clearpoint, the capital markets post-trade platform, does, how it is built and what it connects to."
systems: [clearpoint, crestline, equities-oms, custody-hub, swift-gateway, anchor, collateral-mgmt, private-cloud]
policies: [bcm-standard, change-mgmt-standard, data-classification]
refers_to: [clearpoint-recovery-plan]
related: [clearpoint-runbook, crestline-system-overview, equities-oms-system-overview, custody-hub-system-overview, swift-gateway-system-overview]
---

# Clearpoint System Overview

## Purpose

Clearpoint is the post-trade processing platform for Juniper Bay Securities Inc. and Juniper Bay Securities USA LLC. After a trade is done in Crestline or Spinnaker, Clearpoint generates and matches confirmations, sends settlement instructions to clearing and settlement systems and custodians, tracks fails, and reconciles positions and cash against the custodians' records. It is a **resilience tier 1** system because settlement failures create financial and regulatory exposure quickly.

## Business ownership

| Role | Responsibility |
|---|---|
| Group Head, Capital Markets | Business owner |
| Head of Capital Markets Middle Office | Process owner for confirmations and breaks |
| Head of Operations Centres | Operates the platform and the securities operations teams |
| Head of Application Engineering | Technology support and change |

The system sits in the Operations Centres area of Technology and Operations, which is why the *Clearpoint Operations Runbook* is owned by the Head of Operations Centres.

## Users

Securities Operations settlement and reconciliation teams, Capital Markets Middle Office, Prime Services and Securities Lending operations, and Finance product control for cash breaks. Access is through Helm with maker-checker roles for instruction amendments.

## Architecture and hosting

Clearpoint is a licensed vendor package on the **Drydock** private cloud. It has a trade intake layer, a confirmation and affirmation engine, a settlement instruction generator, a reconciliation engine and a work-queue front end. Messages go in and out through **SWIFT Gateway** and, for custody positions, through **Custody Hub**. Intake from the trading platforms is event-driven through **Slipway**.

## Interfaces

| System | Direction | What flows |
|---|---|---|
| Crestline | In | Derivative and FX confirmations, settlement dates, standing instructions |
| Spinnaker | In | Equity executions and allocations |
| Custody Hub | Both | Custody instructions, positions and cash |
| SWIFT Gateway | Both | Settlement and confirmation messages |
| Anchor | Out | Cash and settlement accounting entries |
| Margin Call | Both | Margin and collateral movement instructions |

## Data

Clearpoint holds trade, counterparty and account data, and settlement standing instructions. Standing instructions are changed only under dual control and are classified under the *Data Classification and Handling Standard*.

## Support and change

Changes follow the *Technology Change Management Standard*. Vendor upgrades are timed away from month-end and from the dates when settlement cycles change. Daily routine and incident handling are in the *Clearpoint Operations Runbook*.

## Resilience

Recovery objectives, failover design and results of the latest exercise are set out in the confidential *Clearpoint Disaster Recovery and Resilience Plan*.
