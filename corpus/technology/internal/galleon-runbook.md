---
title: "Galleon Operations Runbook"
id: "galleon-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Application Engineering"
version: "3.1"
effective: 2026-01-07
review: 2027-01-08
summary: "How to run Galleon: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["galleon", "tiller", "custody-hub", "market-data-hub", "fund-admin"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["galleon-recovery-plan"]
related: ["galleon-system-overview", "tiller-system-overview", "custody-hub-system-overview", "market-data-hub-system-overview", "incident-mgmt-standard"]
---

# Galleon Operations Runbook

## Purpose and scope

Galleon is the investment management platform for Juniper Bay Asset Management: order management, compliance rules and the fund accounting interface.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Galleon Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Galleon System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the previous day's trades were allocated and sent to Custody Hub.
2. Check that the pre-trade compliance rule engine is loaded and showing the current rule version.
3. Review the file interface to Navigator Fund Services for errors.
4. Confirm Ticker prices loaded before market open.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:00 | Price and reference data load from Ticker |
| 08:00 | Compliance rule check before market open |
| 16:30 | Order allocation |
| 19:00 | Fund accounting file to Navigator Fund Services |
| 20:00 | Settlement instructions to Custody Hub |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Rule engine failure | Engine unavailable | Stop order entry and notify Compliance |
| Interface file failure | Fund accounting file missing at 19:30 | Rerun and notify fund operations |
| Price feed missing | No prices by 07:30 | Engage the Ticker team and use the prior-day price with approval |

## Common incidents

### Order blocked by compliance rule

**Symptom:** Valid order is rejected

**Response:** Compliance reviews the rule and either overrides with approval or corrects the rule through the change process.

### Fund accounting file late

**Symptom:** Fund accountants wait for trades

**Response:** Resend manually from the Galleon report and confirm receipt.

### Missing price

**Symptom:** Instrument has no price

**Response:** Reload from Ticker; if absent, request a manual price from the pricing desk.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Galleon on-call.
2. **Galleon application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor's operations desk, engaged by Application Engineering under the service agreement; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Vendor calendar; Juniper Bay changes on Sunday. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Galleon System Overview* needs the owner of the connected system as an approver.
