---
title: "Post-Incident Review: Tidewater Nightly Batch Overrun (November 2025)"
id: "technology-incident-review-02"
division: "technology"
classification: "confidential:technology"
doc_type: "incident-review"
owner: "Chief Operating and Technology Officer"
version: "1.0"
effective: 2025-11-21
summary: "Review of a Tidewater nightly batch run that finished late and delayed statements, interest postings and the general-ledger extract."
systems: [tidewater, mainframe, anchor, esb]
related: [tidewater-runbook, technology-operations-centres-procedure, tidewater-system-overview]
---

# Post-Incident Review: Tidewater Nightly Batch Overrun (November 2025)

## Summary

On the night of 13 November 2025 the Tidewater nightly batch ran late and completed **2 hours 38 minutes** after its scheduled end. Online banking opened on time, but morning balances in Lighthouse and statement generation were delayed, and the Anchor general-ledger extract missed its cut-off. Severity 2.

## Timeline (Eastern time)

| Time | Event |
|---|---|
| 01:10 | The interest accrual step runs well past its normal duration |
| 02:25 | Operations Centres batch monitoring raises a late-running alert |
| 03:00 | Mainframe on-call engineer finds a lock contention on a reference table |
| 04:15 | A fee-assessment job, released the previous Thursday, is identified as the source |
| 05:30 | The job is stopped, the table lock released and the batch resumed |
| 07:40 | Batch completes; downstream extracts released |

## Client impact

No transaction was lost. About 310,000 statements were generated later than normal, and a minority of clients saw yesterday's balance in the Gull app until 08:30. The ledger extract was delivered after Finance's morning cut-off, and Finance posted a manual adjustment.

## Root cause

A new fee-assessment job locked a heavily used reference table during accrual. The change had been tested on a production-sized volume only for the fee step, not alongside accrual.

## What went well

The alert fired before the business day, and the *Tidewater Operations Runbook* escalation path worked. Operations Centres communicated early to the contact centre.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add combined-load test for batch changes | Head of Application Engineering | 2026-01-31 |
| Raise earlier alert threshold on accrual duration | Head of Operations Centres | 2025-12-12 |
| Document table lock dependencies | Head of Infrastructure and Cloud | 2026-02-27 |
