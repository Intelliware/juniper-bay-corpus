---
title: "Margin Call Disaster Recovery and Resilience Plan"
id: collateral-mgmt-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Operations Centres"
version: "1.6"
effective: 2026-09-07
review: 2027-09-07
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Margin Call."
systems: [collateral-mgmt, crestline, clearpoint, keystone-alm, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [collateral-mgmt-system-overview, collateral-mgmt-runbook, clearpoint-recovery-plan, keystone-alm-recovery-plan, crestline-recovery-plan]
---

# Margin Call Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how Margin Call, the collateral management and margining system for derivatives and securities financing, is recovered after a disruption. Margin Call calculates and issues margin calls, tracks disputes and instructs collateral movements, so an outage can leave exposures uncollateralised and breach counterparty agreements. The plan is **confidential**; the *Margin Call System Overview* and *Margin Call Operations Runbook* are internal and refer here.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Margin Call RTO (recovery time objective) | 189 minutes |
| Margin Call RPO (recovery point objective) | 12 minutes |

The RTO ends when margin calculations are running and the collateral team can issue and receive calls. The RPO reflects the batch rhythm of exposure inputs from Crestline: exposure files inside the window are reloaded, not re-keyed.

## Recovery design

Margin Call is a vendor package on Drydock. The database is replicated asynchronously to the secondary data centre every few minutes, and application servers are kept as images at the secondary site. Failover restores the database to the last replicated state, starts the application tier and reloads exposure and valuation files. Margin call messages to counterparties are sent through SWIFT Gateway and by email, and the collateral team keeps a manual call template in its contingency pack.

## Dependencies

- Crestline for portfolio exposures and trade terms
- Clearpoint for collateral movement settlement
- Ticker (through Crestline) for valuations
- Keystone, which reads encumbrance data for liquidity metrics
- SWIFT Gateway and the counterparties' agreed contact channels
- Drydock and Tideline Network at the secondary site

## Recovery sequence

1. The incident manager declares a disaster after consulting the Head of Operations Centres.
2. The collateral team switches to the manual call process for time-critical counterparties.
3. Infrastructure and Cloud restores the database and application tier at the secondary site.
4. Application Engineering reloads the latest exposure and valuation files and runs the margin calculation in parallel with a spreadsheet check.
5. The team reconciles calls issued manually against system calls before closing the incident.

## Last recovery test

- **Date:** 28 March 2026
- **Scope:** restoration to the secondary site with a replay of two days of exposure files.
- **Result:** recovery took 193 minutes, over the objective (193 minutes against 189 minutes).
- **Observation:** reloading the valuation files was manual and took longer than planned. The call template in the contingency pack was out of date.

## Open gaps

1. Valuation file reload is being scripted.
2. The manual call template and the counterparty contact list are being refreshed each quarter.
3. Tri-party collateral agent connectivity is untested in failover.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is planned for the first half of FY2027.
