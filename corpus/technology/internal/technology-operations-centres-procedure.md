---
title: "End-of-Day Batch Monitoring and Escalation Procedure"
id: "technology-operations-centres-procedure"
division: "technology"
classification: "internal"
doc_type: "procedure"
owner: "Head of Operations Centres"
version: "3.2"
effective: 2026-01-26
review: 2027-01-26
summary: "How Operations Control monitors the nightly batch cycle and escalates late or failed jobs."
systems: [mainframe, tidewater, anchor, esb]
related: [technology-incident-review-02, tidewater-runbook, technology-operations-centres-overview, incident-mgmt-standard]
---

# End-of-Day Batch Monitoring and Escalation Procedure

## Purpose

To make sure the nightly batch completes accurately and on time, so that balances, interest, statements and general-ledger extracts are ready for the business day, and to escalate problems early.

## Scope

The nightly batch cycles on Bedrock and Drydock for the systems in the batch schedule, including Tidewater, Keelson, Mooring Servicing and the extracts to Anchor and Ledgerline.

## Roles

- **Operations Control batch operator:** monitors and restarts jobs.
- **Operations Control duty manager:** decides on escalation and business notification.
- **Mainframe on-call engineer and application on-call engineer:** diagnose and fix.
- **Major Incident Manager:** takes over a severity 1 or severity 2.
- **Business contacts:** Finance, Personal Banking, Payments operations.

## Steps

1. **Start of shift.** The operator reviews the handover, the change calendar and any release that touched batch jobs since the last cycle, and notes jobs under watch.
2. **Monitor.** The operator follows the schedule on the batch scheduler dashboard. Each critical path job has expected start, duration and cut-off. Alerts fire if a job runs past its duration threshold, fails or has not started.
3. **First response.** On an alert, the operator checks job logs, restarts a job where the runbook allows it and records the action.
4. **Escalate to on-call.** If the job fails a second time, or a critical path job exceeds its threshold, page the application on-call engineer and, for platform issues, the mainframe engineer.
5. **Assess impact on cut-offs.** The duty manager compares the projected finish with downstream cut-offs: online opening, statements, the general-ledger extract, payments windows. If any is at risk, they notify the business contacts.
6. **Declare an incident.** If a cut-off is projected to be missed, raise a severity 2 incident through the service desk; a severity 1 if opening of services is delayed. The Major Incident Manager takes over.
7. **Recovery decisions.** Options include stopping a recent change, skipping or re-sequencing non-critical jobs, and running catch-up cycles. Skipping a job needs the system owner's and business contact's agreement.
8. **Release downstream.** Once the batch is complete and reconciled, release extracts and tell the business contacts.
9. **Handover.** Record exceptions, restarts and watch items for the next shift.

## Controls and records

Batch logs and the operator record are kept for the retention period in the *Records Management and Retention Policy*. Late batches are reviewed weekly and reported monthly to the Head of Operations Centres, with recurring causes passed to Application Engineering for problem management.
