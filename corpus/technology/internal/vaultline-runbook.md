---
title: "Vaultline Operations Runbook"
id: "vaultline-runbook"
division: "technology"
classification: "internal"
doc_type: "runbook"
owner: "Head of Operations Centres"
version: "1.3"
effective: 2026-08-06
review: 2027-08-07
summary: "How to run Vaultline: daily checks, schedule, alerts, common incidents, escalation and change windows."
systems: ["vaultline", "teller-one", "atm-fleet", "anchor"]
policies: ["incident-mgmt-standard", "change-mgmt-standard"]
refers_to: ["vaultline-recovery-plan"]
related: ["vaultline-system-overview", "teller-one-system-overview", "atm-fleet-system-overview", "anchor-system-overview", "incident-mgmt-standard"]
---

# Vaultline Operations Runbook

## Purpose and scope

Vaultline manages cash for branches and ATMs: cash orders, vault balances, cash-centre logistics and reconciliation of what was ordered, delivered and counted.

This runbook is for the service desk, the operations on-call and the Application Engineering support team. It describes the routine, the common failure modes and who to call. It does not state recovery objectives or test results; those are in the confidential *Vaultline Disaster Recovery and Resilience Plan*, which the incident manager uses if a failover is being considered. The system context is in the *Vaultline System Overview*.

## Daily checks

Complete these at the start of each business day and record the result in Deckhand.

1. Confirm the day's cash order batch to the cash centres was transmitted.
2. Check the ATM replenishment forecast from Shoreline ATM loaded.
3. Review reconciliation breaks for the previous day.
4. Confirm the Anchor posting file was sent.

## Schedule

All times are Eastern. Weekday unless stated.

| Time | Job or event |
|---|---|
| 06:00 | ATM replenishment forecast load |
| 10:00 | Cash order cut-off to the cash centres |
| 19:45 | Branch cash position load from Teller One |
| 21:00 | Reconciliation |
| 22:30 | Posting file to Anchor |

## Monitoring and alerts

Alerts are raised from the enterprise monitoring stack and create incidents in Deckhand. Security-relevant events are also visible in Lookout.

| Alert | Condition | First action |
|---|---|---|
| Cash order file not sent | Not sent by 10:15 | Resend; if not possible use the manual order form |
| Reconciliation break | Break above tolerance | Notify Cash Operations |
| Forecast not loaded | Missing by 07:00 | Run manual forecast from the Shoreline ATM portal |

## Common incidents

### Branch cash order missing

**Symptom:** A branch reports no delivery scheduled

**Response:** Check the order was transmitted, then contact the cash centre.

### ATM forecast wrong

**Symptom:** Machines run low

**Response:** Reload the forecast data and place an emergency replenishment through the cash centre.

### Reconciliation difference

**Symptom:** Carrier and system disagree

**Response:** Review the delivery manifest and raise with the carrier under the service agreement.

## Escalation

1. **Service desk (Deckhand).** Logs the incident, applies the matrix in the *Technology and Cyber Incident Management Standard* and pages the Vaultline on-call.
2. **Vaultline application support.** First technical response. Works the runbook steps and engages Infrastructure and Cloud where the cause is the hosting platform.
3. **Third line.** The vendor or in-house development team for the platform, depending on its sourcing; the Head of Application Engineering is the technology owner.
4. **Incident manager.** Appointed for priority 1 and 2 incidents. A tier 2 platform incident is classified by business impact; the service desk applies the matrix in the incident standard. The incident manager informs the business owner, and the decision to invoke a recovery plan rests with the incident manager and the technology owner.

## Change windows

Thursday evening; no changes during holiday cash-demand periods defined by Cash Operations. All changes follow the *Technology Change Management Standard* and are approved by the Change Advisory Board. Emergency changes are retrospectively reviewed. Anything that alters an interface listed in the *Vaultline System Overview* needs the owner of the connected system as an approver.
