---
title: "Post-Incident Review: Credential Phishing Campaign Against Branch Staff (May 2026)"
id: "technology-incident-review-07"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-05-29
summary: "Review of a phishing campaign that harvested workforce credentials from branch employees, contained before any client data was accessed."
systems: [helm-iam, lookout, teller-one]
policies: [info-security-policy, access-control-standard]
related: [technology-cyber-security-procedure, info-security-policy, technology-cyber-security-overview]
---

# Post-Incident Review: Credential Phishing Campaign Against Branch Staff (May 2026)

## Summary

On 12 May 2026 a phishing email imitating an internal payroll notice reached about 4,000 branch and contact-centre employees. **63 employees** entered credentials on a fake sign-in page. Cyber Security contained the campaign within three hours; no client data was accessed and no fraud losses followed. Severity 2.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 09:12 | First employee reports the email through the report-phishing button |
| 09:40 | Triage links six reports to one campaign |
| 10:05 | The sending domain and link are blocked; messages are purged from mailboxes |
| 10:30 | Lookout detects sign-ins from an unfamiliar location for four accounts |
| 11:10 | Accounts disabled; sessions revoked; password resets forced |
| 12:15 | All 63 affected accounts reset; containment confirmed |

## Client impact

None. Review of Teller One and Helm logs showed that two attacker sign-in attempts hit applications but conditional access, introduced in Zero Trust phase 1, blocked them because the device was not enrolled.

## Root cause

The fake page copied the corporate sign-in design closely, and the workforce multi-factor method for these employees still allowed approval prompts that could be relayed. Phishing-resistant authentication had not reached the branch population.

## What went well

Employee reports triggered rapid triage, and conditional access stopped the one attempt to use the credentials. Cyber Security followed the phishing procedure.

## Actions

| Action | Owner | Due |
|---|---|---|
| Extend phishing-resistant authentication to all branch staff | Chief Information Security Officer | 2026-12-15 |
| Targeted awareness refresh for affected employees | Head of Cyber Security | 2026-06-30 |
| Add payroll-themed lures to the simulation library | Head of Cyber Security | 2026-06-15 |
