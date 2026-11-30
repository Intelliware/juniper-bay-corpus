---
title: "Payments Incident Review: Merchant Settlement File Delay"
id: payments-incident-review-06
division: payments
classification: "confidential:payments"
doc_type: incident-review
owner: "President, Juniper Bay Payments"
version: "1.0"
effective: 2026-10-23
summary: "Post-incident review of the October 2026 delay in the merchant settlement file produced by Wharf, which settled merchants one day late."
systems: [acquirer-host, switchyard, anchor, acss-gateway]
related: [payments-quarterly-review-fy2026-q4, payments-merchant-acquiring-overview, payments-merchant-acquiring-procedure, payments-risk-committee-minutes-2026-09]
---

# Payments Incident Review: Merchant Settlement File Delay

## Summary

On 6 October 2026 the daily settlement file from Wharf, the merchant acquiring platform, was generated six hours late after a database maintenance job overlapped with settlement processing. As a result 1,420 merchants received funds one business day later than promised, a total of CAD 163.9 million. The incident was Severity 2.

## Timeline (all times ET)

| Time | Event |
|---|---|
| 01:30 | Vendor starts a scheduled maintenance job in the Wharf database |
| 02:00 | Settlement run begins and slows |
| 04:00 | Settlement run still incomplete; no alert |
| 07:15 | Merchant Acquiring analyst notes the missing file |
| 07:40 | Severity 2 declared; vendor engaged |
| 08:20 | Settlement run completes |
| 14:30 | Missed ACSS window confirmed; funds settle next business day |

## Client impact

1,420 merchants received funds a day late. 96 merchants contacted the contact centre about payroll or supplier payments. Merchant Acquiring paid goodwill interest of CAD 27,400 in total. Reporting to merchants through statements was correct.

## Root cause

The vendor scheduled a maintenance job that overlapped with settlement without notice to Juniper Bay Payments. Wharf had no alert for a late settlement file, and the 04:00 checkpoint in the Payments Operations schedule was manual. Third-party risk monitoring noted similar late communication earlier (see *Payments Risk Committee: Minutes, 2026-09*).

## What went well

- Merchant Acquiring decided quickly to notify merchants before opening hours.
- Treasury funded the settlement on the correct day.

## What did not go well

- The delay was found by a person after more than five hours.
- Vendor change notices are not coordinated with the Technology Change Management Standard calendar.

## Actions

| Action | Owner | Due |
|---|---|---|
| Add settlement file completeness alerts with a 03:30 threshold | Head of Merchant Acquiring | 2026-12-15 |
| Require vendor maintenance notices 10 business days ahead and no overlap with settlement | Head of Payments Technology | 2026-11-30 |
| Review the Wharf service level terms with Procurement | Head of Merchant Acquiring | 2027-01-31 |
| Send proactive notices to merchants in the next delay | Head of Merchant Acquiring | 2026-11-15 |
