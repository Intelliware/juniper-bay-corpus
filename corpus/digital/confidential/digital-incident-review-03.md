---
title: "Gangway Application Stall During Verity Degradation: Post-Incident Review"
id: digital-incident-review-03
division: digital
classification: confidential:digital
doc_type: incident-review
owner: "Chief Digital Officer"
version: "1.0"
effective: 2026-05-01
summary: "Post-incident review of the 16 April 2026 stall of digital account opening when the Verity document capture service degraded."
systems: [onboard, verity, kyc-hub]
policies: [incident-mgmt-standard, third-party-risk-policy]
related: [onboard-runbook, verity-runbook, verity-recovery-plan, digital-quarterly-review-fy2026-q2, digital-council-minutes-2026-05]
---

# Gangway Application Stall During Verity Degradation: Post-Incident Review

## Summary

On Thursday 16 April 2026 the document capture function of Verity, the external identity verification provider, degraded. Gangway kept retrying calls and held applicants on a spinning screen rather than failing clearly. For 142 minutes most applicants could not complete identity verification. About 5,870 applications were interrupted. The incident was classified Severity 2.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 11:12 | Verity document capture latency starts to rise |
| 11:25 | Gangway completion rate falls below the alert threshold |
| 11:31 | Digital Onboarding and Identity on-call paged |
| 11:50 | Provider support bridge opened; provider confirms a degraded storage dependency |
| 12:10 | Decision to show a clear message and offer branch and contact centre alternatives |
| 12:45 | Gangway throttle set to protect capacity |
| 13:34 | Provider restores service; canary verification passes |
| 13:36 | Gangway entry points fully reopened |

## Client impact

About 5,870 applications were interrupted. Of these, around 41 percent were completed later the same day or the next, and the remainder were lost or moved to a branch. Newcomer package applicants were over-represented because the newcomer flow relies on document capture for foreign identity documents. Fraud controls were not bypassed: no application was approved without verification.

## Root cause

The provider's incident was a storage dependency fault. On the Juniper Bay side, Gangway used a retry policy designed for brief faults and had no circuit breaker, so applicants saw a spinner for up to 90 seconds before an error. The manual fallback described in the *Verity Disaster Recovery and Resilience Plan* was not invoked until 11:50 because the runbook trigger depended on a provider notice that arrived late.

## What went well

- Control integrity held; the manual fallback was safe.
- Branch staff took in-person applications once told.
- The provider was open about the cause and shared a written report.

## What did not go well

- Gangway failed slowly and silently.
- The decision to throttle took longer than needed.
- The manual fallback capacity had never been exercised.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add a circuit breaker and fast-fail message in Gangway | Head of Digital Onboarding and Identity | 2026-06-12 |
| Trigger the manual fallback from Gangway's own health probes | Head of Digital Onboarding and Identity | 2026-05-29 |
| Exercise the manual fallback with the Branch Network | Head of Digital Onboarding and Identity | 2026-07-31 |
| Assess a second identity verification provider | Head of Digital Onboarding and Identity | 2026-09-30 |
