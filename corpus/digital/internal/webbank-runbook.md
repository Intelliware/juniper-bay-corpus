---
title: "Shorefront Operations Runbook"
id: webbank-runbook
division: digital
classification: internal
doc_type: runbook
owner: "Head of Online Banking"
version: "2.2"
effective: 2026-05-18
review: 2027-05-18
summary: "Daily checks, release schedule, monitoring and alerts, common incidents and fixes, escalation and change windows for Shorefront."
systems: [webbank, api-gateway, mooring-idp]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [webbank-recovery-plan]
related: [webbank-system-overview, gull-runbook, api-gateway-runbook, digital-online-banking-procedure]
---

# Shorefront Operations Runbook

## Purpose

This runbook is for the Online Banking on-call engineers and operations centres. It explains how Shorefront is operated and what to do when it misbehaves. Disaster recovery steps are in the confidential *Shorefront Disaster Recovery and Resilience Plan*.

## Daily checks

1. Review the sign-in success rate and error rate by page for the previous 24 hours.
2. Check the scheduled maintenance calendar, including the statement generation windows that load the document viewer.
3. Confirm the synthetic journeys (sign in, account list, bill payment, e-statement download) are green from both regions.
4. Check the content delivery network cache hit ratio and any pending certificate renewals.
5. Review the accessibility regression dashboard fed by automated tests on each release.

## Schedule

| Activity | Timing |
|---|---|
| Front-end release | Weekly, weekday evening after peak |
| Statement generation window | Month end and the first business days of the month |
| Backend change window | Sunday early morning, Eastern time |
| Tax slip publication | February, with an extra capacity check beforehand |

## Monitoring and alerts

| Alert | Meaning | First response |
|---|---|---|
| Sign-in failure rate high | Mooring or session problem | Check Mooring status; check session service logs |
| Account list errors | Causeway or core problem | Check Causeway policies and Tidewater event feed |
| Page load time high | Front end or CDN issue | Check CDN and recent release |
| Accessibility test fail on release | Component regression | Block release; contact Design System and Accessibility |

## Common incidents and fixes

- **Empty account list at payday.** Compare current Causeway rate limit policy values with the approved baseline before suspecting a core problem; this was the cause of the June 2026 incident.
- **Statement viewer slow at month end.** Scale the document service and ask Tidewater batch operations whether statement generation is still running.
- **Maintenance page stuck.** Remove the maintenance flag in the admin console and flush the CDN.
- **Session expiry complaints.** Check the session timeout setting against the baseline in the *Digital Channel Security and Accessibility Standard*.

## Escalation

On-call engineer, Head of Online Banking, then the incident manager for Severity 1 or 2. Contact-centre impact is notified through the Operations Centre. Security events go to the Cyber Security operations centre immediately.

## Change windows

Weekday evening releases for the front end, the Sunday early morning window for backend changes, and freeze periods at year end and major payment dates. Emergency changes require incident manager approval.
