---
title: "Causeway Rate Limit Misconfiguration During Payday Peak: Post-Incident Review"
id: digital-incident-review-04
division: digital
classification: confidential:digital
doc_type: incident-review
owner: "Chief Digital Officer"
version: "1.0"
effective: 2026-07-10
summary: "Post-incident review of the 26 June 2026 incident in which a Causeway rate limit policy change throttled Shorefront and Gull traffic at the payday peak."
systems: [api-gateway, webbank, gull]
policies: [incident-mgmt-standard, change-mgmt-standard]
related: [api-gateway-runbook, api-gateway-recovery-plan, webbank-runbook, digital-quarterly-review-fy2026-q3, tidewater-runbook]
---

# Causeway Rate Limit Misconfiguration During Payday Peak: Post-Incident Review

## Summary

On Friday 26 June 2026, a payday, a rate limit policy change on Causeway set the per-client request quota for the account summary API to a value intended for a test environment. Clients using Shorefront and Gull saw empty account lists and error messages for 82 minutes. At the peak, 31 percent of account summary calls were rejected, and about 286,000 client sessions were affected. It was classified Severity 1.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 08:02 | Policy change promoted to production through the Shipwright pipeline under a standard change |
| 08:09 | Rejection rate on the account summary API begins to rise with morning traffic |
| 08:24 | Rejection rate reaches 31 percent; alerts fire for Shorefront and Gull |
| 08:31 | Incident declared Severity 1 |
| 08:47 | Enterprise Architecture identifies the changed policy as the only recent change |
| 09:02 | Policy reverted through the pipeline |
| 09:15 | Rejection rate returns to normal; incident downgraded and closed after observation |

## Client impact

About 286,000 sessions saw errors or empty account lists. Bill payment and transfer calls use separate policies and were largely unaffected, but many clients did not get to them because the account list did not load. Contact-centre volume rose and the average wait went up by several minutes during the incident.

## Root cause

A shared policy template contained quota values for each environment. A change to the template meant to affect only the test environment overwrote the production value. The change was treated as a standard (pre-approved) change because policy edits had been classified as low risk, and the pipeline's checks validated syntax, not values against peak traffic. The Causeway team had load tested the gateway itself but not each policy change.

## What went well

- Alerts fired within 15 minutes and the cause was narrowed to a single change.
- Rollback through the pipeline was fast once approved.
- The gateway shed low-priority traffic as designed, so the bill payment path stayed up.

## What did not go well

- Policy changes were pre-approved with no review of values.
- The incident coincided with the busiest hour of the month; the change should have been blocked during payday peak.
- The first quarter of an hour went on investigating Tidewater and Slipway because the symptoms looked like a backend problem.

## Actions

| Action | Owner | Due |
|---|---|---|
| Reclassify quota and routing changes as normal changes reviewed by the Change Advisory Board | Head of IT Service Management | 2026-07-24 |
| Add a peak load test and a value diff check to the pipeline gate | Head of Enterprise Architecture | 2026-09-11 |
| Block production gateway changes on payday and the day before | Head of Enterprise Architecture | 2026-07-17 |
| Separate production and test quota values into distinct files | Head of Enterprise Architecture | 2026-08-14 |
