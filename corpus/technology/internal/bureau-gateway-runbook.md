---
title: "Bureau Gateway Operations Runbook"
id: bureau-gateway-runbook
division: technology
classification: "internal"
doc_type: runbook
owner: "Head of Application Engineering"
version: "1.2"
effective: 2026-05-25
review: 2027-05-25
summary: "How to run Bureau Gateway: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [bureau-gateway, pilot, fathom, verity]
policies: [incident-mgmt-standard, change-mgmt-standard, privacy-policy]
refers_to: [bureau-gateway-recovery-plan]
related: [bureau-gateway-system-overview, pilot-runbook, verity-system-overview, fathom-runbook, incident-mgmt-standard]
---

# Bureau Gateway Operations Runbook

## Purpose and scope

This runbook is for the credit decisioning on-call, the service desk and Application Engineering support. It describes the routine for Bureau Gateway, its alerts and common fixes. Recovery objectives and test results are in the confidential *Bureau Gateway Disaster Recovery and Resilience Plan*. System context is in the *Bureau Gateway System Overview*. Support staff must not copy report contents into tickets or chat; use the enquiry reference.

## Daily checks

Log in Deckhand before 07:00 Eastern.

1. Check each bureau adapter's health and the success rate over the past 24 hours.
2. Review enquiry latency by bureau against its normal range.
3. Check the days remaining on each bureau certificate.
4. Confirm the audit store has written all of yesterday's enquiries (counts agree with caller logs).
5. Check the cache hit ratio for unusual changes.

## Schedule

All times Eastern.

| Time | Job or event |
|---|---|
| Continuous | Enquiry traffic; peak from 09:00 to 20:00 |
| 02:00 | Cache expiry sweep |
| 03:00 | Audit store reconciliation with caller logs |
| 06:00 | Bureau certificate and connection checks |
| Monthly | Bureau volume and cost report |
| Quarterly | Consent reference sampling for the Privacy Office |

## Monitoring and alerts

| Alert | Condition | First action |
|---|---|---|
| Bureau error rate | One bureau above its error threshold | Check the bureau's status; contact its operations desk |
| Latency breach | Response times above tolerance | Look at the bureau and network path; enable the cache extension if approved |
| Certificate expiry | Fewer than 30 days left | Raise a change to renew; never let it expire |
| Consent check failures | Rejected enquiries for missing consent | Tell the calling system's owner; do not bypass |
| Audit write failure | Audit store not accepting writes | Stop enquiries; unaudited enquiries are not allowed |

## Common incidents

### One bureau is down

**Symptom:** Enquiries to one bureau time out.

**Response:** The gateway returns a failure code; Pilot's rules decide whether to proceed with the other bureau or use degraded mode. The on-call tells Retail Credit Risk Strategy, who decide whether to activate the degraded-mode overrides.

### Spike in duplicate enquiries

**Symptom:** The same enquiry is sent several times.

**Response:** Find the calling system and its retry logic. Duplicate enquiries incur bureau cost and hard inquiries on the client's file, so the Privacy Office and Card Services are told if clients were affected.

### Report fields missing

**Symptom:** Normalised reports lack a field.

**Response:** Check whether the bureau changed its format, and raise an urgent defect for the adapter.

## Escalation

1. **Service desk** logs the incident and pages the Bureau Gateway on-call.
2. **Application support** works this runbook.
3. **Bureau operations desks** are engaged through Application Engineering.
4. **Incident manager** for priority 1 and 2 incidents. The Head of Retail Credit Risk Strategy is informed of any outage lasting beyond the first alert interval.

## Change windows

Sunday windows through the Change Advisory Board, with bureau-mandated changes scheduled with the bureaus. Certificate renewals are standard changes with a 30-day lead.
