---
title: "Signal Flag Operations Runbook"
id: notify-runbook
division: digital
classification: internal
doc_type: runbook
owner: "Head of Mobile Banking"
version: "2.0"
effective: 2026-06-08
review: 2027-06-08
summary: "Daily checks, monitoring and alerts, carrier handling, common incidents and fixes, escalation and change windows for Signal Flag."
systems: [notify, beacon, gull]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [notify-recovery-plan]
related: [notify-system-overview, gull-runbook, digital-incident-review-02, digital-mobile-banking-procedure]
---

# Signal Flag Operations Runbook

## Purpose

This runbook is for the Mobile Banking on-call engineers who operate Signal Flag. It reflects the controls added after the February 2026 delay in fraud alert delivery. Recovery steps after a disaster are in the confidential *Signal Flag Disaster Recovery and Resilience Plan*.

## Daily checks

1. Review delivery dashboards for each priority class: sent, delivered, failed, and oldest message age.
2. Check consumer status for every queue; each queue must have at least one live consumer.
3. Review carrier and push provider status pages and open advisories.
4. Check opt-out processing and the suppression list update.
5. Confirm the nightly statement notification job completed.

## Schedule

| Activity | Timing |
|---|---|
| Statement notification batch | Nightly after Cardinal statement cycle |
| Template releases | Weekdays, outside the first hour of the business day |
| Fraud alert path changes | Standing change window only |
| Marketing sends | Business hours only, through Wavelength campaign calendar |

## Monitoring and alerts

| Alert | Meaning | First response |
|---|---|---|
| Oldest message age high, fraud class | Fraud alerts delayed | Check consumers; page the technology owner; inform Fraud Operations |
| Queue without a consumer | Consumer failed to bind | Roll back last release; restart consumer |
| Delivery failure rate high | Carrier or provider issue | Check carrier status; fail over to the alternate where defined |
| Duplicate rate high | Idempotency key missing | Pause the template family and investigate |

## Common incidents and fixes

- **Fraud alerts delayed.** Confirm consumers on the fraud queue, check recent releases and roll back if needed. Notify Fraud Operations so that they can contact clients directly.
- **SMS not delivered to one carrier.** Check the carrier advisory; use the alternate route if configured; the app push provides cover for clients who have the app.
- **Push messages not appearing.** Check device registration counts and provider credentials, which expire annually.
- **Clients receiving duplicate messages.** Identify the template and pause it.

## Escalation

On-call engineer, Head of Mobile Banking, then the incident manager for Severity 1 or 2. Any delay of fraud alerts is reported to the Head of Fraud Operations the same day.

## Change windows

Weekday template releases; the Sunday early morning window for platform changes; emergency changes need incident manager approval.
