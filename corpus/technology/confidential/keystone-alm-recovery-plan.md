---
title: "Keystone Disaster Recovery and Resilience Plan"
id: keystone-alm-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "1.7"
effective: 2026-09-28
review: 2027-09-28
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Keystone."
systems: [keystone-alm, tributary, ledgerline, anchor, collateral-mgmt, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [keystone-alm-system-overview, keystone-alm-runbook, treasury-ops-recovery-plan, tributary-recovery-plan, capital-calc-recovery-plan]
---

# Keystone Disaster Recovery and Resilience Plan

## Purpose and scope

This plan sets out how Keystone, the asset-liability management platform, is recovered after a disruption. Keystone calculates IRRBB measures (economic value of equity and net interest income sensitivity), liquidity metrics (LCR, NSFR and net cumulative cash flow) and funds transfer pricing curves. It is **confidential** because it holds recovery figures; the *Keystone System Overview* and *Keystone Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Keystone RTO (recovery time objective) | 197 minutes |
| Keystone RPO (recovery point objective) | 24 minutes |

The RTO ends when the daily liquidity run can be started and Treasury can see the liquidity position. Liquidity metrics are the priority: if time is short, they are run before IRRBB and FTP. The RPO relates to the last completed data load from source systems, since Keystone is largely fed by batch extracts that can be rerun.

## Recovery design

Keystone is a vendor package on Drydock. The application and calculation servers are rebuilt from images at the secondary data centre, and the database is replicated asynchronously. Source extracts are retained in Tributary for several days so that any load can be replayed. FTP curve publication to Finance, Retail and Commercial pricing is the last function restored.

## Dependencies

- Tributary, which holds source extracts and receives results
- Ledgerline and Anchor, for balance and ledger data
- Margin Call, for encumbrance and collateral
- Sounding Line, for intraday liquidity and nostro balances
- Drydock capacity and Tideline Network at the secondary site

## Recovery sequence

1. The incident manager declares a disaster after consulting the Group Treasurer's delegate.
2. Liquidity Management switches to its contingency liquidity report built from Sounding Line and Anchor balances.
3. Infrastructure and Cloud restores the database and application servers.
4. Application Engineering replays the previous day's source extracts and runs the liquidity calculation.
5. IRRBB and FTP runs follow; Treasury confirms the figures against the contingency report before they are released.

## Last recovery test

- **Date:** 23 May 2026
- **Scope:** rebuild of Keystone at the secondary data centre and replay of a full day of extracts.
- **Result:** recovery took 209 minutes, over the objective (209 minutes against 197 minutes).
- **Observation:** replay of the deposit extracts was slow, and an expired service account credential delayed the Tributary connection.

## Open gaps

1. Deposit extract replay is being parallelised.
2. Service account expiry is not yet checked in the failover pack.
3. The contingency liquidity report needs a refresh for the revised NCCF reporting steps.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee, and Treasury reports on the contingency report to ALCO. A re-test is planned for the first half of FY2027.
