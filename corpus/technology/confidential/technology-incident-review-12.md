---
title: "Post-Incident Review: Deckhand Vendor Outage and Manual Incident Handling (October 2026)"
id: "technology-incident-review-12"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2026-10-23
summary: "Review of a vendor-side outage of the Deckhand IT service management platform during which incidents were handled manually."
systems: [service-desk, lookout, chorus]
related: [technology-it-service-management-overview, technology-it-service-management-procedure, incident-mgmt-standard]
---

# Post-Incident Review: Deckhand Vendor Outage and Manual Incident Handling (October 2026)

## Summary

On 6 October 2026 the Deckhand software-as-a-service platform was unavailable for **5 hours 5 minutes** because of a failure at the vendor's hosting provider. The service desk could not log tickets, change records could not be approved and the incident bridge lost its status board. Severity 2, since technology services themselves were unaffected.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 07:50 | Deckhand becomes unreachable |
| 08:10 | Service desk switches to the manual fallback: shared spreadsheet and phone log |
| 08:30 | Vendor confirms a hosting provider fault |
| 11:00 | Vendor reports partial recovery; read-only access |
| 12:55 | Full service restored |
| 14:30 | Manual records re-entered; reconciled by the service desk lead |

## Impact

No client impact. About 1,100 tickets were logged manually. Two emergency change approvals were given verbally and recorded afterward, as permitted by the *Technology Change Management Standard*. A routine severity 3 incident went unnoticed for two hours.

## Root cause

The vendor's hosting provider suffered a regional failure, and the vendor's secondary region was not configured for automatic failover for the bank's tenant. The bank's contract did not require a failover test.

## What went well

The service desk had practised the manual fallback in the last quarter, and emergency approvals were recorded.

## Actions

| Action | Owner | Due |
|---|---|---|
| Require vendor to test tenant failover annually, via contract amendment | Head of IT Service Management | 2027-01-31 |
| Offline copy of the major incident bridge contacts and runbooks | Head of IT Service Management | 2026-11-13 |
| Third-party risk reassessment of the platform's resilience | Head of Technology Resilience | 2026-12-15 |
