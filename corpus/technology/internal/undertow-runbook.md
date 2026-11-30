---
title: "Undertow Operations Runbook"
id: undertow-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "3.0"
effective: 2026-08-10
review: 2027-08-10
summary: "How to run Undertow: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [undertow, tidewater, current, ballast, breakwater, kyc-hub]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [undertow-recovery-plan]
related: [undertow-system-overview, undertow-recovery-plan, tidewater-system-overview, current-system-overview, ballast-system-overview]
---

# Undertow Operations Runbook

## Purpose and scope

Undertow monitors transactions for money laundering, manages cases and files FINTRAC reports. This runbook covers the nightly scenario run, alert generation, case management and the reporting deadlines.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Undertow Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Undertow System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the nightly scenario run completed and the alert counts by scenario are within their normal band.
2. Check that all source feeds loaded: Tidewater, Current and Ballast.
3. Verify that no FINTRAC report is within a day of its deadline without a prepared file.
4. Review the alert backlog by age against the service levels set by the Financial Intelligence Unit.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:00 | Transaction feed loads from Tidewater, Current and Ballast |
| 02:30 | Scenario run by customer segment |
| 05:00 | Alert generation and assignment |
| 06:00 | Large cash and electronic funds transfer report build |
| Daily | Report submission to FINTRAC within the reporting window |
| Monthly | Scenario effectiveness report for the AML/ATF Oversight Committee |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Scenario run overrun | Run still active at 07:00 | Check the feed loads and database locks; if the run can't finish, notify the Head of the Financial Intelligence Unit |
| Feed incomplete | A source feed record count differs from control totals | Hold the run for that source and request a resend |
| Report deadline risk | Report not ready 24 hours before its deadline | Escalate to the Chief Anti-Money Laundering Officer's delegate |
| Filing failure | FINTRAC submission fails | Retry through the secure channel, then through the documented fallback with FIU approval |

## Common incidents

### Source feed missing

**Symptom:** Alert counts for payments drop sharply

**Response:** Confirm the Current extract status; if the feed is missing, run it late and record the gap in the monitoring log.

### Case tool slow for investigators

**Symptom:** Investigators report long load times

**Response:** Check database capacity and long-running reports; ask FIU to suspend ad-hoc extracts.

### A report fails FINTRAC validation

**Symptom:** Submission rejected for a format reason

**Response:** Correct the field with the FIU reporting lead, resubmit and record the cause for the lessons-learned log.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Undertow on-call.
2. **Undertow application support.** First technical response. Works the runbook steps and prioritizes anything affecting reporting deadlines.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, with no changes in the week of a FINTRAC reporting cycle close. Scenario and threshold changes need Compliance Systems approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Undertow System Overview* needs the owner of the connected system as an approver.
