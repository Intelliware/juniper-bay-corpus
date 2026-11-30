---
title: "Anchor Operations Runbook"
id: anchor-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-03-23
review: 2027-03-23
summary: "How to run Anchor: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [anchor, tidewater, keelson, cardinal, current, ballast, ledgerline, procure]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [anchor-recovery-plan]
related: [anchor-system-overview, anchor-recovery-plan, tidewater-system-overview, keelson-system-overview, cardinal-system-overview]
---

# Anchor Operations Runbook

## Purpose and scope

Anchor is the general ledger and sub-ledger hub. This runbook covers the posting interfaces, the daily and month-end processing, reconciliation and the controls around the close calendar.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Anchor Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Anchor System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm that every nightly feed from the source systems loaded and that control totals match.
2. Review the suspense and rejected-posting report; items older than one business day are escalated.
3. Check the reconciliation between Anchor and each source system and open an incident for any unmatched item.
4. Confirm the ledger engine completed overnight revaluation and allocations.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 01:00 | Tidewater, Keelson and Cardinal posting files arrive |
| 02:00 | Posting validation and ledger update |
| 03:30 | Allocations and foreign currency revaluation |
| 05:00 | Reconciliation to source control totals |
| 06:30 | Balance feed to Ledgerline |
| Business day 3 to 8 | Month-end close calendar jobs |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Feed late | A posting file not received 30 minutes after its slot | Contact the source system on-call; Finance Operations is told |
| Control total mismatch | File total differs from the source control total | Quarantine the file, do not post and open a priority 2 incident |
| Posting rejection spike | More than 500 rejections in a run | Check the chart of accounts version and recent rule releases |
| Close job failure | A month-end job fails | Page Application Engineering; Financial Reporting decides whether to extend the close |

## Common incidents

### Source file rejected on account mapping

**Symptom:** A new product's postings fail

**Response:** Identify the missing mapping, ask Financial Reporting to approve it and apply under change; repost the held file.

### Ledger update overruns

**Symptom:** Postings still running at 06:00

**Response:** Check for locks and long-running allocations; tell Ledgerline's owner the feed will be late.

### Out-of-balance journal

**Symptom:** Trial balance does not net to zero

**Response:** Stop the close, find the batch with the imbalance and involve General Accounting before any correction.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Anchor on-call.
2. **Anchor application support.** First technical response. Works the runbook steps and engages Finance Operations on any accounting question.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, outside the month-end close window (business day 1 to 8). Chart of accounts changes also need Financial Reporting's approval. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Anchor System Overview* needs the owner of the connected system as an approver.
