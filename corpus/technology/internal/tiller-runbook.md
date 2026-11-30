---
title: "Tiller Operations Runbook"
id: "tiller-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "4.4"
effective: 2026-02-26
review: 2027-02-27
summary: "How to run Tiller: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["tiller", "ballast", "compass", "galleon"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["tiller-recovery-plan"]
related: ["tiller-system-overview", "ballast-system-overview", "compass-system-overview", "galleon-system-overview", "incident-mgmt-standard"]
---

# Tiller Operations Runbook

## Purpose and scope

Tiller manages model portfolios and rebalancing for the Harbour managed portfolios and discretionary accounts.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Tiller Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Tiller System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm holdings loaded from Ballast and match the previous day's close.
2. Check the model portfolio parameters against the approved versions.
3. Review rebalancing exceptions from the last run.
4. Confirm the order file reached Ballast or Galleon.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:30 | Holdings load from Ballast |
| 09:00 | Rebalancing run |
| 10:00 | Order file to Ballast and Galleon |
| 17:00 | Portfolio drift report |
| Monthly | Model portfolio update after the investment committee |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Holdings load failure | No holdings by 07:30 | Rerun the load and notify Portfolio Solutions |
| Rebalancing run failure | Run ends in error | Page Application Engineering on-call; do not rerun until checked |
| Order file late | Not sent by 10:30 | Resend and confirm with Ballast |

## Common incidents

### Holdings out of date

**Symptom:** Holdings differ from Ballast

**Response:** Reload from Ballast and rerun the drift check.

### Rebalancing produces unexpected trades

**Symptom:** Order list looks wrong

**Response:** Stop the run, compare parameters with the approved model and escalate to the Head of Portfolio Solutions.

### Order rejected

**Symptom:** Ballast rejects an order

**Response:** Review the reject reason, correct and resubmit under dual control.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Tiller on-call.
2. **Tiller application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Tuesday evening; no changes on rebalancing days. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Tiller System Overview* needs the owner of the connected system as an approver.
