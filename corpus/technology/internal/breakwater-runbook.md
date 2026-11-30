---
title: "Breakwater Operations Runbook"
id: breakwater-runbook
division: technology
classification: internal
doc_type: runbook
owner: "Head of Application Engineering"
version: "2.2"
effective: 2026-03-30
review: 2027-03-30
summary: "How to run Breakwater: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: [breakwater, current, tradewind, lighthouse, undertow]
policies: [incident-mgmt-standard, change-mgmt-standard]
refers_to: [breakwater-recovery-plan]
related: [breakwater-system-overview, breakwater-recovery-plan, current-system-overview, tradewind-system-overview, lighthouse-system-overview]
---

# Breakwater Operations Runbook

## Purpose and scope

Breakwater screens payments, clients and trade against sanctions lists. This runbook covers the real-time API, list updates, the nightly rescreen and the alert queues.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Breakwater Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Breakwater System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the previous night's rescreen finished and that its alert count is within the expected range.
2. Verify that every list source was updated and that the versions match the sanctions list register.
3. Check the real-time API response time and the alert queue ageing.
4. Confirm no payment is held without an alert in the queue.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| Continuous | Real-time payment screening |
| Event | Official list update load, tested and promoted within the hour |
| 00:30 | Nightly client rescreen against current lists |
| 04:00 | Alert generation and distribution |
| Monthly | Tuning review prepared for the Sanctions Tuning Committee |
| Quarterly | Independent list and match-quality testing |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| API response time | Median above 400 milliseconds for 3 minutes | Check the matching index and scale the API tier |
| List update failure | A list not updated within 60 minutes of publication | Escalate to Sanctions Screening Operations; screening continues on the previous version and the gap is recorded |
| Alert queue ageing | Any alert older than its service level | Sanctions Screening Operations reallocates analysts |
| Held without alert | A payment is held with no matching alert | Raise a priority 2 incident; do not release the payment |

## Common incidents

### Fuzzy matching returns a flood of alerts

**Symptom:** A list update causes alerts to jump

**Response:** Check the list version for a data error, notify the Head of Sanctions and Payments Compliance and, if the list is faulty, revert to the prior version under the change procedure.

### API timeouts hold payments

**Symptom:** Payments held pending screening

**Response:** Scale the API tier; if it can't recover, payments stay held. Never release unscreened.

### Missing list source

**Symptom:** A list publisher outage

**Response:** Confirm with the list registry owner, continue on the last good version, record the exposure and re-screen after the update.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Breakwater on-call.
2. **Breakwater application support.** First technical response. Works the runbook steps and engages the vendor for matching engine problems.
3. **Third line.** The vendor, through the support contract managed under the *Third-Party Risk Management Policy*, with the Head of Application Engineering as technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 1 platform incident is a priority 1 or 2 incident by default until the incident manager rules otherwise. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Sunday between 01:00 and 05:00 Eastern. Tuning changes are only released after the Sanctions Tuning Committee's approval and are never mixed with a platform change. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board; emergency changes follow the emergency path and are reviewed afterwards. Anything that alters an interface listed in the *Breakwater System Overview* needs the owner of the connected system as an approver.
