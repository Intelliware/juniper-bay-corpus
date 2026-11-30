---
title: "Ledgerline Operations Runbook"
id: ledgerline-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "4.1"
effective: 2026-08-05
review: 2027-08-05
summary: "How to run Ledgerline: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [ledgerline, anchor, tributary, meridian-risk, keystone-alm]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [ledgerline-recovery-plan]
related: [ledgerline-system-overview, ledgerline-recovery-plan, anchor-system-overview, tributary-system-overview, meridian-risk-system-overview]
---

# Ledgerline Operations Runbook

## Purpose and scope

Ledgerline consolidates the bank's results and produces regulatory returns. This runbook covers the data loads, the consolidation run, the return validations and the filing calendar.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Ledgerline Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Ledgerline System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the overnight loads from Anchor and Tributary completed and their control totals agree.
2. Review the close task dashboard on close days and the open validation errors for any return in progress.
3. Check for returns due within 5 business days and confirm owners.
4. Confirm the consolidation engine's queue is empty and no job is held.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 04:00 | Ledger balance load from Anchor |
| 05:00 | Certified dataset load from Tributary |
| 06:00 | Entity consolidation run |
| Business day 5 | Preliminary consolidated results |
| Monthly | OSFI return build and validation |
| Quarterly | Capital and liquidity reporting runs for the Disclosure Committee pack |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Load failure | A source load fails or fails control totals | Hold dependent runs and contact the source system on-call |
| Consolidation overrun | Run not finished within 3 hours | Check database locks; Financial Reporting decides about a delay |
| Validation error cluster | Many validation failures on a return | Notify the Regulatory Reporting lead and check for a mapping change |
| Filing deadline risk | A return not validated 24 hours before its deadline | Escalate to the Head of Regulatory Reporting |

## Common incidents

### Balances do not tie to Anchor

**Symptom:** Consolidated balances differ from the ledger

**Response:** Compare the load control totals and the load timestamp; if an Anchor correction arrived after the load, reload and rerun.

### Return fails a validation rule

**Symptom:** A regulatory validation fails close to filing

**Response:** Do not override a validation. Regulatory Reporting investigates the data and, if needed, files the Chief Financial Officer's approved explanation.

### Slow consolidation at quarter end

**Symptom:** The run takes much longer than usual

**Response:** Reduce concurrent analyst queries, add capacity if available and notify Financial Reporting of the new timeline.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Ledgerline on-call.
2. **Ledgerline application support.** First technical response. Works the runbook steps and gives Finance the earliest warning of any slip to the close.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern, outside the first eight business days of a month and outside any filing week. Template changes for returns follow Regulatory Reporting's calendar. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Ledgerline System Overview* needs the owner of the connected system as an approver.
