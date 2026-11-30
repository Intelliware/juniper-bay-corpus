---
title: "Gangway Operations Runbook"
id: onboard-runbook
division: digital
classification: internal
doc_type: runbook
owner: "Head of Digital Onboarding and Identity"
version: "2.1"
effective: 2026-05-25
review: 2027-05-25
summary: "Daily checks, schedule, monitoring and alerts, common incidents and fixes, manual fallback, escalation and change windows for Gangway."
systems: [onboard, verity, kyc-hub, tidewater]
policies: [incident-mgmt-standard, kyc-standard]
refers_to: [onboard-recovery-plan]
related: [onboard-system-overview, verity-runbook, kyc-hub-runbook, digital-digital-onboarding-and-identity-procedure]
---

# Gangway Operations Runbook

## Purpose

This runbook is for the Digital Onboarding and Identity on-call engineers and the manual review team. It describes how Gangway is operated, what to do when downstream systems fail and how to run the manual fallback. For recovery steps after a disaster see the confidential *Gangway Disaster Recovery and Resilience Plan*.

## Daily checks

1. Review the funnel dashboard: starts, step completion and completions by product for the previous day.
2. Check the number of applications held for manual review and their age.
3. Check downstream health: Verity synthetic check, Mariner KYC response times and Pilot decision times.
4. Check purge job results for abandoned applications.
5. Review the cheque and newcomer flow alerts, which have separate thresholds.

## Schedule

| Job | Timing |
|---|---|
| Abandoned application purge | Nightly |
| Manual review queue report | Hourly during business hours |
| Funnel report to Product Analytics | Daily |
| Flow releases | Tuesday and Thursday, outside the freeze periods |

## Monitoring and alerts

| Alert | Meaning | First response |
|---|---|---|
| Completion rate below threshold | Step failure or downstream degradation | Find the step with the biggest drop; check Verity and Mariner KYC |
| Verity synthetic check fails | Provider outage | Follow the Verity runbook; consider manual fallback |
| Manual review queue old items | Staffing or rules problem | Notify the Head of Digital Onboarding and Identity |
| Tidewater account creation errors | Core or Causeway problem | Check Causeway and Tidewater runbooks |

## Common incidents and fixes

- **Applicants stuck at document capture.** Check Verity latency; if the provider is degraded, enable the fast-fail message and offer branch or contact-centre alternatives. This was the lesson of the April 2026 incident.
- **Duplicate applications.** Search by device and email, merge in the admin tool and confirm no duplicate accounts reached Tidewater.
- **Foreign document rejection spike.** Newcomer flow relies on foreign documents; escalate to Verity support with samples.

## Manual fallback

When the incident manager declares the Verity fallback, set the entry point banner, throttle new applications and send applicants to a branch or the contact centre for in-person or video identity verification under the *Know Your Client Standard*. Applications saved in Gangway can be resumed by staff.

## Escalation

On-call engineer, then the Head of Digital Onboarding and Identity, then the incident manager. Any suspected identity fraud pattern is escalated to Fraud Operations and the Financial Intelligence Unit.

## Change windows

Flow releases on Tuesday and Thursday; infrastructure changes in the Sunday early morning window; emergency changes need incident manager approval.
