---
title: "Post-Incident Review: Client-Facing Certificate Renewed With Hours to Spare (January 2026)"
id: "technology-incident-review-01"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-01-30
summary: "Review of a near miss in which a certificate on a client-facing endpoint was renewed with under six hours left."
systems: [api-gateway, lookout, webbank, gull]
policies: [cryptography-standard, incident-mgmt-standard]
related: [tech-risk-committee-minutes-2026-01, cryptography-standard, technology-cyber-security-procedure]
---

# Post-Incident Review: Client-Facing Certificate Renewed With Hours to Spare (January 2026)

## Summary

On 9 January 2026 a transport certificate on a client-facing Causeway endpoint used by the mobile app and online banking was renewed with **5 hours 40 minutes** left before expiry. Had it expired, Gull and Shorefront sign-in and balance calls would have failed for clients. The event was classified as a severity 2 near miss with no client impact.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 08:05 | A routine review of the certificate inventory flags the endpoint as expiring at 13:45 the same day |
| 08:20 | Cyber Security finds that earlier renewal alerts went to a distribution list for a team disbanded in 2025 |
| 08:40 | Severity 2 declared; the Major Incident Manager convenes a bridge |
| 09:55 | Replacement certificate issued under the *Cryptography and Key Management Standard* |
| 11:30 | Certificate deployed to the gateway in an emergency change; client traffic verified |
| 15:00 | Incident closed; review scheduled |

## Root cause

Certificate ownership was recorded against a team, not a monitored mailbox, and no automated expiry check ran against the endpoint. The renewal task relied on a manual calendar reminder that left with an employee.

## What went well

The inventory review caught the problem before expiry, the emergency change was prepared with a rollback and the bridge convened within twenty minutes.

## Actions

| Action | Owner | Due |
|---|---|---|
| Complete certificate inventory for all tier 1 systems | Chief Information Security Officer | 2026-03-31 |
| Route expiry alerts to a monitored team mailbox and to Lookout | Head of Cyber Security | 2026-02-28 |
| Add certificate renewal as a standard change template | Head of IT Service Management | 2026-03-15 |
| Report certificates expiring within 30 days at each Technology and Cyber Risk Committee | Head of Cyber Security | Monthly |
