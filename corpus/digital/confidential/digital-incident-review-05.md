---
title: "Openwater Consent Revocation Defect: Post-Incident Review"
id: digital-incident-review-05
division: digital
classification: confidential:digital
doc_type: incident-review
owner: "Chief Digital Officer"
version: "1.0"
effective: 2026-09-04
summary: "Post-incident review of the August 2026 defect in which Openwater did not honour some consent revocations in the pilot with a small number of testers."
systems: [open-banking, api-gateway, mooring-idp]
policies: [incident-mgmt-standard, privacy-policy]
related: [open-banking-runbook, open-banking-recovery-plan, open-banking-launch-status-report, digital-quarterly-review-fy2026-q4, privacy-policy]
---

# Openwater Consent Revocation Defect: Post-Incident Review

## Summary

On 7 August 2026 during the closed pilot of open banking with staff and invited testers, the Openwater team found that some consent revocations were not applied. Under a specific sequence, a revocation made while a data request was in flight left the consent active in the data-sharing layer. In all, 1,340 consents were affected, and data continued to be shared with the test application for up to 26 hours after revocation. All affected consents belonged to staff and invited testers; no client in general release was affected. The incident was classified Severity 2 because of its privacy character.

## Timeline

| Date and time | Event |
|---|---|
| 5 August | A tester reports that an app still showed account data after revoking access in the consent dashboard prototype |
| 7 August, 09:10 | Open Banking confirms the report in the test environment |
| 7 August, 10:00 | Incident declared; data sharing for the pilot suspended at Causeway |
| 7 August, 15:30 | Cause identified in the consent state machine |
| 11 August | Fix released and revocations reconciled; sharing resumed after the Privacy Office approved |
| 21 August | Privacy Office review concludes that the event is not reportable, because no real client data left the pilot population |

## Impact

1,340 consents were affected, all within the pilot population of staff and invited testers. The maximum time between a revocation and enforcement was 26 hours. No data was shared with a party that was not an approved pilot participant. The incident was important because a revocation not honoured would be a privacy breach if it occurred at launch.

## Root cause

The consent state machine processed revocation and token refresh requests in parallel, and a race meant that a refresh that began before the revocation could write the consent back as active. The unit and integration tests exercised revocation only when no request was in flight. The revocation audit export had been reconciled weekly, which is why detection took days rather than minutes.

## What went well

- A tester reported the behaviour and the team treated it as an incident immediately.
- Data sharing was suspended at Causeway in minutes, without changing Openwater itself.
- The Privacy Office was involved from the first morning.

## What did not go well

- Concurrency was not part of the test plan.
- Reconciliation of revocations was weekly, not continuous.

## Actions

| Action | Owner | Due |
|---|---|---|
| Serialize revocation and refresh operations on the same consent | Head of Open Banking (consumer-driven banking) | 2026-08-28 |
| Add concurrency tests to the consent test suite | Head of Open Banking (consumer-driven banking) | 2026-09-18 |
| Reconcile revocations continuously and alarm on any discrepancy | Head of Open Banking (consumer-driven banking) | 2026-10-16 |
| Make revocation replay part of every release test | Head of Open Banking (consumer-driven banking) | 2026-12-18 |
