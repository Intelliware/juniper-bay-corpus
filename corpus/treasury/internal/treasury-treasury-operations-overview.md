---
title: "Treasury Operations: Unit Overview"
id: treasury-treasury-operations-overview
division: treasury
classification: internal
doc_type: unit-overview
owner: "Head of Treasury Operations"
version: "2.0"
effective: 2026-03-01
review: 2027-03-01
summary: "What Treasury Operations does, how it is organized and what it depends on."
systems: [treasury-ops, keystone-alm, lynx-gateway, rtr-gateway, swift-gateway, collateral-mgmt]
policies: [liquidity-risk-policy, bcm-standard]
related: [treasury-operating-model, treasury-treasury-operations-procedure, treasury-liquidity-management-overview, intraday-liquidity-monitoring-charter, collateral-optimization-charter]
---

# Treasury Operations: Unit Overview

## Role

Treasury Operations is the unit that carries out the group's treasury transactions and keeps the records, cash positions and collateral movements accurate. It sits between the decision-makers in Corporate Treasury and the payment and settlement systems, and it is the front line for intraday liquidity.

## What the unit does

1. **Confirms and settles** funding, hedging and liquid asset transactions with counterparties and custodians.
2. **Manages cash positions** across currencies and correspondent accounts, funding the settlement accounts used for Lynx, the Real-Time Rail and card settlement.
3. **Monitors intraday liquidity** and alerts Liquidity Management at the early-warning level.
4. **Operates collateral.** It moves collateral to the central bank, clearing houses and counterparties, working with the collateral team in Margin Call.
5. **Reconciles** treasury positions to custody, nostro and ledger records.
6. **Supports regulatory reporting** with transactional data for liquidity and funding reports.

## Organization

The Head of Treasury Operations leads Settlements, Cash and Nostro Management, Collateral Operations and a duty management desk that covers the business day. The unit is the largest in Corporate Treasury by headcount and works two shifts to cover Asian and European market overlaps with Toronto.

## Systems

Sounding Line is the system of record for cash and settlement. It connects to the Lynx Gateway, the RTR Gateway and the SWIFT Gateway for payment messages, and to Keystone for position data.

## Limits

Intraday limits, early-warning levels and collateral minimums are held in the confidential *Liquidity and Funding Risk Policy: Limits and Delegated Authorities Schedule*. The duty manager's procedures are in the *Treasury Operations: Operating Procedure*.

## Resilience

Sounding Line is a resilience tier 1 system, supported by the *Business Continuity and Disaster Recovery Standard*. The unit exercises its manual fallback every quarter.

## Change in progress

The unit is involved in *Intraday Liquidity Monitoring: Programme Charter* and *Collateral Optimization: Programme Charter*, and is adding automated settlement matching to raise its straight-through processing rate.
