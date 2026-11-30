---
title: "Post-Incident Review: Branch Connectivity Loss After DNS Change (August 2026)"
id: "technology-incident-review-10"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-09-04
summary: "Review of a DNS change that cut branch connectivity to core services at month end."
systems: [network, teller-one, tidewater, service-desk]
related: [cab-minutes-2026-09, change-mgmt-standard, technology-it-service-management-overview]
---

# Post-Incident Review: Branch Connectivity Loss After DNS Change (August 2026)

## Summary

On 28 August 2026 a planned DNS change on the Tideline Network removed name resolution for core services at **212 branches**, which served clients with limited functions for 92 minutes during the end-of-month Friday. Severity 1.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 17:30 | DNS change implemented in the evening window to retire a legacy resolver |
| 17:36 | Branch Teller One sessions begin to time out |
| 17:48 | Alerts from branch connectivity monitoring; severity 1 declared |
| 18:20 | Cause linked to the retired resolver, still referenced by a regional DHCP scope |
| 19:04 | Resolver configuration restored |

## Client impact

Branches that were open late, mostly in suburban and rural areas with Friday hours, could not process cash transactions on Teller One for the duration. ATMs were unaffected. Several branches switched to offline procedures.

## Root cause

The legacy resolver was still handed out by one regional DHCP scope. Pre-implementation checks queried the central configuration database, which did not list the regional scope. The change was filed against a low-tier system, so it did not get tier 1 review.

## What went well

The bridge quickly reached the network engineer who owned the regional scope. Branch offline procedures were used correctly.

## Actions

| Action | Owner | Due |
|---|---|---|
| Treat cross-site DNS and routing changes as tier 1 changes | Head of Infrastructure and Cloud | 2026-10-15 |
| Reconcile regional DHCP scopes against the configuration database | Head of Infrastructure and Cloud | 2026-11-30 |
| Test in pre-production network that mirrors branch topology | Head of IT Service Management | 2026-12-15 |
