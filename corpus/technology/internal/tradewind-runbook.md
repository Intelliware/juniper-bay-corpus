---
title: "Tradewind Operations Runbook"
id: "tradewind-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "2.4"
effective: 2026-05-03
review: 2027-05-04
summary: "How to run Tradewind: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["tradewind", "fathom", "breakwater", "current", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["tradewind-recovery-plan"]
related: ["tradewind-system-overview", "fathom-system-overview", "breakwater-system-overview", "current-system-overview", "incident-mgmt-standard"]
---

# Tradewind Operations Runbook

## Purpose and scope

Tradewind handles letters of credit, documentary collections, guarantees and supply-chain finance for commercial clients.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Tradewind Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Tradewind System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm SWIFT messages were sent and received overnight.
2. Check Breakwater sanctions screening responses for the previous day.
3. Review instruments expiring this week.
4. Confirm the accounting posting to Anchor completed.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 05:00 | SWIFT message reconciliation |
| 17:00 | Instrument issuance cut-off |
| 20:00 | Fee and commission posting |
| 22:00 | Accounting postings to Anchor |
| Weekly | Expiry and claim-period report |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| SWIFT interface down | No message traffic for 15 minutes | Page SWIFT Gateway on-call |
| Screening timeout | Breakwater response beyond its service level | Engage the Breakwater team |
| Posting failure | Anchor rejects the file | Rerun after correction |

## Common incidents

### SWIFT message rejected

**Symptom:** Network returns a rejection

**Response:** Correct the format error and resend; log the reason.

### Screening alert backlog

**Symptom:** Alerts waiting for review

**Response:** Notify Sanctions Operations to add reviewers.

### Instrument not issued

**Symptom:** Client waiting for a letter of credit

**Response:** Check approvals and screening status, then release under dual control.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Tradewind on-call.
2. **Tradewind application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Wednesday evening; avoid month-end. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Tradewind System Overview* needs the owner of the connected system as an approver.
