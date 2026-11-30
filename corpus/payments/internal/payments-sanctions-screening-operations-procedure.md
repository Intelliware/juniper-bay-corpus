---
title: "Sanctions List Update Verification Procedure"
id: payments-sanctions-screening-operations-procedure
division: payments
classification: internal
doc_type: procedure
owner: "Head of Sanctions Screening Operations"
version: "1.7"
effective: 2026-09-01
review: 2027-09-01
summary: "How List Management receives, loads and verifies a sanctions list update in Breakwater and triggers re-screening."
systems: [breakwater, current, lighthouse, undertow]
policies: [aml-atf-policy]
related: [payments-sanctions-screening-operations-overview, payments-incident-review-04, payments-payments-operations-procedure, payments-risk-committee-terms-of-reference]
---

# Sanctions List Update Verification Procedure

## Purpose

Sanctions lists change without notice, and screening is only as good as the list behind it. This procedure describes how List Management loads each official list update into Breakwater, checks that it was applied correctly and triggers re-screening of clients and open payments. It was updated after the July 2026 list-processing incident to add a parsing canary and a manual fallback. The timelines for each list are defined in the *Sanctions Screening Tuning* document and the *Enterprise AML/ATF and Sanctions Policy*; they are not restated here.

## Roles

- **List Management analyst:** receives and loads updates.
- **List Management lead:** verifies loads and approves manual fallbacks.
- **Level 2 Review lead:** manages the re-screening alert volume.
- **Head of Sanctions Screening Operations:** accountable for timely loading.
- **Payments Operations shift lead:** informed of any impact on payment queues.

## Steps

1. **Receive.** The automated feed downloads the official publication. The analyst also checks the publisher's notification so that a missed feed is noticed.
2. **Validate the file.** Check that the file opens, the entry count is within the expected range compared with the previous version, and key fields are populated. The canary job runs automatically; a failure raises a critical alert.
3. **Load into the test partition** and run the regression sample of known listed names. Confirm that they raise the expected alerts.
4. **Promote to production.** The analyst starts the production load; the lead reviews the load report and confirms the production list version and entry count match the publication.
5. **Record.** Log the publication time, load start and load end in the list log. The log is the evidence of timeliness.
6. **Re-screen.** Breakwater re-screens active clients and open payments against changed entries. Check that the re-screen job started and finished; volumes of new alerts go to Level 2 Review.
7. **Fallback.** If the load fails, escalate at once to the lead and the Head of Sanctions Screening Operations. The lead may approve a manual load of the new entries only, using a second analyst to verify each entry. Tell the Payments Operations shift lead so that held payments can be managed.
8. **Notify.** If the update cannot be applied inside the required timeline, notify the Head of Sanctions and Payments Compliance, who decides on regulatory reporting with the Chief Compliance Officer.
9. **Review.** Any failed or late load is reviewed within five business days.

## Controls and records

- The person who loads a list does not verify it.
- The list log, load reports and re-screen results are retained under the group retention schedule.
- A monthly timeliness report goes to the Head of Sanctions and Payments Compliance and to the Payments Risk Committee.
