---
title: "Post-Incident Review: Helm Sign-In Outage After Database Failover (June 2026)"
id: "technology-incident-review-08"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-07-03
summary: "Review of a Helm outage that prevented workforce sign-in after a database failover."
systems: [helm-iam, private-cloud, teller-one, service-desk]
related: [access-control-standard, technology-it-service-management-procedure, zero-trust-security-charter]
---

# Post-Incident Review: Helm Sign-In Outage After Database Failover (June 2026)

## Summary

On 25 June 2026 the Helm workforce identity platform's primary database failed over to its standby after a storage fault, and the standby did not accept connections for **1 hour 26 minutes**. About **6,100 employees** starting their shift, mostly in branches and contact centres, could not sign in to applications. Existing sessions continued. Severity 1.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 08:03 | Storage fault on the Helm primary database host |
| 08:05 | Automatic failover starts; standby reports ready |
| 08:12 | Authentication requests time out; service desk call volume rises |
| 08:30 | Severity 1 declared |
| 09:08 | Connection pool configuration identified as pointing to the old primary |
| 09:31 | Pool reconfigured; sign-in restored |

## Client impact

Clients were affected indirectly: some branches opened late for cash services and contact-centre wait times rose. Teller One approvals needing a fresh sign-in were delayed.

## Root cause

After a patch the previous month, the connection pool configuration pointed to a fixed host name rather than the service address that follows the failover. The failover test run after the patch had validated the database but not the application connections.

## What went well

Break-glass administrator access worked, and Deckhand status updates kept branch managers informed.

## Actions

| Action | Owner | Due |
|---|---|---|
| Correct pool configuration across all Helm components | Head of Cyber Security | 2026-07-10 |
| Include application-layer connection tests in failover tests | Head of Technology Resilience | 2026-08-31 |
| Cached sign-in for branch staff during identity platform outages | Chief Information Security Officer | 2026-11-30 |
