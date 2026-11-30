---
title: "Tidewater Operations Runbook"
id: "tidewater-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-03-13
review: 2027-03-14
summary: "How to run Tidewater: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["tidewater", "anchor", "lighthouse", "current", "pilot", "ledgerline"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["tidewater-recovery-plan"]
related: ["tidewater-system-overview", "anchor-system-overview", "lighthouse-system-overview", "current-system-overview", "incident-mgmt-standard"]
---

# Tidewater Operations Runbook

## Purpose and scope

Tidewater is the system of record for every deposit account the bank holds and for the interest accrued on it. The Tidewater runbook covers the transaction regions that serve branches, the ATM network and digital channels, and the nightly batch that accrues interest, assesses fees and produces the ledger extract.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Tidewater Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Tidewater System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the previous night's batch finished before the start of branch hours and that no job is in a held or abended state.
2. Check that online regions are accepting transactions and that Causeway response times for balance inquiries are within normal range.
3. Review the reconciliation report between Tidewater postings and the Anchor general ledger extract; any unmatched item opens an incident.
4. Confirm replication between the two primary data centres shows no growing lag.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 22:00 | Online cut-off and day-end close |
| 22:15 | Interest accrual and fee assessment |
| 23:30 | Statement and notice generation |
| 01:00 | General-ledger extract to Anchor |
| 02:30 | Regulatory and CDIC data extract to Ledgerline |
| 04:30 | Online regions reopen for the new business day |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Batch job abend | Any abend or job held more than 20 minutes past its slot | Page Mainframe Operations on-call; restart under the documented job restart procedure |
| Transaction latency | Median authorization path above the service threshold for 10 minutes | Check Slipway queue depth and Causeway health, then region health |
| Replication lag | Lag growing across three consecutive samples | Page Infrastructure and Cloud storage on-call |

## Common incidents

### Nightly batch overruns

**Symptom:** Day-end jobs still running at 04:00 and the ledger extract is late

**Response:** Identify the blocking job, restart or bypass per the job card, and notify Finance Operations that the Anchor posting will be late.

### Balance inquiries slow in digital channels

**Symptom:** Gull and Shorefront show stale or delayed balances

**Response:** Check whether Slipway events are backing up. If so, restart the consumer group; if not, escalate to mainframe operations for region tuning.

### Interest accrual mismatch

**Symptom:** Reconciliation shows a difference against the ledger

**Response:** Do not rerun accrual. Open a priority 2 incident, preserve the job output and engage the product rules owner in Everyday Banking and Deposits.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Tidewater on-call.
2. **Tidewater application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern; emergency changes follow the Change Advisory Board emergency path. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Tidewater System Overview* needs the owner of the connected system as an approver.
