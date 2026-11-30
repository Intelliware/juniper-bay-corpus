---
title: "Ballast Operations Runbook"
id: "ballast-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "1.1"
effective: 2026-04-11
review: 2027-04-12
summary: "How to run Ballast: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["ballast", "compass", "tiller", "quay", "anchor", "custody-hub"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["ballast-recovery-plan"]
related: ["ballast-system-overview", "compass-system-overview", "tiller-system-overview", "quay-system-overview", "incident-mgmt-standard"]
---

# Ballast Operations Runbook

## Purpose and scope

Ballast is the brokerage back office: books and records, trade settlement, positions, statements and tax slips for wealth and direct investing accounts.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Ballast Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Ballast System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the previous day's trade settlement completed.
2. Check position reconciliation with Custody Hub for breaks.
3. Review failed statement and trade confirmation generation.
4. Confirm the Anchor posting file was sent and accepted.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 18:00 | Trade capture cut-off |
| 20:00 | Settlement instructions to Custody Hub |
| 22:00 | Position and cash reconciliation |
| 00:30 | Accounting postings to Anchor |
| Annual | Tax slip production |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Settlement break | Any unmatched settlement after the 22:00 run | Notify Securities Operations |
| Vendor file late | Expected file missing for 30 minutes | Contact the vendor operations desk |
| Order feed failure | Quay or Compass order interface failing | Engage the platform on-call |

## Common incidents

### Trade not settled

**Symptom:** A settlement instruction fails

**Response:** Check the instruction with Custody Hub and resend; escalate if the counterparty has not confirmed.

### Position break

**Symptom:** Ballast and Custody Hub differ

**Response:** Reconcile trade and settlement dates, correct under dual control and record the cause.

### Statement missing

**Symptom:** A client statement is not produced

**Response:** Rerun for the account and check the delivery preference.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Ballast on-call.
2. **Ballast application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor's operations desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Vendor releases follow the vendor calendar; Juniper Bay changes on Sunday. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Ballast System Overview* needs the owner of the connected system as an approver.
