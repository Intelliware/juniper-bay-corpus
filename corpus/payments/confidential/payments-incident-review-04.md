---
title: "Payments Incident Review: Sanctions List Update Delay"
id: payments-incident-review-04
division: payments
classification: "confidential:payments"
doc_type: incident-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-08-12
summary: "Post-incident review of the July 2026 delay in applying the Canadian consolidated sanctions list update in Breakwater."
systems: [breakwater, current, undertow, tradewind]
related: [payments-risk-committee-minutes-2026-09, payments-sanctions-screening-operations-overview, payments-sanctions-screening-operations-procedure, payments-quarterly-review-fy2026-q3]
---

# Payments Incident Review: Sanctions List Update Delay

## Summary

On 16 July 2026 the Canadian consolidated sanctions list update was applied in Breakwater after 3 hours 41 minutes, longer than the 2-hour requirement for such updates. A parsing failure on a changed field in the published file caused the update job to stop without a clear alert. 1,906 payments were queued for screening during the delay. No payment was released in error. The incident was Severity 2.

## Timeline (all times ET)

| Time | Event |
|---|---|
| 09:00 | List publisher releases the update |
| 09:10 | Breakwater update job starts and fails on a malformed field |
| 10:45 | Sanctions Screening Operations analyst notices the list version has not changed |
| 11:00 | Severity 2 declared |
| 11:50 | Vendor support provides a parsing workaround |
| 12:41 | Update applied and verified |
| 12:41 to next day | Re-screening of clients and open payments under the re-screening rule |

## Client impact

Payments continued to be screened against the previous list; those that arrived during the delay were screened again after the update. 1,906 payments were held in queue, of which 212 were delayed past cut-off. No client's account was affected. The review found no match against the new entries.

## Root cause

The publisher added a new optional alias field. Breakwater's list ingestion failed when the field contained unusual characters and logged the error only at a level that did not alert. There was no canary comparing the new list's entry count with the applied list's count.

## What went well

- The control rule held: payments were screened against the last known list or held.
- Re-screening of all open payments was completed in the required window.
- Compliance involvement was early.

## What did not go well

- Detection was by a person, 1 hour 35 minutes after the failure.
- The alerting expectation had been set in the January action (margin alerting) but not yet applied to ingestion failures.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add a list-parsing canary and entry-count check | Head of Sanctions Screening Operations | 2026-09-30 |
| Alert on any failed list ingestion at critical level | Head of Payments Technology | 2026-08-31 |
| Agree a manual fallback with the vendor for malformed lists | Head of Sanctions and Payments Compliance | 2026-09-15 |
| Record the regulatory reporting assessment | Chief Compliance Officer's delegate | 2026-09-30 |
