---
title: "Keelson Operations Runbook"
id: "keelson-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "1.0"
effective: 2026-01-01
review: 2027-01-02
summary: "How to run Keelson: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["keelson", "tidewater", "pilot", "salvage", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["keelson-recovery-plan"]
related: ["keelson-system-overview", "tidewater-system-overview", "pilot-system-overview", "salvage-system-overview", "incident-mgmt-standard"]
---

# Keelson Operations Runbook

## Purpose and scope

Keelson services the bank's consumer lending: personal loans, lines of credit and overdraft balances. It bills, receives payments, accrues interest and produces borrower statements. It was built in-house and has been extended for each new lending product since the 1990s.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Keelson Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Keelson System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the overnight interest and payment application batch completed and the job log shows no held jobs.
2. Check the daily payment file from Tidewater has been applied and that the suspense account balance is within its normal range.
3. Review the queue of overdraft limit changes arriving from Pilot for any that failed validation.
4. Confirm statement print and e-statement files left the platform on schedule.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 21:30 | Payment cut-off and posting |
| 22:30 | Daily interest accrual |
| 23:45 | Delinquency bucket update, feeding Salvage |
| 01:30 | Statement cycle (calendar-driven) |
| 02:15 | General-ledger extract to Anchor |
| 04:00 | Online servicing reopens |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Payment application backlog | Unapplied payments older than 30 minutes during the day | Page Retail Lending Platforms on-call; check the Tidewater feed first |
| Delinquency feed to Salvage late | File not delivered by 01:00 | Rerun the extract and confirm Salvage received it |
| Batch abend | Any abend | Mainframe Operations restarts from checkpoint per the job card |

## Common incidents

### Payments not applied

**Symptom:** Borrowers report payments missing from their balance

**Response:** Check the Tidewater payment file arrived. If it did, rerun the application job for the affected cycle; if not, request a resend and tell the contact centre via Lighthouse.

### Overdraft limit mismatch

**Symptom:** Pilot shows a different limit from Keelson

**Response:** Compare the last limit-change message. Replay it from Slipway; never edit the limit directly in production.

### Statement cycle fails

**Symptom:** Statements missing for a billing group

**Response:** Hold the output, correct the cycle control record under change approval, rerun for that group only.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Keelson on-call.
2. **Keelson application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, aligned with the Bedrock environment window; month-end freeze applies to the last two business days. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Keelson System Overview* needs the owner of the connected system as an approver.
