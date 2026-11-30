---
title: "Gull Operations Runbook"
id: gull-runbook
division: digital
classification: internal
doc_type: runbook
owner: "Head of Mobile Banking"
version: "2.4"
effective: 2026-05-11
review: 2027-05-11
summary: "Daily checks, release process, monitoring and alerts, common incidents and fixes, escalation and change windows for the Gull mobile app platform."
systems: [gull, api-gateway, mooring-idp, notify]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [gull-recovery-plan]
related: [gull-system-overview, notify-runbook, api-gateway-runbook, digital-mobile-banking-procedure]
---

# Gull Operations Runbook

## Purpose

This runbook is for the Mobile Banking on-call engineers and the operations centre. It describes how to operate Gull day to day, what the monitors mean and what to do when they fire. For design, see the *Gull System Overview*. Recovery steps for a regional disaster are held in the confidential *Gull Disaster Recovery and Resilience Plan*, available to the incident manager.

## Daily checks

Performed by the on-call engineer at the start of each business day.

1. Review the overnight dashboard: login success rate, error rate by API, crash-free sessions by app version, and feature-flag changes.
2. Check the certificate and signing key calendar for rotations due in the next seven days.
3. Check the store review queue and app store ratings for sudden drops, which often signal a bad release.
4. Review the release train board: the staged percentage for the current release and any paused rollout.
5. Confirm the synthetic journeys (login, balance, bill payment, cheque deposit) are green in both regions.

## Release schedule

| Item | Timing |
|---|---|
| App release train | Every second Tuesday; staged rollout over five days |
| Backend deployments | Weekdays outside peak hours; Sunday early morning window for risky changes |
| Feature flag changes | Any time, with a named approver; recorded in the flag audit log |
| Freeze periods | Last two weeks of December and the week of major payment dates |

## Monitoring and alerts

| Alert | Meaning | First response |
|---|---|---|
| Login failure rate high | Mooring or token validation problem | Check Mooring status, token cache and signing key calendar |
| Error rate high on an API | Upstream Causeway or core issue | Check Causeway runbook dashboards |
| Crash rate above release threshold | Bad app release | Pause the rollout and consider a feature flag off |
| Synthetic journey red | Customer journey broken | Confirm in both regions; page the technology owner |

## Common incidents and fixes

- **Login failures after a key rotation.** Restart the token validation pods region by region and confirm the cache refresh on validation failure is working. This was the cause of a December 2025 incident.
- **Stale balances in the app.** Cache not being invalidated after Tidewater events; flush the balance cache for the affected tier.
- **Push registration failures.** Check Signal Flag status and the push provider; ask Mobile Banking to confirm token registration counts.
- **App version blocked.** Raise the minimum version flag only after the Head of Mobile Banking agrees and the status banner is in place.

## Escalation

On-call engineer, then the Head of Mobile Banking, then the incident manager when a Severity 1 or 2 is declared under the *Technology and Cyber Incident Management Standard*. Fraud-related behaviour is escalated to Fraud Operations. Any client privacy concern goes to the Privacy Office.

## Change windows

Standard changes follow the Change Advisory Board's weekly cycle. Emergency changes are approved by the incident manager and recorded retroactively within one business day. Disaster recovery steps are in the *Gull Disaster Recovery and Resilience Plan*.
