---
title: "Sounding Line Disaster Recovery and Resilience Plan"
id: treasury-ops-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "2.4"
effective: 2026-09-01
review: 2027-09-01
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Sounding Line."
systems: [treasury-ops, lynx-gateway, keystone-alm, crestline, anchor, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [treasury-ops-system-overview, treasury-ops-runbook, lynx-gateway-recovery-plan, keystone-alm-recovery-plan, anchor-recovery-plan]
---

# Sounding Line Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how Sounding Line, the treasury management system, is recovered after a disruption. Sounding Line gives Treasury Operations the intraday view of the bank's Lynx settlement position and nostro balances, and is where funding trades are captured and settled. A prolonged outage would stop Treasury seeing its intraday liquidity position during the payments day. The plan is **confidential**; the *Sounding Line System Overview* and *Sounding Line Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 1 |
| Sounding Line RTO (recovery time objective) | 59 minutes |
| Sounding Line RPO (recovery point objective) | 21 seconds |

The RTO ends when Treasury Operations can see current Lynx and nostro positions and can book and release funding payments. The RPO is the largest window of position and payment-status events that may need to be re-read from Lynx Gateway and the account servicers' statements.

## Recovery design

Sounding Line is a vendor package on Drydock with an active database in the primary data centre and a synchronous replica at the secondary. Application servers at the secondary site are installed and kept idle. Position data is event-driven: after a failover, Sounding Line rebuilds the intraday position by re-reading the Lynx Gateway status messages since the last confirmed event and the intraday statements from each nostro agent. Payment release rights are held in a dual-control workflow, which survives failover because it is stored in the replicated database.

## Dependencies

- Lynx Gateway for settlement position and payment status
- SWIFT Gateway for nostro statements and funding messages
- Keystone, which consumes liquidity data
- Crestline, the source of funding and hedge trades
- Anchor for accounting entries
- Drydock and Tideline Network at the secondary data centre

## Recovery sequence

1. The incident manager declares a disaster and the Head of Treasury Operations activates the manual position process using Lynx Gateway screens and nostro agents' online views.
2. Infrastructure and Cloud promotes the replica and starts the application tier.
3. Application Engineering re-reads Lynx and statement messages to rebuild the intraday position.
4. Treasury Operations reconciles the rebuilt position to the manual position and to Lynx.
5. Funding payment release resumes under dual control; the Group Treasurer's office is informed.

## Last recovery test

- **Date:** 12 July 2026
- **Scope:** failover to the secondary site on a simulated payments day, with a rebuild of the intraday position.
- **Result:** recovery took 56 minutes, inside the objective (56 minutes against 59 minutes).
- **Observation:** the rebuilt position agreed with Lynx, but one nostro agent's statement connection needed a manual restart.

## Open gaps

1. One nostro agent's connection needs a manual restart after failover.
2. The manual position process document has not been updated after the Real-Time Rail account changes.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is planned for the second quarter of FY2027.
