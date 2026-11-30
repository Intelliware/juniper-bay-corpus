---
title: "Navigator Fund Services Operations Runbook"
id: "fund-admin-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Operations Centres"
version: "2.4"
effective: 2025-11-22
review: 2026-11-23
summary: "How to run Navigator Fund Services: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["fund-admin", "galleon", "ballast", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["fund-admin-recovery-plan"]
related: ["fund-admin-system-overview", "galleon-system-overview", "ballast-system-overview", "anchor-system-overview", "incident-mgmt-standard"]
---

# Navigator Fund Services Operations Runbook

## Purpose and scope

Navigator Fund Services is the mutual fund and ETF unitholder recordkeeping platform with the NAV calculation interface and distribution processing.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Navigator Fund Services Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Navigator Fund Services System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the NAV file from fund accounting loaded before the pricing run.
2. Check the dealer order files were received and processed.
3. Review the distribution calendar for events due this week.
4. Confirm the daily accounting file reached Anchor.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 17:30 | NAV file receipt |
| 18:30 | Unit pricing and order processing |
| 20:00 | Dealer settlement files |
| 21:30 | Statement and confirmation generation |
| 22:30 | Accounting file to Anchor |
| Quarterly | Distribution processing |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| NAV file missing | Not received by 18:00 | Contact fund accounting and hold the pricing run |
| Dealer file error | File rejected on validation | Return the file to the dealer with the reject reason |
| Posting error | Anchor rejects the file | Rerun after correction and tell Finance Operations |

## Common incidents

### Order not processed

**Symptom:** A dealer order missing from the day's run

**Response:** Locate it in the file log and process it in the next run with the original trade date approved by the Head of Fund Operations.

### Unit price error

**Symptom:** Published price differs from fund accounting

**Response:** Hold the price, confirm the NAV file and reprocess affected orders after correction.

### Distribution break

**Symptom:** Distribution total differs from the declared amount

**Response:** Stop the payment run, reconcile by series and correct before release.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Navigator Fund Services on-call.
2. **Navigator Fund Services application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor's operations desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Vendor calendar; weekends. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Navigator Fund Services System Overview* needs the owner of the connected system as an approver.
