---
title: "Ledgerline Disaster Recovery and Resilience Plan"
id: ledgerline-recovery-plan
division: technology
classification: confidential:technology
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "4.0"
effective: 2026-02-14
review: 2027-02-14
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Ledgerline."
systems: [ledgerline, anchor, tributary, meridian-risk, keystone-alm]
policies: [bcm-standard, operational-resilience-framework]
refers_to: [bcm-standard, operational-resilience-framework, osfi-b13-compliance-mapping]
related: [ledgerline-system-overview, ledgerline-runbook, anchor-recovery-plan, tributary-recovery-plan, meridian-risk-recovery-plan]
---

# Ledgerline Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Ledgerline is recovered after the loss of its production environment or of a data centre or region. Ledgerline runs on the Drydock private cloud; the plan covers the consolidation engine, the reporting tier and their databases. It is a **confidential** document. Recovery objectives and test results are held here so that the *Ledgerline System Overview* and *Ledgerline Operations Runbook* can stay at internal classification.

The plan is held under the *Business Continuity and Disaster Recovery Standard* and the *Operational Resilience Framework*. It supports the bank's obligations under OSFI Guideline B-13 and the *Meeting OSFI Guideline B-13 Technology and Cyber Risk Management: Compliance Mapping*.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Ledgerline RTO (recovery time objective) | 199 minutes |
| Ledgerline RPO (recovery point objective) | 1 hour 50 minutes |

The Ledgerline RTO runs from the moment the incident manager declares a disaster to the point at which the consolidation and return builds can run again and the close tasks are available. The Ledgerline RPO is the maximum data loss the business has accepted, measured at the point of failure. 

## Recovery design

The platform runs at the first data centre with a warm standby at the second. The database replicates asynchronously on a short interval; loads from Anchor and Tributary can be re-run, which covers the replication gap. The recovery priority depends on the calendar: when a filing or close is in progress, the Head of Regulatory Reporting sets the order in which returns are rebuilt.

## Dependencies

Ledgerline can only be recovered as quickly as the services it relies on. The plan assumes the following are available or recovered first:

- Drydock private cloud (see the *Drydock Disaster Recovery and Resilience Plan*)
- Anchor for ledger balances (see the *Anchor Disaster Recovery and Resilience Plan*)
- Tributary for certified datasets (see the *Tributary Disaster Recovery and Resilience Plan*)
- Meridian Risk and Keystone ALM for exposures and liquidity data
- The regulator's filing channel

## Recovery sequence

1. The incident manager declares the disaster and Regulatory Reporting lists the filings due in the next 10 business days.
2. Infrastructure and Cloud promotes the standby database.
3. Application Engineering starts the consolidation and reporting tiers.
4. Loads from Anchor and Tributary are re-run for the gap.
5. Returns are rebuilt in the order set by the Head of Regulatory Reporting and validated.

The technology owner, the Head of Application Engineering, leads the recovery. The business owner is informed at declaration and at restoration.

## Last recovery test

- **Date:** 13 December 2025
- **Scope:** a switch to the standby environment in a quarter-end rehearsal, with loads re-run and a sample OSFI return rebuilt and validated.
- **Result:** Ledgerline recovered in 195 minutes, inside the objective (195 minutes against 199 minutes).
- **Observation:** The platform came up in time and the return rebuild was completed inside the objective, with one validation rule requiring a template re-publish.

## Open gaps

1. The return template re-publish after failover is manual.
2. The regulator's filing channel has not been tested from the second site.

Gaps are tracked in Lifeboat and Deckhand and reported to the Technology and Cyber Risk Committee through the resilience report. The next exercise is scheduled for the first half of FY2027.
