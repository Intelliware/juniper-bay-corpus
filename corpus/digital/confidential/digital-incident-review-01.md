---
title: "Gull Login Failures After Mooring Signing Key Rotation: Post-Incident Review"
id: digital-incident-review-01
division: digital
classification: confidential:digital
doc_type: incident-review
owner: "Chief Digital Officer"
version: "1.0"
effective: 2025-12-19
summary: "Post-incident review of the 4 December 2025 Gull login failures that followed a scheduled signing key rotation in Mooring."
systems: [gull, mooring-idp, api-gateway]
policies: [incident-mgmt-standard]
related: [gull-runbook, gull-recovery-plan, digital-quarterly-review-fy2026-q1, digital-council-minutes-2026-01, mooring-idp-runbook]
---

# Gull Login Failures After Mooring Signing Key Rotation: Post-Incident Review

## Summary

On Thursday 4 December 2025 a scheduled rotation of the token signing key in Mooring was completed correctly, but the Gull backend-for-frontend continued to validate tokens against a cached copy of the previous key for longer than planned. Clients on the current app version could not sign in for 94 minutes. About 214,300 clients attempted to sign in and failed during the incident. It was classified Severity 1.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 07:30 | Mooring begins the planned key rotation under an approved change |
| 07:41 | New tokens are signed with the new key; login failure rate in Gull climbs above 20 percent |
| 07:48 | Synthetic login monitor fails; Gull on-call paged |
| 07:55 | Incident declared Severity 1; bridge opened with Mooring and Cyber Security |
| 08:20 | Cause identified: key cache in Gull's token validation library has a long time to live and is refreshed only on restart |
| 08:36 | Decision to restart the Gull validation pods region by region |
| 09:15 | Both regions restarted; logins recover |
| 09:15 | Status banner cleared; monitoring continues through the morning |

## Client impact

Clients already signed in were unaffected. About 214,300 clients attempted to sign in and failed during the 94 minutes. Shorefront was not affected because it re-fetches keys on every cache expiry. The contact centre saw an increase in call volume of about a quarter above the same morning the previous week; the app status banner helped because it directed clients to Shorefront.

## Root cause

The rotation runbook assumed that downstream consumers would refresh signing keys automatically. Gull's validation library has a configurable cache duration that had been raised in an earlier performance change. No pre-production test covered a rotation with the channel in the loop, and the change request did not list Gull as an affected consumer.

## What went well

- The synthetic monitor detected the issue within seven minutes of the first failures.
- The status banner worked and reduced contact-centre pressure.
- Restarting region by region avoided a total outage.

## What did not go well

- The rotation change did not name Gull and the Change Advisory Board did not ask.
- It took almost half an hour to identify the cache.
- The banner and the app share a deployment dependency; the banner was slow to publish.

## Actions

| Action | Owner | Due |
|---|---|---|
| Reduce the key cache duration and refresh on validation failure | Head of Mobile Banking | 2026-01-23 |
| Add Gull, Shorefront and Openwater to the rotation change template as consumers | Head of IT Service Management | 2026-01-30 |
| Add a channel smoke test before and after each rotation | Head of Mobile Banking | 2026-03-13 |
| Give the status banner an independent failover | Head of Mobile Banking | 2026-03-27 |
