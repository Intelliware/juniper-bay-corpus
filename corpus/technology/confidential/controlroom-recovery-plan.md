---
title: "Watchkeeper Disaster Recovery and Resilience Plan"
id: controlroom-recovery-plan
division: technology
classification: "confidential:technology"
doc_type: recovery-plan
owner: "Head of Application Engineering"
version: "1.5"
effective: 2026-09-14
review: 2027-09-14
summary: "Recovery objectives, failover design, dependencies, last test result and open gaps for Watchkeeper."
systems: [controlroom, deal-pipeline, equities-oms, crestline, ballast, private-cloud]
policies: [bcm-standard, operational-resilience-framework]
related: [controlroom-system-overview, controlroom-runbook, equities-oms-recovery-plan, crestline-recovery-plan, deal-pipeline-system-overview]
---

# Watchkeeper Disaster Recovery and Resilience Plan

## Purpose and scope

This plan describes how Watchkeeper, the Control Room tooling for watch and restricted lists, personal trading pre-clearance and trade surveillance, is recovered after a disruption. If Watchkeeper is down, trading platforms can't verify that a name is clear to trade, and pre-clearance has to be handled by hand. The plan is **confidential**; the *Watchkeeper System Overview* and *Watchkeeper Operations Runbook* are internal and refer to it.

## Recovery objectives

| Measure | Target |
|---|---|
| Resilience tier | 2 |
| Watchkeeper RTO (recovery time objective) | 167 minutes |
| Watchkeeper RPO (recovery point objective) | 19 minutes |

The RTO ends when the restricted list is being served to Spinnaker and Crestline and pre-clearance requests can be processed. A list change made inside the RPO window must be re-entered by the Control Room, who keep a signed log of changes for that purpose.

## Recovery design

Watchkeeper is a vendor package on Drydock. The database is replicated asynchronously to the secondary data centre, and the restricted-list service is the first component restored. Trading platforms hold a cached copy of the restricted list that is refreshed every few minutes, and their configured behaviour on a failed refresh is to continue on the cached list until it is older than a limit set by Compliance, then to block new orders in restricted names only on the last copy.

## Dependencies

- Bowline for new mandates and wall-crossings
- Spinnaker and Crestline, as consumers of the restricted list and as sources of trade data
- Ballast, for brokerage account and trade data used in personal trading review
- Helm for access, and Earshot for linked communications alerts
- Drydock and Tideline Network at the secondary site

## Recovery sequence

1. The incident manager declares a disaster and the Control Room head confirms the manual restricted-list process is in force.
2. Infrastructure and Cloud restores the database and application servers at the secondary site.
3. Application Engineering starts the restricted-list service and confirms Spinnaker and Crestline are pulling from it.
4. The Control Room reconciles its manual change log against the restored list and re-enters anything missing.
5. Surveillance batch jobs are restarted and catch up with the day's trade data.

## Last recovery test

- **Date:** 17 May 2026
- **Scope:** restoration of Watchkeeper at the secondary site, with a comparison of the restored list to the Control Room's signed log.
- **Result:** recovery took 161 minutes, inside the objective (161 minutes against 167 minutes).
- **Observation:** two list changes made late in the replication window were missing and were re-entered from the log.

## Open gaps

1. The paper contingency forms for pre-clearance have not been updated after the last policy change.
2. The surveillance backlog catch-up has not been timed.

Gaps are tracked in Lifeboat and reported to the Technology and Cyber Risk Committee. The next exercise is scheduled for the second half of FY2027.
